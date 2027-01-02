# AVX: o site

O site público da AVX (avxautomacao.com.br), de automação residencial Bespoke: HTML, CSS e JavaScript simples. O GitHub Pages
publica a `main` pela Action "Material de vendas". Este, o `avxautomacao-website`, é o único repositório da AVX (DEC-277).

Tudo aqui é público, inclusive este arquivo: nada de token, senha, dado de cliente nem detalhe interno.

## O mapa do repositório

"Montado" quer dizer que o arquivo sai de um script de `scripts/montar/`: mude a fonte e monte de novo, nunca à mão.

### Páginas (o endereço é o caminho do arquivo e nunca muda depois de publicado)

| Arquivo | O que é | Montado por |
|---|---|---|
| `index.html` | o Início: a casa que conta a página, o aplicativo de demonstração e o formulário | as imagens da casa, por `casa_montar.mjs`; as perguntas, por `faq_montar.mjs` |
| `catalogo.html` | o simulador de projeto, com os aparelhos em 3D | |
| `guias/` | os guias, um por pasta | tudo, de `guias/_fonte/`, por `guias_montar.mjs` |
| `arquitetos/`, `incorporadoras/` | as páginas de quem projeta e de quem constrói, com os dois PDFs abertos (DEC-284) | tudo, por `profissionais_montar.mjs`, onde mora o texto |
| `residencias/` | uma página por residência, com imagens ilustrativas; fora da busca enquanto for exemplo (DEC-275) | tudo, e os cartões do Início, de `scripts/dados/residencias.json`, por `residencias_montar.mjs` |
| `privacidade.html`, `termos.html` | a Política de Privacidade e os Termos de Uso, com a versão no topo | |
| `material/arquiteto/`, `material/cliente/`, `material/ficha/` | o material de vendas em A4, fora da busca | os PDFs, por `material_pdf.mjs`, na publicação: não entram no repositório |
| `404.html` | página "não encontrada" | |

### Pastas e arquivos de apoio

| Onde | O que é |
|---|---|
| `assets/design/` | o visual: `tokens.css` é a única fonte de cores e tamanhos; `componentes.css`, os componentes da `prototipo/componentes/` |
| `assets/site.css`, `assets/guias.css`, `assets/documento.css` | o topo e o rodapé de todas as páginas, os guias, e a Política com os Termos |
| `assets/inicio/` | o estilo e os scripts só do Início |
| `assets/app/` | a casa e o aplicativo de demonstração: o estado (`casa.js`), a rolagem, o que se move e o assistente (`mordomo.js`) |
| `assets/casa/` | as imagens da casa, em camadas de luz, e os quadros das cortinas e da porta (`movimento/`), por `casa_imagens.py` |
| `assets/residencias/` | as imagens das residências, em camadas de luz (de `scripts/fotos/residencias/`, por `levar.py`), o estilo e as cenas das páginas |
| `assets/profissionais/` | o estilo e as fotos das páginas de arquitetos e de incorporadoras |
| `assets/3d/` | os aparelhos em 3D: os modelos, o motor, as imagens fixas (`imagens/`, por `3d_imagens.mjs`) e o three.js com a licença (`vendor/`) |
| `assets/chat/` | a conversa com a Maria no site |
| `assets/fontes/` | a letra Inter, com a licença |
| `assets/material/` | as fotos do material de vendas |
| `assets/favicon-avx.png`, `assets/og-avx.png`, `assets/logo-avx-quadrado.png` | o ícone, a prévia de compartilhamento e o logo para o Google (`logo_quadrado.mjs`) |
| `maria/` | o que a Maria pode dizer pela AVX e as perguntas; as perguntas frequentes saem daqui. **O endereço é lido de fora: não mude** |
| `prototipo/componentes/` | a página que mostra cada componente do visual em todos os estados; não é publicada |
| `docs/` | o fluxo do site (`fluxo/`); não é publicado |
| `CNAME` | o registro do domínio; o que vale é o dos ajustes do Pages (DEC-277) |
| `robots.txt`, `sitemap.xml`, `llms.txt` | o que os buscadores e os assistentes de IA leem |
| `171422290e3bb6a6311c9291b2229ee4.txt` | a chave pública do aviso IndexNow; não mude o nome nem o conteúdo |
| `scripts/` | as montagens, as conferências e os testes (abaixo) |
| `.github/` | as Actions (`workflows/`), o modelo de pull request e o Dependabot |
| `.gitignore` | o que não entra no repositório: as pastas de saída dos testes e das Actions |
| `CLAUDE.md`, `DECISOES.md`, `SECURITY.md` | as regras de trabalho e de marca, as decisões que valem e como avisar uma falha |

**O que não é publicado:** `scripts/`, `docs/`, `prototipo/`, `.github/`, os `.md` e toda pasta que começa com "_".

## Os scripts

