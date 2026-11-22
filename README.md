# Impulso — Artigos esportivos

Projeto acadêmico de uma loja virtual de roupas, tênis e acessórios esportivos. A Impulso reúne catálogo, carrinho, atendimento com inteligência artificial e painel administrativo em uma interface responsiva, com identidade visual em preto, superfícies claras e verde-limão.

## Experiência na loja

- Vitrine com campanhas e carrosséis organizados por categoria.
- Busca por nome, categoria e descrição, com reconhecimento de acentos e termos comuns.
- Detalhes dos produtos, opções de cor nos tênis e consulta de disponibilidade.
- Favoritos e carrinho salvos no navegador, além de produtos vistos recentemente.
- Carrinho com controle de quantidades, preços atualizados e cálculo do subtotal.
- Envio do carrinho pelo WhatsApp, com uma saudação à Impulso e a lista de produtos e quantidades preenchida na mensagem.

Antes de abrir o WhatsApp, a loja confere novamente os preços e o estoque. O cliente revisa e envia a mensagem para combinar a compra com o atendimento.

## Atendimento com IA

O chat integrado utiliza o Google Gemini para identificar produtos e dúvidas sobre a loja. As respostas são montadas pelo servidor a partir do catálogo atual e de uma base de informações confirmadas. Perguntas fora do contexto recebem uma orientação para voltar ao atendimento da Impulso.

O assistente não altera o carrinho nem acessa contas. As mensagens são processadas pelo Google Gemini, e o histórico da conversa permanece apenas na página aberta.

## Painel administrativo

Área restrita para cadastrar, editar e excluir produtos, gerenciar preços e estoque e acompanhar indicadores do catálogo. O dashboard apresenta gráficos por categoria, alertas de estoque e metas editáveis. O acesso utiliza autenticação e autorização de administradores pelo Supabase.

## Tecnologias

| Tecnologia | Papel no projeto |
| --- | --- |
| Python e FastAPI | Backend e API |
| HTML, CSS e JavaScript | Interface responsiva |
| MongoDB | Catálogo de produtos |
| Redis | Histórico de navegação e limites de uso do chat |
| Supabase Auth | Autenticação dos administradores |
| Google Gemini | Seleção de informações para o atendimento |
| WhatsApp | Continuação da compra com o atendimento |

O projeto inclui testes automatizados em Python e JavaScript, imagens otimizadas em WebP e fontes locais.

## Escopo

A coleção de demonstração contém 17 produtos: 3 peças de roupa, 9 tênis em diferentes modelos e cores e 5 acessórios. Os preços e estoques são fictícios, usados para apresentar os fluxos do trabalho.

A compra é combinada pelo WhatsApp. Pagamento online, cálculo de frete, registro automático de pedidos e reserva ou baixa de estoque não fazem parte da implementação atual.
