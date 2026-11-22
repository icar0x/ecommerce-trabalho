import test from 'node:test';
import assert from 'node:assert/strict';
import {whatsappCartUrl} from '../app/static/whatsapp.mjs';

const id = '507f1f77bcf86cd799439011';
const second = '507f1f77bcf86cd799439012';
const products = [
  {id, nome: 'Camiseta Motion & treino', preco: '89.90', estoque: 30},
  {id: second, nome: 'Tênis District Lime — Branco/cinza', preco: '299.90', estoque: 12},
];

test('WhatsApp recebe saudação e lista completa com quantidades, sem referências ou valores', () => {
  const url = new URL(whatsappCartUrl([{id, quantidade: 2}, {id: second, quantidade: 1}], products));
  assert.equal(url.origin + url.pathname, 'https://wa.me/5589994245759');
  const text = url.searchParams.get('text');
  assert.equal(text, 'Olá, pessoal da Impulso! Tenho interesse nos seguintes produtos:\n\n• 2x Camiseta Motion & treino\n• 1x Tênis District Lime — Branco/cinza');
  assert.ok(!text.includes(id) && !text.includes(second));
  assert.doesNotMatch(text, /Referência|Subtotal|R\$/);
  assert.equal([...url.searchParams].length, 1);
});

test('rejeita carrinho vazio, item removido ou estoque insuficiente e não usa dados extras do carrinho', () => {
  assert.throws(() => whatsappCartUrl([], products));
  assert.throws(() => whatsappCartUrl([{id, quantidade: 31}], products));
  assert.throws(() => whatsappCartUrl([{id, quantidade: 1}], []));
  const changed = [{...products[0], preco: '99.90'}];
  const url = new URL(whatsappCartUrl([{id, quantidade: 2, preco: '0.01'}], changed));
  assert.match(url.searchParams.get('text'), /2x Camiseta Motion & treino/);
  assert.doesNotMatch(url.searchParams.get('text'), /0\.01|99,90/);
});
