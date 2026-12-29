// Roda os testes de tela: todo .mjs de scripts/testes/ (a pasta apoio/ não é teste), um de cada vez, sem lista à mão.
//   node scripts/conferir/testes_tela.mjs                    todos      (precisa do Playwright)
//   node scripts/conferir/testes_tela.mjs inicio_            só os que começam com esse nome
//   node scripts/conferir/testes_tela.mjs --listar           só mostra quais são
// O que mais vier com "--" vai para cada teste (--motor=webkit, --saida=pasta). No pull request, cada Action roda os da sua parte,
// e o verificar_site.mjs recusa teste que nenhuma Action chama.
import fs from 'node:fs'; import path from 'node:path'; import { spawnSync } from 'node:child_process'; import { fileURLToPath, pathToFileURL } from 'node:url';

export const PASTA = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../testes');
export const testes = () => fs.readdirSync(PASTA).filter(f => f.endsWith('.mjs')).sort();

if (process.argv[1] && import.meta.url === pathToFileURL(path.resolve(process.argv[1])).href) {
  const args = process.argv.slice(2), lista = args.includes('--listar'), nomes = args.filter(a => !a.startsWith('--')), resto = args.filter(a => a.startsWith('--') && a !== '--listar');
  const quais = testes().filter(f => !nomes.length || nomes.some(n => f.startsWith(n)));
  if (!quais.length) { console.log(`Nenhum teste começa com ${nomes.join(' nem ')}. Os que existem: ${testes().join(', ')}`); process.exit(1); }
  if (lista) { console.log(quais.join('\n')); process.exit(0); }
  const falhou = quais.filter(f => { console.log(`\n== ${f}`); return spawnSync(process.execPath, [path.join(PASTA, f), ...resto], { stdio: 'inherit' }).status !== 0; });
  console.log(falhou.length ? `\n${falhou.length} de ${quais.length} testes falharam: ${falhou.join(', ')}` : `\n${quais.length} testes: tudo certo.`);
  process.exit(falhou.length ? 1 : 0);
}
