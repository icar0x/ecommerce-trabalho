import test from 'node:test';
import assert from 'node:assert/strict';
import {whatsappCartUrl} from '../app/static/whatsapp.mjs';

const id = '507f1f77bcf86cd799439011';
const second = '507f1f77bcf86cd799439012';
const products = [
  {id, nome: 'Camiseta Motion & treino', preco: '89.90', estoque: 30},
  {id: second, nome: 'Tênis District Lime — Branco/cinza', preco: '299.90', estoque: 12},
];

test('WhatsApp recebe todos os itens, cor, quantidades e valores exatos codificados', () => {
  const url = new URL(whatsappCartUrl([{id, quantidade: 2}, {id: second, quantidade: 1}], products));
  assert.equal(url.origin + url.pathname, 'https://wa.me/5589994245759');
  const text = url.searchParams.get('text');
  assert.match(text, /Camiseta Motion & treino\nQuantidade: 2/);
  assert.match(text, /Preço unitário: R\$ 89,90/);
  assert.match(text, /Subtotal do item: R\$ 179,80/);
  assert.match(text, /Tênis District Lime — Branco\/cinza/);
  assert.match(text, /Produtos: 2 \| Unidades: 3/);
  assert.match(text, /Subtotal dos produtos: R\$ 479,70/);
  assert.match(text, /Frete e pagamento a combinar/);
  assert.match(text, new RegExp(id));
  assert.equal([...url.searchParams].length, 1);
});

test('usa preço atual e rejeita carrinho vazio, item removido ou estoque insuficiente', () => {
  assert.throws(() => whatsappCartUrl([], products));
  assert.throws(() => whatsappCartUrl([{id, quantidade: 31}], products));
  assert.throws(() => whatsappCartUrl([{id, quantidade: 1}], []));
  const changed = [{...products[0], preco: '99.90'}];
  const url = new URL(whatsappCartUrl([{id, quantidade: 2, preco: '0.01'}], changed));
  assert.match(url.searchParams.get('text'), /Subtotal dos produtos: R\$ 199,80/);
});
