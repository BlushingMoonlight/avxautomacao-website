// Monta as páginas das residências (/residencias/<endereço>/) e os cartões delas no Início (DEC-275; o fluxo em
// docs/fluxo/residencias.md). Um molde só, aqui; os textos e as cenas no scripts/dados/residencias.json, e as medidas e os
// textos alternativos das imagens no scripts/dados/residencias_imagens.json (gravado pelo scripts/fotos/residencias/levar.py).
// - O nome, o tipo e a cidade são reais. O resto é exemplo: a página diz isso no alto e em cada imagem, e nada afirma o que foi
//   instalado ali. Enquanto for assim: noindex, fora do sitemap e fora dos dados estruturados.
// - O topo e o rodapé vêm do molde dos guias (guias/_fonte/molde.html): um lugar só.
// Uso: node scripts/montar/residencias_montar.mjs (grava) · --conferir (só confere; o verificar_site.mjs chama o mesmo).
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath, pathToFileURL } from 'node:url';
import { regra } from './csp.mjs';
const RAIZ = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..'), ler = f => fs.readFileSync(path.join(RAIZ, f), 'utf8');
export const RESIDENCIAS = JSON.parse(ler('scripts/dados/residencias.json')), IMAGENS = JSON.parse(ler('scripts/dados/residencias_imagens.json'));
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;').replace(/(AVX-[\w&;-]+)/g, '<span class="junto">$1</span>'), puro = s => esc(s).replace(/<[^>]*>/g, '');
const assim = r => r.forma === 'cobertura' ? 'numa cobertura assim' : 'num apartamento assim';
const lugar = r => `${r.bairro ? r.bairro + ', ' : ''}${r.cidade}, ${r.uf}`;
export const AVISO = r => `Imagens ilustrativas: um exemplo do que a AVX faz ${assim(r)}. Não são fotos desta residência.`;
// A mesma etiqueta em toda imagem de cena, no canto de cima à direita, como nos cartões
const ETIQUETA = '<small class="res-etiqueta">Imagem ilustrativa</small>';
const CARTAZES = ['<!-- residencias: começo (scripts/montar/residencias_montar.mjs) -->', '<!-- residencias: fim -->'];

// Uma imagem: em pé no celular comprido e no iPad em pé, deitada no resto
function imagem(raiz, nome, vista, arquivo, { alt = '', classe = '', antes = 'lazy', em = '(orientation: portrait) and (min-height: 640px)' } = {}) {
  const v = IMAGENS[nome][vista], pe = IMAGENS[nome][vista + '-pe'], a = `${raiz}assets/residencias/${arquivo}`;
  if (!v) throw new Error(`residencias_imagens.json: falta ${nome}, ${vista}`);
  const fonte = (f, tipo, media) => `<source type="image/${tipo}"${media ? ` media="${media}"` : ''} srcset="${f}.${tipo}">`;
  return `<picture>${pe ? fonte(a + '-pe', 'avif', em) + fonte(a + '-pe', 'webp', em) : ''}${fonte(a, 'avif')}<img${classe ? ` class="${classe}"` : ''} src="${a}.webp" width="${v.largura}" height="${v.altura}" alt="${puro(alt)}"${antes === 'lazy' ? ' loading="lazy"' : ' fetchpriority="high"'} decoding="async"></picture>`;
}

