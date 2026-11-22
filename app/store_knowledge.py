"""Base editorial do atendimento: fatos confirmados no funcionamento da loja.

Atualize esta base quando funcionalidades ou políticas forem aprovadas.
Não cadastrar políticas comerciais presumidas ou informações privadas.
"""

STORE_KNOWLEDGE = {
    'boas_vindas': 'Olá! Sou o assistente virtual da loja. Posso ajudar a encontrar e comparar produtos, consultar preços e estoque e explicar como usar a busca, os favoritos e o carrinho.',
    'catalogo': 'A loja tem as categorias Roupas, Tênis e Acessórios. Os dados exibidos são de demonstração para um trabalho acadêmico. Preços e estoques podem mudar; confira os dados atuais na página do produto.',
    'busca': 'Use a lupa no cabeçalho, digite o nome ou tipo de produto e pressione Enter ou Buscar. Você também pode navegar pelas categorias Roupas, Tênis e Acessórios.',
    'favoritos': 'O coração do produto adiciona ou remove um favorito. O ícone de favoritos no cabeçalho abre sua lista. Os favoritos ficam neste navegador, sem conta de cliente ou sincronização entre dispositivos.',
    'carrinho': 'Use o botão de adicionar ao carrinho na página ou no cartão do produto. Abra o carrinho pelo ícone do cabeçalho para alterar quantidades ou remover itens. O carrinho fica neste navegador e consulta preços e estoques atuais. Adicionar um produto não reserva estoque nem cria pedido. O assistente não altera o carrinho por você.',
    'tamanhos': 'Ainda não há seleção de tamanho ou numeração, nem estoque por tamanho. Não temos tabela de medidas confirmada para informar.',
    'cores': 'Nos modelos de tênis com opções de cor, cada cor é um produto separado, com preço e estoque próprios. Selecione a cor no cartão para consultar a opção desejada.',
    'pagamento_pedidos': 'Para combinar a compra, abra o carrinho e clique em Enviar carrinho pelo WhatsApp. A mensagem inclui uma saudação e a lista de produtos com suas quantidades. Você revisa e envia a mensagem no WhatsApp. Preços, frete, pagamento e disponibilidade são confirmados no atendimento. Não há pagamento online, registro automático de pedidos ou reserva de estoque.',
    'entrega': 'Não há informações confirmadas sobre frete, prazo de entrega ou regiões atendidas. O assistente não calcula frete nem promete entrega.',
    'trocas': 'Não há política de trocas, devoluções ou garantia cadastrada na base de atendimento.',
    'contato': 'O WhatsApp de atendimento é (89) 99424-5759. Para enviar os produtos escolhidos, use Enviar carrinho pelo WhatsApp na página do carrinho. Não há e-mail, endereço físico ou horário de funcionamento confirmado na base.',
    'conta': 'A loja não tem conta de cliente. O ícone de acesso leva ao login administrativo, restrito aos administradores autorizados. O assistente não acessa contas ou dados privados.',
    'privacidade': 'As mensagens do chat são enviadas ao Google Gemini para processar o atendimento. O histórico fica na memória desta página e é apagado ao recarregar ou navegar. Use Nova conversa para limpar a conversa. Não envie senhas, documentos ou dados de cartão.',
    'descontos': 'Não há cupons ou descontos confirmados na base de atendimento. Consulte o preço atual exibido no produto.',
}

OUT_OF_SCOPE = 'Posso ajudar apenas com os produtos e o funcionamento desta loja. Você quer consultar um produto, preço, estoque ou tirar uma dúvida sobre o carrinho?'
NO_INFORMATION = 'Não tenho essa informação confirmada na base da loja. Posso ajudar com os produtos do catálogo, preços, estoque, busca, favoritos ou carrinho.'
