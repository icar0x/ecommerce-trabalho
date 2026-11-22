import {cartSummary, normalizeCart} from './shop-core.mjs';

const WHATSAPP_NUMBER = '5589994245759';

export function whatsappCartUrl(items, products) {
  const summary = cartSummary(normalizeCart(items), products);
  if (!summary.available) throw new Error('Ajuste os itens indisponíveis ou acima do estoque antes de enviar.');
  const lines = summary.lines.map(line =>
    `• ${line.quantidade}x ${line.product.nome.replace(/[\r\n]+/g, ' ')}`);
  const text = [
    'Olá, pessoal da Impulso! Tenho interesse nos seguintes produtos:',
    lines.join('\n'),
  ].join('\n\n');
  return `https://wa.me/${WHATSAPP_NUMBER}?text=${encodeURIComponent(text)}`;
}