export function pagina(r, i) {
  const prox = RESIDENCIAS[(i + 1) % RESIDENCIAS.length], n = r.endereco, molde = ler('guias/_fonte/molde.html');
  const topo = molde.match(/<header class="site-topo"[\s\S]*?<\/header>/)[0];
  const rodape = molde.match(/<footer class="miolo site-rodape">[\s\S]*?<\/footer>/)[0].replace('{{RODAPE_GUIAS}}', '<li><a href="/guias/">Guias</a></li>');
  const titulo = `${r.nome}, ${r.cidade} | AVX`, desc = `${r.tipo} em ${lugar(r)}. ${AVISO(r)}`, url = `https://avxautomacao.com.br/residencias/${n}/`;
  const html = `<!DOCTYPE html>
<html lang="pt-BR" data-superficie="site">
<head>
<!-- Montada pelo scripts/montar/residencias_montar.mjs (DEC-275). Nunca edite à mão. -->
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="color-scheme" content="only dark">
<meta name="theme-color" content="#0B0B0C">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-avx.png">
<link rel="apple-touch-icon" href="/assets/favicon-avx.png">
<title>${puro(titulo)}</title>
<meta name="description" content="${puro(desc)}">
<meta name="author" content="AVX">
<meta name="robots" content="noindex">
<meta name="format-detection" content="telephone=no">
<link rel="canonical" href="${url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="AVX">
<meta property="og:url" content="${url}">
<meta property="og:title" content="${puro(titulo)}">
<meta property="og:description" content="${puro(desc)}">
<meta property="og:image" content="https://avxautomacao.com.br/assets/og-avx.png">
<meta property="og:locale" content="pt_BR">
<link rel="preload" href="/assets/fontes/inter-variavel.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/fontes/fontes.css">
<link rel="stylesheet" href="/assets/design/tokens.css">
<link rel="stylesheet" href="/assets/design/componentes.css">
<link rel="stylesheet" href="/assets/site.css">
<link rel="stylesheet" href="/assets/residencias/residencias.css">
<script src="/assets/residencias/cenas.js" defer></script>
</head>
<body class="res">
<a href="#conteudo" class="pular">Pular para o conteúdo</a>
${topo}
<main id="conteudo">
<section class="res-alto" aria-labelledby="res-nome">
<div class="res-sala" data-sala>
${imagem('/', n, 'sala', `${n}-sala-base`, { alt: IMAGENS[n].sala.alt, antes: 'ja' })}
${imagem('/', n, 'sala', `${n}-sala-luz`, { classe: 'res-luz res-luz--geral', antes: 'ja' }).replace(' fetchpriority="high"', '')}
${imagem('/', n, 'sala', `${n}-sala-cena`, { classe: 'res-luz res-luz--cena', antes: 'ja' }).replace(' fetchpriority="high"', '')}
${ETIQUETA}
</div>
<div class="miolo res-alto__texto"><div class="res-canto">
<h1 id="res-nome">${esc(r.nome)}</h1>
<p class="res-lugar">${esc(r.tipo)} · ${esc(lugar(r))}</p>
<div class="res-cenas" role="group" aria-label="Cenas da sala" hidden>${r.cenas.map((c, k) => `<button type="button" aria-pressed="${k === 0}" data-luz="${c.luz}" data-cena="${c.cena}" data-diz="${puro(c.diz)}">${esc(c.nome)}</button>`).join('')}</div>
<p class="res-diz" aria-live="polite" hidden>${esc(r.cenas[0].diz)}</p>
<p class="res-aviso">${esc(AVISO(r))}</p>
</div></div>
</section>
<section class="miolo res-dia" aria-labelledby="res-dia">
<h2 id="res-dia">Um dia ${assim(r)}.</h2>
<ol class="res-momentos">
${r.momentos.map(m => `<li><p class="res-hora">${esc(m.hora)}</p><h3>${esc(m.titulo)}</h3><p>${esc(m.texto)}</p></li>`).join('\n')}
</ol>
</section>
<section class="res-segundo" aria-labelledby="res-segundo">
<figure>${imagem('/', n, 'dois', `${n}-dois`, { alt: IMAGENS[n].dois.alt })}${ETIQUETA}</figure>
<div class="miolo"><h2 id="res-segundo">${esc(r.segundo.titulo)}</h2><p>${esc(r.segundo.texto)}</p></div>
</section>
<section class="miolo res-chamada" aria-labelledby="res-chamada">
<h2 id="res-chamada">E na sua casa?</h2>
<p>Conte como é o imóvel. A equipe da AVX mostra o que cabe nele, numa conversa sem compromisso.</p>
<a class="botao botao--principal" href="/#contato">Marcar a reunião</a>
</section>
<a class="res-proxima" href="/residencias/${prox.endereco}/">${imagem('/', prox.endereco, 'cartao', `${prox.endereco}-cartao`)}${ETIQUETA}<span class="miolo"><span class="res-canto"><small>Próxima residência</small><b>${esc(prox.nome)}</b><span>${esc(prox.tipo)} · ${esc(prox.cidade)}, ${prox.uf}</span></span></span></a>
</main>
${rodape}
</body>
</html>
`;
  return html.replace('<meta name="viewport"', `<meta http-equiv="Content-Security-Policy" content="${regra(html)}">\n<meta name="viewport"`);
}

