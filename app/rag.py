"""Embeddings Gemini e recuperação semântica no Supabase/pgvector.

Somente documentos públicos são indexados. Conversas não são armazenadas.
"""
import hashlib
import math

import httpx
from fastapi import HTTPException

from app.store_knowledge import STORE_KNOWLEDGE

EMBEDDING_MODEL = 'gemini-embedding-001'
DIMENSIONS = 768


def source_document(source_id, content):
    return {'source_id': source_id, 'content': content,
            'content_hash': hashlib.sha256(content.encode('utf-8')).hexdigest()}


def build_documents(catalog):
    documents = [source_document(f'assunto:{key}', f'{key}: {text}')
                 for key, text in STORE_KNOWLEDGE.items()]
    for product in catalog:
        # Preço/estoque não entram no vetor: a resposta sempre consulta dados atuais.
        content = f"{product['nome']}\n{product['categoria']}\n{product.get('descricao', '')[:500]}"
        documents.append(source_document(f"produto:{product['id']}", content))
    return documents


class SupabaseRAG:
    def __init__(self, settings, client):
        self.settings = settings
        self.client = client

    def ensure_configured(self):
        if not (self.settings.supabase_url and self.settings.supabase_service_role_key.get_secret_value()
                and self.settings.gemini_api_key.get_secret_value()):
            raise HTTPException(503, 'Base de atendimento indisponível no momento.')

    def embed(self, text, task):
        try:
            response = self.client.post(
                f'https://generativelanguage.googleapis.com/v1beta/models/{EMBEDDING_MODEL}:embedContent',
                headers={'x-goog-api-key': self.settings.gemini_api_key.get_secret_value()},
                json={'model': f'models/{EMBEDDING_MODEL}', 'content': {'parts': [{'text': text}]},
                      'taskType': task, 'outputDimensionality': DIMENSIONS}, timeout=20)
            response.raise_for_status()
            vector = response.json()['embedding']['values']
            if not isinstance(vector, list) or len(vector) != DIMENSIONS or any(
                type(value) not in (int, float) or not math.isfinite(value) for value in vector
            ):
                raise ValueError('Invalid embedding')
            norm = math.sqrt(sum(value * value for value in vector))
            if not math.isfinite(norm) or norm == 0:
                raise ValueError('Invalid norm')
            return [value / norm for value in vector]
        except (httpx.HTTPError, ValueError, KeyError, TypeError, OverflowError, AttributeError):
            raise HTTPException(503, 'Busca semântica indisponível no momento.') from None

    def rpc(self, name, payload):
        self.ensure_configured()
        key = self.settings.supabase_service_role_key.get_secret_value()
        headers = {'apikey': key}
        if key.startswith('eyJ'):
            headers['Authorization'] = f'Bearer {key}'
        try:
            # sb_secret usa apikey; a chave JWT legada também é aceita nesse cabeçalho.
            response = self.client.post(
                f"{self.settings.supabase_url.rstrip('/')}/rest/v1/rpc/{name}",
                headers=headers, json=payload, timeout=20)
            response.raise_for_status()
            if name == 'replace_rag_documents' and not response.content:
                return None
            return response.json()
        except (httpx.HTTPError, ValueError):
            raise HTTPException(503, 'Base de atendimento indisponível no momento.') from None

    def retrieve(self, body, catalog):
        self.ensure_configured()
        # Últimas falas do usuário ajudam a resolver referências sem indexar a conversa.
        query = '\n'.join([item.texto for item in body.historico if item.papel == 'user'][-2:]
                          + [body.mensagem])
        vector = self.embed(query, 'RETRIEVAL_QUERY')
        matches = self.rpc('match_rag_documents', {'query_embedding': vector,
                           'match_count': 8, 'match_threshold': 0.25})
        if not isinstance(matches, list) or any(not isinstance(row, dict) for row in matches):
            raise HTTPException(503, 'Base de atendimento indisponível no momento.')
        current = {doc['source_id']: doc for doc in build_documents(catalog)}
        sources = {row.get('source_id') for row in matches
                   if isinstance(row.get('source_id'), str) and row['source_id'] in current
                   and row.get('content_hash') == current[row['source_id']]['content_hash']}
        # Não confiar no texto retornado pelo banco; aceitar somente fontes atuais.
        return ([product for product in catalog if f"produto:{product['id']}" in sources],
                {key: text for key, text in STORE_KNOWLEDGE.items() if f'assunto:{key}' in sources})

    def index(self, catalog):
        self.ensure_configured()
        documents = build_documents(catalog)
        for doc in documents:
            doc['embedding'] = self.embed(doc['content'], 'RETRIEVAL_DOCUMENT')
        # Troca atômica: uma falha de embeddings preserva o índice anterior.
        self.rpc('replace_rag_documents', {'documents': documents})
        return len(documents)
