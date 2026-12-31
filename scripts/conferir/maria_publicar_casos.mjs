// Teste: a "Publicar na Maria" manda os fatos e os textos com a prova do GitHub (DEC-280), e só fica verde quando a Maria
// diz que publicou. Sem rede de fora: um servidor local faz o papel do GitHub e o da Maria.
// Uso: node scripts/conferir/maria_publicar_casos.mjs
import assert from 'node:assert/strict'; import fs from 'node:fs'; import http from 'node:http';
import { FATOS, MOMENTOS, enderecoDaMaria, pacote, publicar } from './maria_conhecimento.mjs';

let n = 0, pedidos = [], provas = 0, respostas = [], github = 200;
const caso = async (nome, f) => { pedidos = []; provas = 0; github = 200; await f(); n++; console.log('✓ ' + nome); };
const s = http.createServer((q, r) => { let c = ''; q.on('data', d => c += d).on('end', () => {
  if (q.url.startsWith('/prova')) { assert.equal(q.headers.authorization, 'Bearer pedido'); assert.match(q.url, /&audience=maria-conhecimento$/); provas++;
    r.statusCode = github; return r.end(JSON.stringify({ value: 'prova-' + provas })); }
  pedidos.push({ metodo: q.method, url: q.url, cab: q.headers, corpo: JSON.parse(c) });
  const [codigo, corpo] = respostas[Math.min(pedidos.length, respostas.length) - 1]; r.statusCode = codigo; r.end(corpo); }); });
await new Promise(ok => s.listen(0, '127.0.0.1', ok));
const base = `http://127.0.0.1:${s.address().port}`, OK = [200, '{"publicado":true,"respostas":1}'];
const rodar = async (...rs) => { respostas = rs; const tela = [], log = console.log; console.log = (...x) => tela.push(x.join(' '));
  try { return { codigo: await publicar({ base, espera: 1 }), tela: tela.join('\n') }; } finally { console.log = log; } };
const comProva = () => { process.env.ACTIONS_ID_TOKEN_REQUEST_URL = base + '/prova?v=1'; process.env.ACTIONS_ID_TOKEN_REQUEST_TOKEN = 'pedido'; };
comProva();

await caso('o pedido: a prova no Authorization, sem chave, com os 13 fatos e as 6 aberturas fora do arquivo', async () => {
  const r = await rodar(OK); assert.equal(r.codigo, 0); assert.equal(pedidos.length, 1);
  const { metodo, url, cab, corpo } = pedidos[0];
  assert.deepEqual([metodo, url, cab.authorization, cab['x-ml-chave']], ['POST', '/webhook/api/v1/conhecimento', 'Bearer prova-1', undefined]);
  assert.deepEqual(Object.keys(corpo).sort(), ['arquivo', 'commit', 'fatos', 'precos', 'textos', 'versao_modelo']);
  assert.deepEqual(Object.keys(corpo.fatos).sort(), [...FATOS].sort()); assert.deepEqual(corpo.textos.map(t => t.momento), MOMENTOS);
  for (const t of corpo.textos) { assert.deepEqual(Object.keys(t).sort(), ['aprovado_em', 'id', 'momento', 'texto']); assert.ok(!corpo.arquivo.includes(t.texto)); }
  assert.ok(!corpo.arquivo.includes('## Os fatos') && corpo.arquivo.includes('## As respostas') && !corpo.arquivo.includes(corpo.fatos.cidades_da_prospeccao));
  // O token só aparece no comando que o esconde do log.
  assert.deepEqual(r.tela.split('\n').filter(l => l.includes('prova-1')), ['::add-mask::prova-1']);
});
await caso('o 401 e o erro passageiro tentam de novo, cada vez com outra prova', async () => {
  assert.equal((await rodar([401, '{"erro":"prova"}'], [503, 'fora'], OK)).codigo, 0);
  assert.deepEqual(pedidos.map(p => p.cab.authorization), ['Bearer prova-1', 'Bearer prova-2', 'Bearer prova-3']);
});
await caso('a recusa para na hora e fica vermelha', async () => {
  for (const c of [400, 403, 409]) { pedidos = []; const r = await rodar([c, '{"erro":"x"}']); assert.deepEqual([r.codigo, pedidos.length], [1, 1], String(c)); assert.match(r.tela, /^::error::/m); }
});
await caso('o 200 que não diz que publicou fica vermelho', async () => {
  for (const t of ['<html>ok</html>', '{}', '{"publicado":false}']) assert.equal((await rodar([200, t])).codigo, 1, t);
});
await caso('sem a prova do GitHub, nada é enviado e fica vermelho', async () => {
  github = 500; assert.equal((await rodar(OK)).codigo, 1);
  delete process.env.ACTIONS_ID_TOKEN_REQUEST_URL; assert.equal((await rodar(OK)).codigo, 1); comProva();
  assert.equal(pedidos.length, 0);
});
await caso('a Action: a permissão da prova, nenhum segredo e o endereço do chat.js', () => {
  const y = fs.readFileSync('.github/workflows/maria.yml', 'utf8');
  assert.match(y, /^permissions:\n  contents: read\n  id-token: write/m); assert.doesNotMatch(y, /secrets\.|pull_request/); assert.match(y, /maria_conhecimento\.mjs --endereco/);
  assert.match(enderecoDaMaria(), /^https:\/\/[a-z0-9.-]+$/); assert.equal(pacote().fatos.certificacoes, 'ISO 9001 e ISO 27001');
});
s.closeAllConnections(); s.close();
console.log(`O envio à Maria: ${n} casos certos.`);
