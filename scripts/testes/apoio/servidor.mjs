// O site servido na própria máquina, para os testes de tela: serve os arquivos do repositório numa porta livre de 127.0.0.1.
// Não é teste. Quem usa: os scripts/testes/*.mjs.
//   const { raiz, base, servidor } = await servir({ cabecalhos: {}, erro404: false });   no fim, servidor.close()
// cabecalhos: o que vai a mais em toda resposta (a regra de segurança do 3D). erro404: o endereço que não existe recebe o
// 404.html da raiz, como no GitHub Pages; sem ele, a resposta é vazia.
import fs from 'node:fs'; import path from 'node:path'; import http from 'node:http'; import { fileURLToPath } from 'node:url';

export const raiz = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../..');
const TIPOS = { '.html': 'text/html; charset=utf-8', '.css': 'text/css', '.js': 'text/javascript', '.json': 'application/json', '.woff2': 'font/woff2', '.png': 'image/png', '.jpg': 'image/jpeg', '.webp': 'image/webp', '.avif': 'image/avif', '.svg': 'image/svg+xml', '.xml': 'application/xml', '.txt': 'text/plain' };

export async function servir({ cabecalhos = {}, erro404 = false } = {}) {
  const existe = f => f.startsWith(raiz) && fs.existsSync(f);
  const servidor = http.createServer((q, r) => {
    let f = path.join(raiz, decodeURIComponent(q.url.split(/[?#]/)[0])), estado = 200;
    if (existe(f) && fs.statSync(f).isDirectory()) f = path.join(f, 'index.html');
    if (!existe(f)) { if (!erro404) { r.writeHead(404); return r.end(); } estado = 404; f = path.join(raiz, '404.html'); }
    r.writeHead(estado, { 'content-type': TIPOS[path.extname(f)] || 'application/octet-stream', ...cabecalhos }); fs.createReadStream(f).pipe(r);
  }).listen(0, '127.0.0.1');
  await new Promise(ok => servidor.on('listening', ok));
  return { raiz, servidor, base: `http://127.0.0.1:${servidor.address().port}` };
}
