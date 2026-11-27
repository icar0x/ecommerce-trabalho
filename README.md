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

A demonstração abaixo apresenta o funcionamento do sistema e os principais requisitos do trabalho:

- Login do administrador.
- Cadastro de um novo produto e atualização do catálogo da loja.
- Simulação de compra e encaminhamento do pedido para o WhatsApp.

<video src="https://raw.githubusercontent.com/icar0x/ecommerce-trabalho/main/video_ecommerce_parte1.mp4" controls width="100%"></video>

## 7. Repositório

O código-fonte do projeto está disponível no GitHub:

https://github.com/icar0x/ecommerce-trabalho
