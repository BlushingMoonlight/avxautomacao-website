// Monta as páginas de quem projeta e de quem constrói: /arquitetos/ e /incorporadoras/ (DEC-284; o fluxo em
// docs/fluxo/profissionais.md). O texto mora aqui; o estilo, no assets/profissionais/profissionais.css.
// - Só o que já está no material de vendas, nos guias ou no conhecimento da Maria. Sem preço, sem prazo de obra, sem número
//   de unidades (a AVX atende quantas forem, DEC-286) e sem tamanho de empreendimento: isso é da reunião.
// - O topo e o rodapé vêm do molde dos guias (guias/_fonte/molde.html): um lugar só. Nenhum JavaScript.
// - Os PDFs abrem sem cadastro. Eles não estão no repositório: a Action "Material de vendas" gera e publica os dois.
// Uso: node scripts/montar/profissionais_montar.mjs (grava) · --conferir (só confere; o verificar_site.mjs chama o mesmo).
import fs from 'node:fs'; import path from 'node:path'; import { fileURLToPath, pathToFileURL } from 'node:url';
import { regra } from './csp.mjs';
const RAIZ = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..'), ler = f => fs.readFileSync(path.join(RAIZ, f), 'utf8');
const SITE = 'https://avxautomacao.com.br';
export const PDFS = ['/material/avx-para-arquitetos.pdf', '/material/avx-ficha-tecnica.pdf'];

const reuniao = '<a class="botao botao--principal" href="/#contato">Marcar a reunião</a>';
const itens = l => l.map(([t, p]) => `<div><h3>${t}</h3><p>${p}</p></div>`).join('\n');
const blocos = (l, n) => `<div class="prof-blocos prof-blocos--${n}">\n${itens(l)}\n</div>`;
const fases = l => `<ol class="prof-fases">\n${l.map(([t, p]) => `<li><h3>${t}</h3><p>${p}</p></li>`).join('\n')}\n</ol>`;
const secao = (id, titulo, corpo, intro = '') => `<section class="miolo prof-secao" aria-labelledby="${id}-titulo" id="${id}">
<h2 id="${id}-titulo">${titulo}</h2>${intro ? `\n<p class="prof-intro">${intro}</p>` : ''}
${corpo}
</section>`;
const links = l => `<ul class="prof-links">\n${l.map(([h, t, p]) => `<li><a href="${h}"><b>${t}</b><span>${p}</span></a></li>`).join('\n')}\n</ul>`;

