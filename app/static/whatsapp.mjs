import {cartSummary, money, normalizeCart, toCents} from './shop-core.mjs';

const WHATSAPP_NUMBER = '5589994245759';

export function whatsappCartUrl(items, products) {
  const summary = cartSummary(normalizeCart(items), products);
  if (!summary.available) throw new Error('Ajuste os itens indisponíveis ou acima do estoque antes de enviar.');
  const lines = summary.lines.map((line, index) => [
    `${index + 1}. ${line.product.nome.replace(/[\r\n]+/g, ' ')}`,
    `Quantidade: ${line.quantidade}`,
    `Preço unitário: ${money(toCents(line.product.preco))}`,
    `Subtotal do item: ${money(line.subtotal)}`,
    `Referência: ${line.id}`,
  ].join('\n'));
  const text = [
    'Olá! Gostaria de combinar a compra dos produtos deste carrinho:',
    ...lines,
    `Produtos: ${summary.lines.length} | Unidades: ${summary.quantity}`,
    `Subtotal dos produtos: ${money(summary.total)}`,
    'Frete e pagamento a combinar. Podem confirmar a disponibilidade e o valor final?',
  ].join('\n\n');
  return `https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent(text)}`;
}
