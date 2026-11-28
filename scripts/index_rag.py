"""Execute na raiz: python -m scripts.index_rag. Erros não exibem credenciais."""
import httpx
from fastapi import HTTPException
from pymongo.errors import PyMongoError

from app.config import Settings
from app.database import create_mongo_client
from app.rag import SupabaseRAG


def main():
    settings = Settings()
    required = {
        'SUPABASE_URL': settings.supabase_url,
        'SUPABASE_SERVICE_ROLE_KEY': settings.supabase_service_role_key.get_secret_value(),
        'GEMINI_API_KEY': settings.gemini_api_key.get_secret_value(),
    }
    missing = [name for name, value in required.items() if not value.strip()]
    if missing:
        print('Configuração ausente: ' + ', '.join(missing) + '. Adicione no .env da raiz do projeto.')
        raise SystemExit(1)
    try:
        with httpx.Client() as client:
            rag = SupabaseRAG(settings, client)
            rag.ensure_configured()
            with create_mongo_client(settings.mongodb_uri) as mongo:
                collection = mongo[settings.mongodb_database].produtos
                catalog = [{'id': str(doc['_id']), 'nome': doc['nome'],
                            'categoria': doc['categoria'], 'descricao': doc.get('descricao', '')}
                           for doc in collection.find({}, {'nome': 1, 'categoria': 1, 'descricao': 1})]
                count = rag.index(catalog)
        print(f'Índice RAG atualizado: {count} documentos públicos.')
    except (HTTPException, PyMongoError):
        print('Não foi possível indexar. Confira a migração SQL, as variáveis e os serviços.')
        raise SystemExit(1) from None


if __name__ == '__main__':
    main()
