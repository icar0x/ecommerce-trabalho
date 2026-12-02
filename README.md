# Impulso — Loja Virtual de Artigos Esportivos

## 1. Identificação do projeto

**Projeto:** Impulso — Loja Virtual de Artigos Esportivos  
**Disciplina:** Projeto de Banco de Dados

### Integrantes
- Artur Alves de Sousa
- Ícaro Ryan Coelho Costo

## 2. Sobre o projeto

A **Impulso** é uma aplicação web de e-commerce desenvolvida como projeto acadêmico para a disciplina de Projeto de Banco de Dados. A loja virtual é voltada à comercialização de artigos esportivos, incluindo roupas, tênis e acessórios.

O sistema reúne catálogo de produtos, carrinho de compras, painel administrativo e atendimento com inteligência artificial.

O projeto utiliza o conceito de **Banco de Dados Poliglota**, integrando diferentes tecnologias de armazenamento conforme as necessidades de cada funcionalidade.

## 3. Funcionalidades

### Loja virtual
- Exibição de produtos organizados por categorias.
- Pesquisa de produtos por nome, categoria e descrição.
- Visualização dos detalhes dos produtos.
- Seleção de opções disponíveis, como cores.
- Carrinho de compras.
- Finalização da compra por meio do WhatsApp.

### Painel administrativo
- Login de administrador.
- Cadastro de novos produtos.
- Edição e exclusão de produtos.
- Gerenciamento de informações, preços e estoque.

### Atendimento com inteligência artificial
- Chat integrado ao Google Gemini.
- Respostas baseadas nas informações da loja.
- Consulta ao catálogo de produtos.

## 4. Banco de Dados Poliglota

O projeto utiliza diferentes tecnologias de banco de dados, cada uma responsável por uma parte do funcionamento da aplicação.

| Tecnologia | Utilização |
|---|---|
| **MongoDB** | Armazenamento dos produtos e informações do catálogo. |
| **Redis** | Armazenamento temporário dos identificadores dos produtos visualizados recentemente e controle de uso do chat. |
| **Supabase Auth / PostgreSQL** | Autenticação e identificação dos administradores. |
| **Supabase / pgvector** | Documentos, embeddings e busca por similaridade para o RAG do atendimento. |

Essa arquitetura permite utilizar diferentes soluções de armazenamento de acordo com as características de cada funcionalidade.

## 5. Tecnologias utilizadas

- Python
- FastAPI
- HTML, CSS e JavaScript
- MongoDB
- Redis
- Supabase
- Google Gemini
- Docker

## 6. Vídeo demonstrativo

**Parte 1 — Loja virtual**

