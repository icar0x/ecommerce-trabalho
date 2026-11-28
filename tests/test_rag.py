import json

import httpx
import pytest
from fastapi import HTTPException

from app.chat import ChatInput, GeminiChat
from app.config import Settings
from app.rag import DIMENSIONS, SupabaseRAG, build_documents
from app.store_knowledge import NO_INFORMATION, STORE_KNOWLEDGE


CATALOG = [{'id': '123', 'nome': 'Tênis teste', 'categoria': 'Tênis',
            'descricao': 'Para corrida', 'preco': '99.90', 'estoque': 4}]


def settings(**kwargs):
    return Settings(_env_file=None, gemini_api_key='fake-google',
                    supabase_url='https://example.supabase.co',
                    supabase_service_role_key='sb_secret_fake', **kwargs)


def test_full_retrieval_generation_and_current_prices():
    docs = build_documents(CATALOG)
    calls = []

    def remote(request):
        calls.append(request)
        payload = json.loads(request.content)
        if request.url.path.endswith(':embedContent'):
            assert payload['taskType'] == 'RETRIEVAL_QUERY'
            assert payload['outputDimensionality'] == DIMENSIONS
            assert 'corrida' in payload['content']['parts'][0]['text']
            return httpx.Response(200, json={'embedding': {'values': [1] * DIMENSIONS}})
        if request.url.path.endswith('/match_rag_documents'):
            assert request.headers['apikey'] == 'sb_secret_fake'
            assert 'authorization' not in request.headers
            assert payload['match_count'] == 8
            assert abs(sum(v*v for v in payload['query_embedding']) - 1) < 1e-8
            return httpx.Response(200, json=[docs[-1], docs[0]])
        evidence = json.loads(payload['contents'][0]['parts'][0]['text'])['dados']
        assert list(evidence['base_oficial']) == ['boas_vindas']
        assert evidence['catalogo'][0]['estoque'] == 0
        return httpx.Response(200, json={'candidates': [{'finishReason': 'STOP', 'content': {
            'parts': [{'text': json.dumps({'tipo': 'fontes', 'produtos': [0], 'assuntos': [],
                                         'resposta': 'A descrição deste tênis informa que ele é para corrida.'})}]}}]})

    with httpx.Client(transport=httpx.MockTransport(remote)) as client:
        current = [{**CATALOG[0], 'preco': '110.00', 'estoque': 0}]
        answer = GeminiChat(settings(), client, SupabaseRAG(settings(), client)).answer(
            ChatInput(mensagem='Tem para corrida?'), current)
    assert 'R$ 110,00. Esgotado' in answer
    assert 'A descrição deste tênis informa que ele é para corrida.' in answer
    assert len(calls) == 3
    assert all('fake' not in str(request.url) for request in calls)


def test_stale_deleted_and_unknown_sources_are_ignored():
    documents = build_documents(CATALOG)
    matches = [documents[-1], {'source_id': 'assunto:inventado', 'content_hash': 'fake'},
               {**documents[0], 'content_hash': 'old'}]
    with httpx.Client(transport=httpx.MockTransport(lambda r: httpx.Response(200, json=(
        {'embedding': {'values': [1] * DIMENSIONS}} if r.url.path.endswith(':embedContent') else matches)))) as client:
        rag = SupabaseRAG(settings(), client)
        assert rag.retrieve(ChatInput(mensagem='oi'), []) == ([], {})
        changed = [{**CATALOG[0], 'descricao': 'Alterada'}]
        assert rag.retrieve(ChatInput(mensagem='oi'), changed) == ([], {})
        assert GeminiChat(settings(), client, rag).answer(ChatInput(mensagem='oi'), []) == NO_INFORMATION


def test_generation_cannot_select_unretrieved_knowledge():
    def remote(request):
        if request.url.path.endswith(':embedContent'):
            return httpx.Response(200, json={'embedding': {'values': [1] * DIMENSIONS}})
        if request.url.path.endswith('/match_rag_documents'):
            return httpx.Response(200, json=[build_documents([])[0]])
        return httpx.Response(200, json={'candidates': [{'finishReason': 'STOP', 'content': {'parts': [
            {'text': json.dumps({'tipo': 'fontes', 'produtos': [], 'assuntos': ['entrega'],
                                 'resposta': 'Frete grátis!'})}]}}]})
    with httpx.Client(transport=httpx.MockTransport(remote)) as client:
        assert GeminiChat(settings(), client, SupabaseRAG(settings(), client)).answer(
            ChatInput(mensagem='oi'), []) == NO_INFORMATION


@pytest.mark.parametrize('values', [[], [0] * DIMENSIONS, [True] * DIMENSIONS, ['1'] * DIMENSIONS])
def test_invalid_vectors_are_rejected(values):
    with httpx.Client(transport=httpx.MockTransport(lambda r: httpx.Response(
        200, json={'embedding': {'values': values}}))) as client:
        with pytest.raises(HTTPException) as exc:
            SupabaseRAG(settings(), client).embed('teste', 'RETRIEVAL_QUERY')
        assert exc.value.status_code == 503


@pytest.mark.parametrize('stage', ['embedding', 'supabase'])
def test_upstream_errors_are_sanitized_without_fallback(stage):
    def remote(request):
        if stage == 'supabase' and request.url.path.endswith(':embedContent'):
            return httpx.Response(200, json={'embedding': {'values': [1] * DIMENSIONS}})
        return httpx.Response(403, json={'error': 'sb_secret_fake'})
    with httpx.Client(transport=httpx.MockTransport(remote)) as client:
        with pytest.raises(HTTPException) as exc:
            GeminiChat(settings(), client, SupabaseRAG(settings(), client)).answer(ChatInput(mensagem='oi'), CATALOG)
        assert exc.value.status_code == 503
        assert 'sb_secret_fake' not in exc.value.detail


def test_index_replaces_only_after_all_embeddings_succeed():
    calls = []
    def remote(request):
        calls.append(request)
        payload = json.loads(request.content)
        if request.url.path.endswith(':embedContent'):
            assert payload['taskType'] == 'RETRIEVAL_DOCUMENT'
            return httpx.Response(200, json={'embedding': {'values': [1] * DIMENSIONS}})
        assert len(payload['documents']) == len(STORE_KNOWLEDGE) + 1
        assert all('preco' not in d and 'estoque' not in d for d in payload['documents'])
        assert all('99.90' not in d['content'] for d in payload['documents'])
        return httpx.Response(200, json=None)
    with httpx.Client(transport=httpx.MockTransport(remote)) as client:
        assert SupabaseRAG(settings(), client).index(CATALOG) == len(STORE_KNOWLEDGE) + 1
    assert calls[-1].url.path.endswith('/replace_rag_documents')
    calls.clear()
    def broken(request):
        calls.append(request)
        return httpx.Response(503, json={})
    with httpx.Client(transport=httpx.MockTransport(broken)) as client:
        with pytest.raises(HTTPException):
            SupabaseRAG(settings(), client).index(CATALOG)
    assert len(calls) == 1


def test_missing_service_key_fails_before_network():
    config = settings().model_copy(update={'supabase_service_role_key': Settings(_env_file=None).supabase_service_role_key})
    with httpx.Client(transport=httpx.MockTransport(lambda r: pytest.fail('Network called'))) as client:
        with pytest.raises(HTTPException):
            SupabaseRAG(config, client).retrieve(ChatInput(mensagem='oi'), [])