export const PAGINAS = [
  {
    endereco: 'arquitetos', nome: 'Para arquitetos',
    titulo: 'Automação residencial para arquitetos | AVX',
    descricao: 'O que a AVX entrega ao escritório em cada fase do projeto, quem responde por cada parte da obra e dois documentos em PDF, sem cadastro.',
    h1: 'A automação entra no projeto, antes de fechar o forro.',
    lead: 'A AVX estuda a planta e devolve ao escritório, ambiente por ambiente, o que a obra precisa deixar pronto.',
    segundo: ['#documentos', 'Abrir os documentos em PDF'],
    foto: ['casa-ao-anoitecer', 900, 'Casa de dois andares ao anoitecer, com as luzes acesas e um jardim na frente'],
    corpo: () => [
      secao('recebe', 'O que o escritório recebe.', blocos([
        ['Os pontos, por ambiente', 'Os comandos, o neutro, a rede e o lugar da Central, para compatibilizar com o elétrico, o forro e a marcenaria.'],
        ['A proposta em PDF', 'Ambiente por ambiente, com validade de 15 dias, para avaliar junto com o cliente.'],
        ['A conferência na obra', 'Antes de fechar o forro, a equipe confere os pontos, as caixas e os caminhos, com tudo aberto.'],
        ['Um ponto único de contato', 'Uma pessoa só da equipe acompanha o projeto, e toda mudança de ponto ou de escopo é por escrito.'],
        ['O responsável técnico', 'Geralmente, o eletricista responsável ou, no projeto assinado, o engenheiro. A ART ou o TRT vem quando o arquiteto ou o projeto pede.'],
        ['O suporte fora do escritório', 'Depois da entrega, o cliente fala direto com a AVX.'],
      ], 3)),
      secao('fases', 'Em cada fase do projeto.', fases([
        ['Estudo preliminar', 'As rotinas do cliente e os ambientes que vão ter cenas.'],
        ['Anteprojeto', 'O lugar da Central e do rack, e as janelas com cortina motorizada.'],
        ['Projeto executivo', 'O melhor momento para a AVX entrar: pontos, circuitos e caminhos de cabo ainda mudam sem retrabalho.'],
        ['Infraestrutura', 'A obra executa os eletrodutos, as caixas e a fiação pela lista de pontos.'],
        ['Acabamento', 'As teclas, as tomadas, os motores e a Central entram por parceiros credenciados pela AVX.'],
        ['Entrega', 'As cenas ficam configuradas, e o cliente recebe o acesso e um manual com todas as informações: é o dono do sistema.'],
      ])),
      secao('responde', 'Quem responde por cada parte.', blocos([
        ['O escritório', 'Define as cenas com o cliente e leva os pontos ao elétrico, ao forro e à marcenaria.'],
        ['A AVX', 'Estuda a planta, confere a obra, configura a casa e dá o suporte.'],
        ['A obra', 'Executa a infraestrutura pela lista e corrige o que faltar antes do forro.'],
        ['O cliente', 'Conta como usa a casa, aprova a proposta e recebe o acesso.'],
      ], 4)),
      secao('documentos', 'Os documentos para o projeto.', links([
        [PDFS[0], 'AVX para arquitetos (PDF)', 'O que a automação pede de cada projeto complementar, em que fase entra e quem responde por quê.'],
        [PDFS[1], 'Ficha técnica (PDF)', 'O ponto, a tomada, a rede e o espaço que cada família de produto pede da obra.'],
      ]), 'Dois PDFs em A4, abertos, sem cadastro. Pode mandar ao projetista e ao gestor da obra.'),
      secao('leitura', 'Para ler antes do projeto.', links([
        ['/guias/automacao-no-projeto-de-arquitetura/', 'Automação no projeto de arquitetura', 'O que decidir em cada etapa.'],
        ['/guias/infraestrutura-eletrica-e-rede/', 'Infraestrutura elétrica e de rede', 'O que as normas pedem da obra.'],
        ['/guias/iluminacao-cenas-dimerizacao/', 'Iluminação, cenas e dimerização', 'Como combinar o LED, o driver e o dímer.'],
      ])),
    ],
    chamada: ['Leve a planta, mesmo em estudo.', 'A reunião com a equipe da AVX é gratuita e sem compromisso. A conversa é sobre os pontos, o cronograma e o que fica previsto na obra.'],
  },
  {
    endereco: 'incorporadoras', nome: 'Para incorporadoras',
    titulo: 'Automação residencial para incorporadoras | AVX',
    descricao: 'O que deixar pronto em cada unidade na obra, o que o morador escolhe depois e quem cuida do suporte. Uma proposta por empreendimento.',
    h1: 'Prepare as unidades na obra. O morador escolhe depois.',
    lead: 'A AVX faz uma proposta por empreendimento, quantas forem as unidades, e cada uma é tratada como uma casa, entregue ao morador final.',
    segundo: ['#preparar', 'Ver o que deixar pronto'],
    foto: ['quarto-na-cidade', 900, 'Quarto de apartamento com cortinas abertas e vista para prédios'],
    corpo: () => [
      secao('preparar', 'O que deixar pronto em cada unidade.', blocos([
        ['Neutro nas caixas', 'Em toda caixa de comando: tecla, tomada e motor de cortina.'],
        ['Ponto nas janelas', 'Um ponto elétrico com o neutro perto do trilho, no forro ou na sanca, com acesso para manutenção.'],
        ['Luz em grupos', 'Cada grupo de luz com comando próprio. É o que permite criar cenas.'],
        ['Rede até o rack', 'Tubulação de rede dos pontos até o rack, e pontos de acesso cabeados para o Wi-Fi chegar a todos os ambientes.'],
        ['O lugar da Central', 'Um nicho ventilado e fora da vista, com tomada e ponto de rede.'],
        ['Folga no quadro', 'Espaço para os módulos da automação e para as proteções.'],
      ], 3), 'Com isso feito na obra, a automação entra sem abrir parede. A lista final sai com a proposta.'),
      secao('depois', 'O que fica para o morador escolher.', blocos([
        ['O que automatizar', 'Iluminação, cortinas, climatização, som e segurança, por ambiente.'],
        ['As cenas', 'Receber, jantar, cinema, sair: ajustadas com quem vai morar, na entrega.'],
        ['Como comandar', 'Pelo app no celular, pela voz ou por um toque no interruptor, que funciona sempre.'],
      ], 3)),
      secao('caminho', 'Do empreendimento à unidade entregue.', fases([
        ['A reunião', 'A equipe da AVX conhece o empreendimento: a planta, as unidades, a fase da obra e o cronograma.'],
        ['O estudo da planta', 'A AVX devolve, por ambiente, os pontos de comando, o neutro, a rede e o lugar da Central.'],
        ['A proposta', 'Uma por empreendimento, em PDF, com validade de 15 dias.'],
        ['A conferência', 'Antes de fechar o forro, a equipe confere na obra os pontos, as caixas e os caminhos.'],
        ['A entrega', 'O acesso ao sistema e o manual ficam com quem vai morar, que é o dono dele.'],
      ])),
      secao('suporte', 'Depois das chaves.', blocos([
        ['Quem atende o morador', 'O suporte da automação é da própria AVX.'],
        ['A garantia', '5 anos de garantia com check-ups anuais inclusos. O que fica fora vai escrito na proposta e no contrato.'],
        ['Sem internet', 'Na Central de Controle, processamento 100% local — a casa funciona com ou sem internet.'],
        ['Sem cobrança mensal da AVX', 'O projeto e a instalação são pagos uma vez. O acesso de fora de casa usa um serviço opcional, pago direto a quem o oferece.'],
      ], 4)),
      secao('combinar', 'O que se combina na reunião.', `<ul class="prof-lista">
<li>O número de unidades e as plantas de cada tipo.</li>
<li>O que entra em todas as unidades e o que é escolha de cada comprador.</li>
<li>O cronograma da obra e as datas de conferência antes do forro.</li>
<li>Como a AVX atende um empreendimento desse porte, antes de qualquer compromisso.</li>
<li>Os documentos da entrega, com a ART ou o TRT quando o projeto pede.</li>
</ul>`),
      secao('documentos', 'Para a equipe de projeto.', links([
        ['/arquitetos/#documentos', 'Os documentos técnicos', 'Dois PDFs, abertos, com o que a automação pede da obra.'],
        ['/guias/infraestrutura-eletrica-e-rede/', 'Infraestrutura elétrica e de rede', 'O que as normas pedem da obra.'],
      ])),
    ],
    chamada: ['Traga a planta do empreendimento.', 'A reunião com a equipe da AVX é gratuita e sem compromisso, na planta ou com a obra em andamento.'],
  },
];