- Login do administrador.
- Cadastro de um novo produto e atualização do catálogo da loja.
- Simulação de compra e encaminhamento do pedido para o WhatsApp.
[▶ Assistir à parte 1 — Loja virtual](https://github.com/icar0x/ecommerce-trabalho/blob/main/video_ecommerce_parte1.mp4)

**Parte 2 — Banco de Dados Vetorial e RAG**

[▶ Assistir à parte 2 — Banco de Dados Vetorial e RAG](https://youtu.be/qV4i_Xzo2sE)

## 7. Repositório

O código-fonte do projeto está disponível no GitHub:

https://github.com/icar0x/ecommerce-trabalho

## 8. Atendimento com RAG


O chat utiliza RAG com Supabase e pgvector: a pergunta é convertida em um embedding pelo Google Gemini, e uma busca por similaridade recupera referências de produtos e informações da loja. As referências são conferidas contra as fontes atuais, e somente esse contexto é enviado ao Gemini para gerar uma resposta em português. O servidor valida as referências citadas e acrescenta preços e estoques atuais do MongoDB. Perguntas fora do contexto recebem uma orientação para voltar ao atendimento da Impulso.

Fluxo: pergunta → embedding → busca vetorial → contexto recuperado → geração pelo Gemini → resposta no chat.

Os embeddings usam `gemini-embedding-001`, com 768 dimensões. O Supabase armazena os documentos em `rag_documents` e executa a busca por similaridade de cosseno com pgvector e índice HNSW. Quando nenhuma fonte atual é recuperada, o chat informa que não tem informação confirmada. Não há alternativa automática que ignore a busca vetorial.

O assistente não altera o carrinho nem acessa contas. As mensagens são processadas pelo Google Gemini, e o histórico da conversa permanece apenas na página aberta.

## Execução local

Requisitos: Python 3.13, MongoDB, Redis, um projeto Supabase e uma chave da API Gemini. MongoDB e Redis podem ser locais ou serviços na nuvem. Não é necessário usar n8n.

1. Na raiz do repositório, prepare o ambiente (exemplo em PowerShell):

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
   ```

2. Se ainda não existir `.env`, copie `.env.example` para `.env`. Configure `MONGODB_URI`, `MONGODB_DATABASE`, `REDIS_URL`, `SUPABASE_URL`, `SUPABASE_KEY`, `SUPABASE_SERVICE_ROLE_KEY`, `GEMINI_API_KEY` e `GEMINI_MODEL`. Para HTTP local, use `COOKIE_SECURE=false`. Para o painel, cadastre um usuário no Supabase Auth e seu UUID em `ADMIN_USER_IDS`.

   `SUPABASE_KEY` é a chave pública usada na autenticação. `SUPABASE_SERVICE_ROLE_KEY` é a chave Secret (`sb_secret_...`) ou service_role usada exclusivamente pelo backend no RAG. Nunca publique o `.env` nem coloque chaves secretas no frontend.

3. Use um projeto Supabase com pgvector habilitado, a tabela `rag_documents` e as funções `match_rag_documents` e `replace_rag_documents` configuradas. A estrutura SQL é mantida separadamente deste repositório. O acesso aos documentos fica restrito ao servidor.

4. Se o MongoDB estiver vazio, cadastre a coleção de demonstração. Depois gere os embeddings e grave o índice no Supabase:

   ```powershell
   .\.venv\Scripts\python.exe -m scripts.catalog
   .\.venv\Scripts\python.exe -m scripts.index_rag
   ```

   A coleção original resulta em 31 documentos: 17 produtos e 14 assuntos. A indexação envia somente esses textos públicos ao Google e ao Supabase. Reexecute `scripts.index_rag` após mudar nomes, descrições, categorias ou a base editorial em `app/store_knowledge.py`; alterações de preço e estoque dispensam reindexação. Use o mesmo MongoDB da aplicação para preservar os IDs dos produtos.

5. Inicie o servidor e abra `http://127.0.0.1:8000`:

   ```powershell
   .\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
   ```

No Render, configure as mesmas variáveis no serviço, com `COOKIE_SECURE=true`, publique este código e aplique o deploy após indexar o banco. Configurar o Render não modifica o `.env` local.

## Verificação e demonstração

Abra o chat da loja e pergunte, por exemplo, como enviar os produtos escolhidos pelo WhatsApp ou quais produtos têm uma característica descrita no catálogo. O chat deve gerar uma explicação com base no contexto recuperado. Preços e estoques são acrescentados com dados atuais; informações ausentes não devem ser presumidas. As referências são validadas, mas a relevância e a fidelidade do texto gerado ainda precisam ser verificadas com perguntas reais.

Para demonstrar o armazenamento vetorial no SQL Editor:

```sql
select source_id, left(content, 120) as trecho,
       vector_dims(embedding) as dimensoes
from public.rag_documents
order by source_id;
```

No vídeo, mostre a indexação, os documentos com vetores de 768 dimensões, a função `match_rag_documents` no Supabase, o contexto passado ao Gemini em `app/chat.py` e a resposta no chat. A busca textual da lupa é independente do RAG: a recuperação semântica acontece no atendimento.

Testes automatizados com serviços simulados:

```powershell
.\.venv\Scripts\python.exe -m pytest -q
node --test tests/*.test.mjs
```

Os testes simulados não substituem a validação da migração, da busca e da geração nos serviços reais.