export function cartoes() {
  return `${CARTAZES[0]}
<ul class="residencias" aria-label="Residências" tabindex="-1">
${RESIDENCIAS.map(r => `<li><a class="residencia" href="residencias/${r.endereco}/"><span class="residencia__foto">${imagem('', r.endereco, 'cartao', `${r.endereco}-cartao`)}<small>Imagem ilustrativa</small></span><b>${esc(r.nome)}</b><span class="residencia__lugar"><span>${esc(r.tipo)}</span><span class="residencia__ponto"> · </span><span>${esc(r.cidade)}, ${r.uf}</span></span><i>Ver o exemplo</i></a></li>`).join('\n')}
</ul>
${CARTAZES[1]}`;
}

export function montar() {
  const ix = ler('index.html'), a = ix.indexOf(CARTAZES[0]), z = ix.indexOf(CARTAZES[1]);
  if (a < 0 || z < a) throw new Error('index.html: não achei os marcadores das residências');
  return { 'index.html': ix.slice(0, a) + cartoes() + ix.slice(z + CARTAZES[1].length), ...Object.fromEntries(RESIDENCIAS.map((r, i) => [`residencias/${r.endereco}/index.html`, pagina(r, i)])) };
}
// O que a página não pode dizer: o que é exemplo não vira fato
const PROIBIDO = /\d+\s*(?:m²|m2|metros quadrados|aparelhos|dispositivos)|instalamos|instalou|foi instalad|morador(?:es|a)?\b|depoimento|economi[az]|construtora|assinad[ao] por|projeto de [A-Z]/i;
export function conferir() {
  const erros = [], sm = ler('sitemap.xml');
  for (const [f, novo] of Object.entries(montar())) if (!fs.existsSync(path.join(RAIZ, f)) || ler(f) !== novo) erros.push(`${f}: não bate com o scripts/dados/residencias.json; rode node scripts/montar/residencias_montar.mjs`);
  if (sm.includes('/residencias/')) erros.push('sitemap.xml: as residências ficam fora enquanto forem exemplo (DEC-275)');
  for (const r of RESIDENCIAS) { const t = JSON.stringify([r.momentos, r.segundo, r.cenas]), m = t.match(PROIBIDO); if (m) erros.push(`residencias.json, ${r.endereco}: "${m[0]}" afirma o que é só exemplo (DEC-275)`); if (r.cenas.length !== 3 || r.momentos.length < 3 || r.momentos.length > 4) erros.push(`residencias.json, ${r.endereco}: são 3 cenas e 3 ou 4 momentos`); }
  return erros;
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  if (process.argv[2] === '--conferir') { const e = conferir(); e.forEach(x => console.log('✗ ' + x)); console.log(e.length ? `${e.length} problema(s).` : `Residências: tudo certo (${RESIDENCIAS.length} páginas).`); process.exit(e.length ? 1 : 0); }
  for (const [f, s] of Object.entries(montar())) { fs.mkdirSync(path.dirname(path.join(RAIZ, f)), { recursive: true }); fs.writeFileSync(path.join(RAIZ, f), s); }
  console.log(`Residências montadas: ${RESIDENCIAS.length} páginas e os cartões do Início.`);
}