export function pagina(p) {
  const molde = ler('guias/_fonte/molde.html'), url = `${SITE}/${p.endereco}/`, [foto, alto, alt] = p.foto, f = `/assets/profissionais/${foto}`;
  const topo = molde.match(/<header class="site-topo"[\s\S]*?<\/header>/)[0].replaceAll(`<a href="/${p.endereco}/">`, `<a href="/${p.endereco}/" aria-current="page">`);
  const rodape = molde.match(/<footer class="miolo site-rodape">[\s\S]*?<\/footer>/)[0].replace('{{RODAPE_GUIAS}}', '<li><a href="/guias/">Guias</a></li>');
  const dados = { '@context': 'https://schema.org', '@graph': [
    { '@type': 'WebPage', '@id': url, url, name: p.titulo.replace(' | AVX', ''), description: p.descricao, inLanguage: 'pt-BR', publisher: { '@type': 'Organization', name: 'AVX', url: SITE + '/' } },
    { '@type': 'BreadcrumbList', itemListElement: [{ '@type': 'ListItem', position: 1, name: 'AVX', item: SITE + '/' }, { '@type': 'ListItem', position: 2, name: p.nome, item: url }] },
  ] };
  const html = `<!DOCTYPE html>
<html lang="pt-BR" data-superficie="site">
<head>
<!-- Montada pelo scripts/montar/profissionais_montar.mjs (DEC-284). Nunca edite à mão. -->
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="color-scheme" content="only dark">
<meta name="theme-color" content="#0B0B0C">
<link rel="icon" type="image/png" sizes="32x32" href="/assets/favicon-avx.png">
<link rel="apple-touch-icon" href="/assets/favicon-avx.png">
<title>${p.titulo}</title>
<meta name="description" content="${p.descricao}">
<meta name="author" content="AVX">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="format-detection" content="telephone=no">
<link rel="canonical" href="${url}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="AVX">
<meta property="og:url" content="${url}">
<meta property="og:title" content="${p.titulo}">
<meta property="og:description" content="${p.descricao}">
<meta property="og:image" content="${SITE}/assets/og-avx.png">
<meta property="og:image:alt" content="AVX — Automação Residencial Bespoke">
<meta property="og:locale" content="pt_BR">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="${p.titulo}">
<meta name="twitter:description" content="${p.descricao}">
<meta name="twitter:image" content="${SITE}/assets/og-avx.png">
<link rel="preload" href="/assets/fontes/inter-variavel.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/fontes/fontes.css">
<link rel="stylesheet" href="/assets/design/tokens.css">
<link rel="stylesheet" href="/assets/design/componentes.css">
<link rel="stylesheet" href="/assets/site.css">
<link rel="stylesheet" href="/assets/profissionais/profissionais.css">
<script type="application/ld+json">${JSON.stringify(dados)}</script>
</head>
<body class="prof">
<a href="#conteudo" class="pular">Pular para o conteúdo</a>
${topo}
<main id="conteudo">
<section class="miolo prof-alto" aria-labelledby="prof-titulo">
<div class="prof-alto__texto">
<h1 id="prof-titulo">${p.h1}</h1>
<p class="prof-lead">${p.lead}</p>
<div class="prof-acoes">${reuniao}<a class="prof-elo" href="${p.segundo[0]}">${p.segundo[1]}</a></div>
</div>
<figure class="foto"><img src="${f}-1200.webp" srcset="${f}-760.webp 760w, ${f}-1200.webp 1200w" sizes="(min-width: 64rem) 46vw, 92vw" width="1200" height="${alto}" alt="${alt}" fetchpriority="high" decoding="async"><figcaption>Imagem ilustrativa</figcaption></figure>
</section>
${p.corpo().join('\n')}
<section class="miolo prof-secao prof-chamada" aria-labelledby="prof-chamada">
<h2 id="prof-chamada">${p.chamada[0]}</h2>
<p class="prof-intro">${p.chamada[1]}</p>
${reuniao}
</section>
</main>
${rodape}
</body>
</html>
`;
  return html.replace('<meta name="viewport"', `<meta http-equiv="Content-Security-Policy" content="${regra(html)}">\n<meta name="viewport"`);
}

