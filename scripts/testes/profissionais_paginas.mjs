// Teste de tela das páginas de arquitetos e de incorporadoras (DEC-284; docs/fluxo/profissionais.md):
//   node scripts/testes/profissionais_paginas.mjs [--motor=chromium|webkit] [--saida=pasta]   (precisa do Playwright)
// O que confere, de 320 a 1920 px, também com a letra a 150%:
//   - nada rola para o lado nem sai da tela; a letra de no mínimo 12 px e os alvos de 44 px; o topo numa linha só;
//   - o "Marcar a reunião" na primeira tela do celular; a foto com a etiqueta;
//   - os links dos dois PDFs, nos endereços que a publicação gera;
//   - do "Marcar a reunião" de cada página, o formulário do Início já chega com o tipo certo escolhido;
//   - a regra de segurança, sem recusa; nada sai para a internet.
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
import { servir } from './apoio/servidor.mjs'; import { PAGINAS, PDFS } from '../montar/profissionais_montar.mjs';
const require = createRequire(import.meta.url);
let pw; try { pw = require('playwright'); } catch { console.log('Falta o Playwright (npm install --no-save playwright).'); process.exit(1); }
const arg = n => (process.argv.find(a => a.startsWith(`--${n}=`)) || '').split('=')[1], saida = arg('saida'); if (saida) fs.mkdirSync(saida, { recursive: true });
const TIPO = { arquitetos: 'parceria-arquiteto', incorporadoras: 'incorporadora' };
const { servidor, base } = await servir(); let falhas = 0; const falha = m => { falhas++; console.log('✗ ' + m); };
for (const motor of arg('motor') ? [arg('motor')] : ['chromium', 'webkit']) {
  let nav; try { nav = await pw[motor].launch(); } catch (e) { if (arg('motor')) { falha(`${motor} não abriu: ${e.message.split('\n')[0]}`); continue; } console.log(`(sem ${motor} nesta máquina; pulei)`); continue; }
  const abrir = async (l, a) => {
    const ctx = await nav.newContext({ viewport: { width: l, height: a }, hasTouch: l < 1100, reducedMotion: 'reduce' }), p = await ctx.newPage(), erros = [];
    await ctx.addInitScript(() => { try { localStorage.setItem('avxConsent', 'denied'); } catch (e) {} window.__csp = []; document.addEventListener('securitypolicyviolation', e => window.__csp.push(e.violatedDirective + ' ' + e.blockedURI)); });
    p.on('pageerror', e => erros.push(e.message)); p.on('response', r => { if (r.status() >= 400) erros.push('falta ' + r.url()); });
    await ctx.route(u => !u.href.startsWith(base), r => r.abort()); return { ctx, p, erros };
  };
  for (const { endereco } of PAGINAS) {
    for (const [l, a, letra] of [[320, 568], [360, 640], [360, 640, 24], [390, 844], [768, 1024], [820, 1180], [1024, 768], [1024, 768, 24], [1440, 900], [1920, 1080]]) {
      const antes = falhas, rot = `${motor}, /${endereco}/, ${l} × ${a}${letra ? ', letra a 150%' : ''}`, t = await abrir(l, a);
      await t.p.goto(`${base}/${endereco}/`); if (letra) await t.p.evaluate(x => { document.documentElement.style.fontSize = x + 'px'; }, letra);
      await t.p.evaluate(() => document.fonts.ready);
      const x = await t.p.evaluate(() => {
        const x = [], raiz = document.documentElement; if (raiz.scrollWidth > innerWidth + 1) x.push(`rola ${raiz.scrollWidth - innerWidth} px para o lado`);
        for (const e of document.querySelectorAll('header *, main *, footer *')) {
          if (!e.checkVisibility()) continue; const r = e.getBoundingClientRect(), texto = [...e.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
          if (texto && parseFloat(getComputedStyle(e).fontSize) < 12) x.push(`letra pequena: ${e.textContent.slice(0, 40)}`);
          if (texto && (r.left < -1 || r.right > innerWidth + 1 || e.scrollWidth > e.clientWidth + 1 && e.clientWidth)) x.push(`fora da tela: ${e.textContent.slice(0, 40)}`);
          if (e.matches('a, button, summary') && (r.height < 43.9 || r.width < 43.9)) x.push(`alvo pequeno: ${e.textContent.slice(0, 40)}`);
        }
        for (const e of document.querySelectorAll('.site-menu a, .site-topo__acao')) if (e.checkVisibility()) { const f = document.createRange(); f.selectNodeContents(e); if (f.getClientRects().length > 1) x.push(`o topo quebra em duas linhas: ${e.textContent}`); }
        const atual = document.querySelectorAll('.site-menu [aria-current="page"]').length; if (atual !== 1) x.push(`${atual} destinos marcados no menu`);
        return [...new Set(x)];
      });
      if (x.length) falha(`${rot}: ${x.slice(0, 4).join('; ')}`);
      const acao = await t.p.locator('.prof-alto .botao--principal').boundingBox(); if (!letra && a >= 640 && acao.y + acao.height > a) falha(`${rot}: a ação ficou fora da primeira tela`);
      if (await t.p.locator('.foto figcaption').textContent() !== 'Imagem ilustrativa') falha(`${rot}: a foto sem a etiqueta`);
      if (saida && !letra && [390, 820, 1024, 1440].includes(l)) await t.p.screenshot({ path: path.join(saida, `${motor}-${endereco}-${l}.jpg`), type: 'jpeg', quality: 80, fullPage: true });
      const csp = (await t.p.evaluate(() => window.__csp)).filter(c => !(motor === 'webkit' && /^style-src/.test(c)));   // no WebKit, a captura do Playwright põe um <style>, que a regra recusa
      if (csp.length) t.erros.push('CSP ' + csp[0]); if (t.erros.length) falha(`${rot}: ${t.erros.join(' | ')}`); await t.ctx.close(); if (falhas === antes) console.log(`✓ ${rot}`);
    }
    // Do "Marcar a reunião" ao formulário, com o tipo já escolhido
    const t = await abrir(390, 844); await t.p.goto(`${base}/${endereco}/`); await t.p.locator('.prof-alto .botao--principal').click(); await t.p.waitForURL(/\/#contato$/);
    await t.p.waitForFunction(() => document.querySelector('#contact-form')); const tipo = await t.p.locator('#contact-form input[name="subject"]:checked').inputValue();
    if (tipo !== TIPO[endereco]) falha(`${motor}: de /${endereco}/, o formulário chegou com "${tipo}"`); else console.log(`✓ ${motor}: de /${endereco}/, o formulário chega com "${tipo}"`); await t.ctx.close();
  }
  const t = await abrir(1440, 900); await t.p.goto(`${base}/arquitetos/`); const pdfs = await t.p.locator('#documentos a').evaluateAll(l => l.map(a => a.getAttribute('href')));
  if (pdfs.join() !== PDFS.join()) falha(`${motor}: os PDFs da página são ${pdfs.join(', ')}`); await t.ctx.close(); await nav.close();
}
servidor.close(); console.log(falhas ? `\n${falhas} falha(s).` : '\nTudo certo.'); process.exit(falhas ? 1 : 0);