| Pasta | O que tem |
|---|---|
| `scripts/montar/` | o que grava ou publica: os guias, as perguntas, as imagens da casa no Início, as residências, as páginas de arquitetos e de incorporadoras, a regra de segurança (`csp.mjs`), os PDFs (`material_pdf.mjs`) e o aviso ao Bing (`indexnow.mjs`) |
| `scripts/conferir/` | o que roda sem navegador: `verificar_site.mjs` (a conferência geral, que chama outras), `verificar_design.mjs`, `seo.mjs`, `maria_conhecimento.mjs` (confere, publica na Maria e gera o FAQ), o teste da conexão com o n8n antes de publicar na Maria (`conexao_n8n.mjs`), as frases do assistente (`mordomo_frases.mjs`) e os casos do IndexNow, da conexão (`conexao_n8n_casos.mjs`) e do envio à Maria (`maria_publicar_casos.mjs`). Mais o `testes_tela.mjs`, que roda os testes, e o `seo_velocidade.mjs`, que mede no Chrome |
| `scripts/testes/` | os testes de tela, com o servidor da Maria simulado e dados inventados. **Todo `.mjs` desta pasta é um teste** |
| `scripts/testes/apoio/` | o que os testes têm em comum (o site servido na própria máquina); não é teste |
| `scripts/fotos/` | os geradores de imagem: os aparelhos em 3D, a casa, o logo quadrado e as residências (`residencias/`, com as licenças; o alto de cada script diz como usar, e o último passo é o `levar.py`) |
| `scripts/dados/` | os dados que os scripts leem: o manifesto da casa, as residências, as perguntas frequentes e a referência do SEO |

**O nome do teste:** `<página ou parte>_<o que confere>.mjs`, em português, sem sigla nem código. O começo é `inicio`, `simulador`,
`guias`, `residencias`, `profissionais` (arquitetos e incorporadoras) ou `site` (várias páginas).

**Fora das pastas:** só os quatro `scripts/fronteira*`. São o mesmo conferidor em três repositórios (ADR 0026),
com o endereço escrito nele.

O comentário no alto de cada script diz o que ele faz e como usar.

## Como testar

```
node scripts/conferir/verificar_site.mjs       # a conferência geral, sem instalar nada
npm install --no-save playwright@1.63.0 && npx playwright install chromium
node scripts/conferir/testes_tela.mjs          # todos os testes de tela
node scripts/conferir/testes_tela.mjs inicio_  # só os que começam com esse nome
```

`--motor=webkit` roda no motor do Safari os testes que o aceitam. No pull request, o GitHub roda tudo isso sozinho:

| Action | Quando | O que faz |
|---|---|---|
| Conferir pull request | todo pull request | as conferências sem navegador |
| Telas das residências | o PR mexe nas residências, no Início ou no visual | os cartões e as páginas, no Chrome e no Safari |
| Telas do Início | o PR mexe no Início, no aplicativo, na casa, no 3D ou no visual | as paradas, a rolagem e o contraste, no Chrome e no Safari |
| Telas da conversa | o PR mexe na conversa, no aplicativo ou no simulador | a conversa com a Maria, o assistente da casa e o simulador |
| Telas dos guias | o PR mexe nos guias, nos documentos, nas perguntas ou no visual | os guias, as perguntas e a letra a 150% |
| Telas do 3D | o PR mexe no 3D ou no simulador | os aparelhos em 3D do simulador |
| SEO e velocidade | o PR mexe em página, estilo ou imagem | o que o Google lê, a velocidade e as fotos, antes e depois |
| Material de vendas | muda o material ou os `assets/`; e todo Merge | gera os PDFs; no Merge, **publica o site inteiro** |
| Publicar na Maria | Merge que mexe em `maria/`, ou "Run workflow" na `main` | manda o conhecimento, os fatos e as aberturas à Maria, com a prova do GitHub, sem segredo |
| IndexNow | depois de cada publicação | conta ao Bing quais páginas mudaram |

## Como publicar

1. O Claude abre um **pull request** com a mudança e a explicação.
2. O GitHub confere e testa (✓ verde).
3. Um revisor independente confere, e o orquestrador (a sessão que coordena o trabalho) dá o **Merge**.
4. A Action "Material de vendas" gera os PDFs e publica o site.

Para desfazer: no pull request, botão **Revert**, e depois o Merge do pull request de reversão.

## Regra de segurança das páginas

Cada página tem a regra de segurança do navegador (CSP) no começo do arquivo: ela diz de onde a página pode carregar
scripts, estilos, imagens e conexões. Mudou um script escrito na página: rode `node scripts/montar/csp.mjs --gravar`. O GitHub recusa
a página sem a regra ou com a regra desatualizada.

## Pendências, decisões e segurança

- **O que falta mora só na "Lista de tarefas"** (Google Docs do Jean, a lista única). Nunca abra Issue aqui: tudo é público.
- **Decisões:** [DECISOES.md](DECISOES.md). **As regras de marca e de trabalho:** [CLAUDE.md](CLAUDE.md).
- **Falha de segurança:** ver [SECURITY.md](SECURITY.md).
