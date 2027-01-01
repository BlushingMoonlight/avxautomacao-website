// Teste de tela das residências: os cartões do Início e as páginas /residencias/<nome>/ (DEC-275; docs/fluxo/residencias.md):
//   node scripts/testes/residencias_paginas.mjs [--motor=chromium|webkit] [--saida=pasta]   (precisa do Playwright)
// O que confere, de 320 a 1920 px, em pé e deitado:
//   - o Início: a seção cabe numa tela; a fila desliza para o lado sem andar a página, e a conta acompanha; o cartão abre a página;
//   - cada página: nada rola para o lado nem sai cortado; a letra de no mínimo 12 px e os alvos de 44 px, também a 130%;
//   - o aviso de que é um exemplo e as cenas à vista, sem rolar; cada cena muda as camadas de luz, também pelo teclado;
//   - o texto sobre a sala e sobre os cartões com 4,5:1, com qualquer cena;
//   - sem JavaScript, a sala aparece acesa e sem botões; a regra de segurança, sem recusa; nada sai para a internet.
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
import { servir } from './apoio/servidor.mjs';
const require = createRequire(import.meta.url);
let pw; try { pw = require('playwright'); } catch { console.log('Falta o Playwright (npm install --no-save playwright).'); process.exit(1); }
const arg = n => (process.argv.find(a => a.startsWith(`--${n}=`)) || '').split('=')[1], saida = arg('saida'); if (saida) fs.mkdirSync(saida, { recursive: true });
const { servidor, base } = await servir(), DADOS = JSON.parse(fs.readFileSync('scripts/dados/residencias.json', 'utf8'));
let falhas = 0; const falha = m => { falhas++; console.log('✗ ' + m); };
for (const motor of arg('motor') ? [arg('motor')] : ['chromium', 'webkit']) {
  let nav; try { nav = await pw[motor].launch(); } catch { console.log(`(sem ${motor} nesta máquina; pulei)`); continue; }
  const abrir = async (l, a, op = {}) => {
    const ctx = await nav.newContext({ viewport: { width: l, height: a }, hasTouch: l < 1100, reducedMotion: 'reduce', ...op }), p = await ctx.newPage(), erros = [];
    if (op.javaScriptEnabled !== false) await ctx.addInitScript(() => { try { localStorage.setItem('avxConsent', 'denied'); } catch (e) {} window.__csp = []; document.addEventListener('securitypolicyviolation', e => window.__csp.push(e.violatedDirective + ' ' + e.blockedURI)); });
    p.on('pageerror', e => erros.push(e.message)); p.on('response', r => { if (r.status() >= 400) erros.push('falta ' + r.url()); });
    await ctx.route(u => !u.href.startsWith(base), r => r.abort()); return { ctx, p, erros };
  };
  const medidas = p => p.evaluate(() => {
    const x = [], raiz = document.documentElement; if (raiz.scrollWidth > innerWidth + 1) x.push(`rola ${raiz.scrollWidth - innerWidth} px para o lado`);
    for (const e of document.querySelectorAll('main *')) {
      if (!e.checkVisibility?.({ visibilityProperty: true })) continue; const r = e.getBoundingClientRect(), texto = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
      if (texto && parseFloat(getComputedStyle(e).fontSize) < 12) x.push(`letra pequena: ${e.textContent}`);
      if (texto && (r.left < -1 || r.right > innerWidth + 1)) x.push(`fora da tela: ${e.textContent.slice(0, 40)}`);
      if (e.matches('a, button') && (r.height < 43.9 || r.width < 43.9)) x.push(`alvo pequeno: ${e.textContent.slice(0, 40)}`);
      if (e.matches('button') && e.scrollWidth > e.clientWidth + 1) x.push(`cortado: ${e.textContent}`);
    }
    return [...new Set(x)];
  });
  // O contraste de cada texto com o que está atrás dele, medido na captura sem o texto
  const contraste = async (p, sel) => {
    const itens = await p.evaluate(s => [...document.querySelectorAll(s)].filter(e => e.checkVisibility()).map(e => { const f = document.createRange(); f.selectNodeContents(e); const r = f.getBoundingClientRect(); return { t: e.textContent.trim().slice(0, 30), cor: getComputedStyle(e).color.match(/[\d.]+/g).slice(0, 3).map(Number), x: r.x, y: r.y, w: r.width, h: r.height }; }).filter(r => r.x >= 0 && r.y >= 0 && r.x + r.w <= innerWidth && r.y + r.h <= innerHeight), sel);
    await p.evaluate(s => document.querySelectorAll(s).forEach(e => { e.style.setProperty('color', 'transparent', 'important'); }), sel); const png = (await p.screenshot()).toString('base64');
    await p.evaluate(s => document.querySelectorAll(s).forEach(e => { e.style.color = ''; }), sel);
    const lousa = await (await nav.newContext()).newPage();
    const r = await lousa.evaluate(async ([png, itens]) => {
      const i = new Image(); i.src = 'data:image/png;base64,' + png; await i.decode(); const c = document.createElement('canvas'); c.width = i.width; c.height = i.height; const g = c.getContext('2d'); g.drawImage(i, 0, 0);
      const lum = c => { const [r, v, b] = c.map(x => { x /= 255; return x <= .04045 ? x / 12.92 : ((x + .055) / 1.055) ** 2.4; }); return .2126 * r + .7152 * v + .0722 * b; };
      return itens.map(e => { const d = g.getImageData(e.x, e.y, Math.max(1, e.w), Math.max(1, e.h)).data, l = []; for (let k = 0; k < d.length; k += 28) l.push(lum([d[k], d[k + 1], d[k + 2]])); l.sort((a, b) => a - b); const fundo = l[Math.floor(l.length * .97)], t = lum(e.cor); return { t: e.t, c: (Math.max(t, fundo) + .05) / (Math.min(t, fundo) + .05) }; }).filter(e => e.c < 4.5);
    }, [png, itens]); await lousa.context().close(); return r.map(e => `"${e.t}" com ${e.c.toFixed(1)}:1`);
  };

  // ---------- 1. Os cartões no Início ----------
  for (const [l, a] of [[344, 620], [360, 581], [390, 664], [412, 732], [768, 1024], [810, 1080], [820, 1106], [820, 1180], [1024, 768], [1440, 900], [1920, 1080]]) {
    const antes = falhas, t = await abrir(l, a), rot = `${motor} ${l} × ${a}, os cartões`; await t.p.goto(base + '/index.html'); await t.p.waitForFunction(() => window.avxCasa);
    await t.p.evaluate(() => document.getElementById('projetos').scrollIntoView({ behavior: 'instant' })); await t.p.waitForTimeout(500);
    await t.p.waitForFunction(() => { const i = document.querySelector('.residencia img'); return i.complete && i.naturalWidth; });
    const m = await t.p.evaluate(() => { const s = document.getElementById('projetos'), f = s.querySelector('.residencias'), c = [...f.querySelectorAll('.residencia')].map(e => e.getBoundingClientRect()); return { sobra: s.offsetHeight - innerHeight, lado: document.documentElement.scrollWidth - innerWidth, n: c.length, igual: new Set(c.map(r => Math.round(r.height))).size, fila: f.scrollWidth > f.clientWidth, ponta: innerWidth - c[1].left, cortado: [...f.querySelectorAll('b, span, i, small')].filter(e => e.scrollWidth > e.clientWidth + 1 && getComputedStyle(e).display !== 'inline').map(e => e.textContent) }; });
    if (m.sobra > 2 || m.lado > 0 || m.n !== DADOS.length || m.igual !== 1 || m.fila !== (l < 700) || (l < 700 && (m.ponta < 24 || m.ponta > 120)) || m.cortado.length) falha(`${rot}: ${JSON.stringify(m)}`);
    const c = await contraste(t.p, '.prova__frase, .residencia :is(b, .residencia__lugar, i, small)'); if (c.length) falha(`${rot}: ${c.join('; ')}`);
    if (saida) await t.p.screenshot({ path: path.join(saida, `${motor}-cartoes-${l}.jpg`), type: 'jpeg', quality: 80 });
    if (l < 700) { const y = await t.p.evaluate(() => scrollY); await t.p.evaluate(() => { const f = document.querySelector('.residencias'); f.scrollTo({ left: f.scrollWidth, behavior: 'instant' }); }); await t.p.waitForFunction(() => document.querySelector('.residencias__conta').textContent === '6 de 6', null, { timeout: 5000 }).catch(() => falha(`${rot}: a conta não chegou ao 6`)); if (await t.p.evaluate(() => scrollY) !== y) falha(`${rot}: deslizar para o lado andou a página`); }
    await t.p.locator('.residencia').last().focus(); await t.p.keyboard.press('Enter'); await t.p.waitForURL(/\/residencias\/trevi\/$/).catch(() => falha(`${rot}: o cartão não abriu a página`));
    if (t.erros.length) falha(`${rot}: ${t.erros.join(' | ')}`); await t.ctx.close(); if (falhas === antes) console.log(`✓ ${rot}`);
  }
  // O dedo de verdade sobre a fila (só o Chromium aceita o toque simulado): para o lado, a fila; para cima, a próxima parada
  if (motor === 'chromium') {
    const t = await abrir(360, 581, { isMobile: true, hasTouch: true, reducedMotion: 'no-preference' }); await t.p.goto(base + '/index.html'); await t.p.waitForFunction(() => window.avxCasa); await t.p.evaluate(() => window.avxCasa.ir('cozinha')); await t.p.waitForTimeout(1500); const cdp = await t.ctx.newCDPSession(t.p);
    const dedo = async (dx, dy) => { const e = (type, x, y) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints: type === 'touchEnd' ? [] : [{ x, y }] }); await e('touchStart', 230, 330); for (let k = 1; k <= 10; k++) { await e('touchMove', 230 + dx * k / 10, 330 + dy * k / 10); await t.p.waitForTimeout(16); } await e('touchEnd'); await t.p.waitForTimeout(1500); return t.p.evaluate(() => ({ topo: Math.round(document.getElementById('projetos').getBoundingClientRect().top), fila: document.querySelector('.residencias').scrollLeft, conta: document.querySelector('.residencias__conta').textContent })); };
    const chega = await dedo(0, -150), lado = await dedo(-190, 6), sai = await dedo(4, -150);
    if (chega.topo !== 0) falha(`${motor}, o dedo: não chegou às residências (${chega.topo})`); if (lado.topo !== 0 || lado.fila < 100 || lado.conta !== '2 de 6') falha(`${motor}, o dedo: para o lado (${JSON.stringify(lado)})`); if (sai.topo > -500) falha(`${motor}, o dedo: um gesto para cima, sobre a fila, não passou (${sai.topo})`); else console.log(`✓ ${motor}: o dedo sobre a fila, para o lado e para cima`); await t.ctx.close();
  }

  // ---------- 2. As páginas ----------
  for (const [l, a, letra] of [[320, 568], [360, 581], [360, 581, 20.8], [412, 732], [667, 375], [740, 360], [844, 390], [932, 430], [768, 1024], [820, 1180], [1024, 768], [1440, 900], [1920, 1080]]) {
    const antes = falhas, rot0 = `${motor} ${l} × ${a}${letra ? ', letra a 130%' : ''}`;
    for (const r of DADOS) {
      const t = await abrir(l, a), rot = `${rot0}, ${r.endereco}`; await t.p.goto(`${base}/residencias/${r.endereco}/`); if (letra) await t.p.evaluate(x => { document.documentElement.style.fontSize = x + 'px'; }, letra);
      await t.p.waitForFunction(() => [...document.querySelectorAll('.res-sala img')].every(i => i.complete && i.naturalWidth)); const x = await medidas(t.p); if (x.length) falha(`${rot}: ${x.slice(0, 3).join('; ')}`);
      // A etiqueta na foto da sala, inteira, na primeira tela e com nada por cima, em toda largura; e nas outras imagens de cena
      const et = await t.p.evaluate(() => { const e = document.querySelector('.res-sala .res-etiqueta'), r = e.getBoundingClientRect(), topo = document.querySelector('.site-topo').getBoundingClientRect().bottom, c = document.querySelector('.res-canto').getBoundingClientRect(), s = getComputedStyle(e); return { texto: e.textContent, vista: e.checkVisibility() && r.width > 60 && r.top >= topo - 1 && r.bottom <= innerHeight && r.left >= 0 && r.right <= innerWidth + 1, briga: r.bottom > c.top && r.left < c.right, letra: parseFloat(s.fontSize), todas: document.querySelectorAll('.res-segundo .res-etiqueta, .res-proxima .res-etiqueta').length }; });
      if (et.texto !== 'Imagem ilustrativa' || !et.vista || et.briga || et.letra < 12 || et.todas !== 2) falha(`${rot}: a etiqueta da foto (${JSON.stringify(et)})`);
      // O canto escuro atrás do texto não usa filter: no motor do Safari, ele deixava um retângulo preto no alto da foto
      if (await t.p.evaluate(() => getComputedStyle(document.querySelector('.res-canto'), '::before').filter) !== 'none') falha(`${rot}: o canto escuro usa filter`);
      if (!letra && l >= 344 && a >= 560) { const f = await t.p.evaluate(() => Math.round(document.querySelector('.res-aviso').getBoundingClientRect().bottom - innerHeight)); if (f > 0) falha(`${rot}: o aviso de exemplo passa da primeira tela (${f} px)`); }
      for (const s of ['.res-segundo img', '.res-proxima img']) { await t.p.locator(s).scrollIntoViewIfNeeded(); await t.p.waitForFunction(x => { const i = document.querySelector(x); return i.complete && i.naturalWidth; }, s, { timeout: 15000 }).catch(() => falha(`${rot}: a imagem ${s} não carregou`)); }
      await t.p.evaluate(() => scrollTo({ top: 0, behavior: 'instant' })); const b = t.p.locator('.res-cenas button');
      for (let k = 0; k < 3; k++) {
        if (k) { await b.nth(k).focus(); await t.p.keyboard.press('Enter'); } const c = r.cenas[k];
        const e = await t.p.evaluate(() => ({ luz: +getComputedStyle(document.querySelector('.res-luz--geral')).opacity, cena: +getComputedStyle(document.querySelector('.res-luz--cena')).opacity, diz: document.querySelector('.res-diz').textContent, ligada: document.querySelector('.res-cenas [aria-pressed="true"]').textContent }));
        if (Math.abs(e.luz - c.luz / 100) > .01 || Math.abs(e.cena - c.cena / 100) > .01 || e.diz !== c.diz || e.ligada !== c.nome) falha(`${rot}, ${c.nome}: ${JSON.stringify(e)}`);
        if (!letra && [360, 820, 1024, 1440, 1920].includes(l)) { await t.p.evaluate(() => scrollTo(0, 0)); const q = await contraste(t.p, '.res-canto > :is(h1, .res-lugar, .res-diz, .res-aviso)'); if (q.length) falha(`${rot}, ${c.nome}: ${q.join('; ')}`); }
        if (saida && [360, 820, 1440].includes(l) && !letra) await t.p.screenshot({ path: path.join(saida, `${motor}-${r.endereco}-${l}-${k + 1}.jpg`), type: 'jpeg', quality: 80 });
      }
      const csp = (await t.p.evaluate(() => window.__csp)).filter(x => !(motor === 'webkit' && /^style-src/.test(x)));   // no WebKit, a captura do Playwright põe um <style>, que a regra recusa
      if (csp.length) t.erros.push('CSP ' + csp[0]); if (t.erros.length) falha(`${rot}: ${t.erros.join(' | ')}`); await t.ctx.close();
    }
    if (falhas === antes) console.log(`✓ ${rot0}: as ${DADOS.length} páginas, com as três cenas`);
  }
  const s = await abrir(390, 844, { javaScriptEnabled: false }); await s.p.goto(`${base}/residencias/${DADOS[0].endereco}/`); if (await s.p.locator('.res-cenas').isVisible() || !await s.p.locator('.res-luz--geral').isVisible()) falha(`${motor}: sem JavaScript, os botões aparecem ou a sala está apagada`); else console.log(`✓ ${motor}: sem JavaScript`); await s.ctx.close();
  await nav.close();
}
servidor.close(); console.log(falhas ? `\n${falhas} falha(s).` : '\nTudo certo.'); process.exit(falhas ? 1 : 0);
