// Teste de tela do 3D dos aparelhos (DEC-239), no Chromium e, se houver, no WebKit (o motor do Safari):
//   node scripts/testes/simulador_aparelhos_3d.mjs [--saida=pasta]   (padrão: ./telas-3d, no .gitignore; precisa do Playwright)
// O do Início (um aparelho por parada) é o scripts/testes/inicio_paradas_e_aplicativo.mjs. O que confere, em 390, 820 e 1024 px:
//   - no simulador, nada de 3D até o toque; o toque vira 3D no mesmo lugar e do mesmo tamanho, outro toque volta;
//     o AVX-Suporte Retrátil tem imagem, 3D e quantidade, como os outros (DEC-247);
//   - dois toques enquanto o 3D carrega abrem um só, e o seguinte volta à imagem;
//   - com uma regra de segurança (CSP) que só deixa o 'self' no script (sem eval, sem WebAssembly, sem Worker, sem
//     blob), o 3D abre igual; e nada é pedido fora do site pelo 3D.
// As capturas ficam na pasta de saída.
import fs from 'node:fs'; import path from 'node:path'; import { createRequire } from 'node:module';
import { servir } from './apoio/servidor.mjs';
const require = createRequire(import.meta.url);
let pw;
try { pw = require('playwright'); } catch { console.log('Falta o Playwright (npm install --no-save playwright).'); process.exit(1); }
const saida = path.resolve((process.argv.find(a => a.startsWith('--saida=')) || '--saida=telas-3d').slice(8));
fs.mkdirSync(saida, { recursive: true });
// A regra de segurança do teste: o 3D precisa só disto (o 'unsafe-inline' é dos scripts que a página já tem).
const CSP = "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline'; img-src 'self' data: https:; font-src 'self'; connect-src 'self' https:; worker-src 'none'; object-src 'none'";
const { servidor, base } = await servir({ cabecalhos: { 'content-security-policy': CSP } });
const BASE = base;
let falhas = 0; const falha = m => { falhas++; console.log('✗ ' + m); };
const LARGURAS = [[390, 844], [820, 1180], [1024, 768]];
const motores = [['chromium', pw.chromium], ['webkit', pw.webkit]];
for (const [nomeMotor, tipo] of motores) {
  let browser;
  try { browser = await tipo.launch(nomeMotor === 'chromium' && process.env.CHROMIUM ? { executablePath: process.env.CHROMIUM } : {}); }
  catch { console.log(`(sem ${nomeMotor} nesta máquina; pulei)`); continue; }
  for (const [w, h] of LARGURAS) {
    for (const reduzido of [false, true]) {
      if (reduzido && w !== 390) continue;
      const ctx = await browser.newContext({ viewport: { width: w, height: h }, deviceScaleFactor: 2, reducedMotion: reduzido ? 'reduce' : 'no-preference', hasTouch: w < 1024 });
      // O aviso de cookies fica de fora: o consentimento já vem gravado (recusado, para o Analytics nem carregar).
      await ctx.addInitScript(() => { try { localStorage.setItem('avxConsent', 'denied'); } catch (e) {} });
      // A conversa do site pergunta sozinha se está no ar (DEC-249): o teste responde "desligado" e nunca chama o servidor de verdade.
      await ctx.route('**/webhook/**', r => r.fulfill({ status: 200, contentType: 'application/json', body: '{"codigo":"desligado"}',
        headers: { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': 'POST' } }));
      const page = await ctx.newPage();
      const erros = [], pedidos = [];
      page.on('pageerror', e => erros.push(e.message));
      // No WebKit, a captura do Playwright põe um <style> na página, que a CSP da página recusa: esse aviso é do teste
      // (ignorado só no WebKit).
      page.on('console', m => { if (m.type() === 'error' && /3d|three|WebGL|Content Security/i.test(m.text()) && !(nomeMotor === 'webkit' && /Refused to apply a stylesheet/.test(m.text()))) erros.push(m.text()); });
      page.on('request', q => pedidos.push(q.url()));
      const rot = `${nomeMotor} ${w}px${reduzido ? ' (menos movimento)' : ''}`;
      // ---------- o simulador ----------
      await page.goto(BASE + '/catalogo.html'); await page.waitForLoadState('load');
      if (await page.locator('.avx3d-mini').count() !== 34) falha(`${rot}: o simulador não tem as 34 imagens`);
      if (await page.locator('#card-avx-suporte-retratil [data-acao]').count() !== 2) falha(`${rot}: o AVX-Suporte Retrátil está sem a quantidade, diferente dos outros (DEC-247)`);
      if (pedidos.some(u => /motor\.js|three\./.test(u))) falha(`${rot}: o simulador baixou o 3D antes do toque`);
      const mini = page.locator('.avx3d-mini[data-avx3d="avx-touchpad-3"]');
      await mini.scrollIntoViewIfNeeded();
      const antes = await mini.boundingBox();
      await mini.click();
      try { await page.waitForFunction(() => document.querySelector('.avx3d-mini[data-avx3d="avx-touchpad-3"]').classList.contains('avx3d--pronto'), null, { timeout: 20000 }); }
      catch { falha(`${rot}: o toque na imagem não virou 3D`); }
      const depois = await mini.boundingBox();
      if (Math.abs(antes.width - depois.width) > 0.5 || Math.abs(antes.y - depois.y) > 0.5) falha(`${rot}: o 3D não ficou no mesmo lugar e do mesmo tamanho da imagem`);
      if (await mini.getAttribute('aria-pressed') !== 'true') falha(`${rot}: a imagem aberta não diz que está em 3D`);
      await page.keyboard.press('ArrowLeft').catch(() => {});
      await mini.locator('..').screenshot({ path: path.join(saida, `${nomeMotor}-${w}${reduzido ? '-reduzido' : ''}-simulador-3d.png`) });
      await mini.click();
      await page.waitForTimeout(100);
      if (await mini.getAttribute('aria-pressed') !== 'false' || await mini.locator('canvas').count()) falha(`${rot}: o segundo toque não voltou à imagem`);
      // Na rede lenta, a pessoa toca de novo antes de o 3D chegar: entra um só, e o toque seguinte volta à imagem
      if (w === 390 && !reduzido) {
        await page.route('**/assets/3d/motor.js', async r => { await new Promise(ok => setTimeout(ok, 800)); await r.continue().catch(() => {}); });
        await page.reload(); await page.waitForLoadState('load'); await mini.scrollIntoViewIfNeeded();
        await mini.click(); await page.waitForTimeout(200); await mini.click();
        await page.waitForFunction(() => document.querySelector('.avx3d-mini[data-avx3d="avx-touchpad-3"]').classList.contains('avx3d--pronto'), null, { timeout: 20000 }).catch(() => falha(`${rot}: com dois toques, o 3D não abriu`));
        if (await mini.locator('canvas').count() !== 1) falha(`${rot}: dois toques enquanto carregava abriram dois 3D no mesmo lugar`);
        await mini.click(); await page.waitForTimeout(500);
        if (await mini.locator('canvas').count() || await mini.evaluate(x => x.classList.contains('avx3d--pronto'))) falha(`${rot}: depois de dois toques no carregamento, não voltou à imagem`);
      }
      if (await page.evaluate(() => document.documentElement.scrollWidth > innerWidth)) falha(`${rot}: o simulador rola para o lado`);
      const fora = pedidos.filter(u => /assets\/3d/.test(u) && !u.startsWith(BASE));
      if (fora.length) falha(`${rot}: o 3D pediu algo fora do site: ${fora[0]}`);
      if (erros.length) falha(`${rot}: erro na página: ${erros[0]}`);
      console.log(`✓ ${rot}`);
      await ctx.close();
    }
  }
  await browser.close();
}
servidor.close();
if (falhas) { console.log(`${falhas} falha(s).`); process.exit(1); }
console.log('O 3D passou em tudo.');