export const montar = () => Object.fromEntries(PAGINAS.map(p => [`${p.endereco}/index.html`, pagina(p)]));
// O que estas páginas não podem dizer: preço, comissão, número de unidades nem prazo de obra (DEC-284)
const PROIBIDO = /R\$|comiss(?:ão|ões)|reserva técnica|desconto|\b\d+\s*(?:unidades|apartamentos|torres|empreendimentos|obras|m²)|construtora/i;
export function conferir() {
  const erros = [], sm = ler('sitemap.xml'), publica = ler('.github/workflows/material.yml') + ler('scripts/montar/material_pdf.mjs');
  for (const [f, novo] of Object.entries(montar())) {
    if (!fs.existsSync(path.join(RAIZ, f)) || ler(f) !== novo) erros.push(`${f}: não bate com a fonte; rode node scripts/montar/profissionais_montar.mjs`);
    const m = novo.slice(novo.indexOf('<main')).match(PROIBIDO); if (m) erros.push(`${f}: "${m[0]}" não entra nesta página (DEC-284)`);
    if (!sm.includes(`<loc>${SITE}/${f.replace('index.html', '')}</loc>`)) erros.push(`sitemap.xml: falta /${f.replace('index.html', '')}`);
  }
  for (const a of PDFS) if (!publica.includes(path.posix.basename(a))) erros.push(`${a}: a página abre este PDF, que a publicação não gera mais`);
  return erros;
}
if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  if (process.argv[2] === '--conferir') { const e = conferir(); e.forEach(x => console.log('✗ ' + x)); console.log(e.length ? `${e.length} problema(s).` : 'Arquitetos e incorporadoras: tudo certo.'); process.exit(e.length ? 1 : 0); }
  for (const [f, s] of Object.entries(montar())) { fs.mkdirSync(path.dirname(path.join(RAIZ, f)), { recursive: true }); fs.writeFileSync(path.join(RAIZ, f), s); }
  console.log(`Montadas: ${PAGINAS.map(p => `/${p.endereco}/`).join(' e ')}.`);
}
