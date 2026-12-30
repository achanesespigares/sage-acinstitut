// web.cjs · recorre la web inglesa entera a dos anchos: abre cada página, lleva cada visualizador hasta el final y busca
// errores, desbordes, imágenes rotas y español en pantalla. Con la web servida (python3 -m http.server 8123, desde _build/html):
//     node en/comprobaciones/web.cjs [http://localhost:8123/en] [SALIDA.txt]
// En SALIDA.txt deja todo lo que se lee en los visualizadores, para leerlo entero.
const { chromium } = require('playwright');
const fs = require('fs');
const S = __dirname, BASE = process.argv[2] || 'http://localhost:8123/en', SALIDA = process.argv[3];
const ES = /\b(el|la|los|las|una|unos|que|para|con|por|está|este|esta|más|como|cuando|línea|fila|paso|pasos|vuelta|siguiente|todavía|nuevo|cambia|valor|también|del|se|su|sus|función|programa|página|proyectar)\b/gi;
let mal = 0, dicho = '';
(async () => {
  const b = await chromium.launch();
  for (const ancho of [1280, 390]) {
    const ctx = await b.newContext({ viewport: { width: ancho, height: 900 }, deviceScaleFactor: 1 });
    const p = await ctx.newPage();
    const errores = [];
    p.on('pageerror', e => errores.push('pageerror: ' + e.message.slice(0, 160)));
    p.on('console', m => { if (m.type() === 'error' && !/ERR_(CERT|TUNNEL|CONNECTION|NAME|BLOCKED|FAILED|INVALID)/.test(m.text())) errores.push('console: ' + m.text().slice(0, 160)); });
    p.on('response', r => { if (r.status() >= 400 && r.url().includes('localhost')) errores.push(r.status() + ' ' + r.url()); });
    const paginas = ['', ...fs.readdirSync(S + '/../chapters').filter(f => f.endsWith('.md')).sort().map(f => 'chapters/' + f.replace(/^\d+-|\.md$/g, ''))];
    for (const u of paginas) {
      errores.length = 0;
      const resp = await p.goto(BASE + '/' + u, { waitUntil: 'load' });
      await p.waitForTimeout(1200);
      // los visualizadores están en shadow DOM: Playwright los atraviesa
      const n = await p.locator('.tz-sigue').count();
      let pasos = 0; const textos = new Set(); let falla = resp.status() >= 400 ? ' ' + resp.status() : '';
      for (let i = 0; i < n; i++) {
        const r = await p.locator('.tz-sigue').nth(i).evaluate(async el => {
          const caja = el.closest('.tz'); let k = 0; const t = [];
          const atr = () => [...caja.querySelectorAll('[title],[aria-label],[alt]')].flatMap(x => ['title', 'aria-label', 'alt'].map(a => x.getAttribute(a) || ''));
          const coge = () => t.push(caja.innerText + '\n' + atr().join('\n'));
          coge();
          while (!el.disabled && k < 2100) { el.click(); k++; coge(); }
          return { k, fin: el.disabled, cuenta: caja.querySelector('.tz-cuenta').textContent, t: [...new Set(t.join('\n').split('\n'))],
            ancha: caja.scrollWidth > caja.clientWidth + 1, rotas: [...caja.querySelectorAll('img')].filter(x => x.complete && !x.naturalWidth).length };
        });
        pasos += r.k; r.t.forEach(x => textos.add(x));
        if (ancho === 1280) dicho += `\n════ ${u} · ${i + 1}\n` + r.t.join('\n');
        if (!r.fin) falla += ` visor ${i + 1} no llega al final (${r.cuenta})`;
        if (r.ancha) falla += ` visor ${i + 1} se sale de su caja`;
        if (r.rotas) falla += ` visor ${i + 1} con ${r.rotas} imágenes rotas`;
      }
      const vacios = await p.evaluate(() => { const h = []; const rec = r => r.querySelectorAll('*').forEach(e => { if (e.shadowRoot) { h.push(e.shadowRoot.textContent.trim().length); rec(e.shadowRoot); } }); rec(document); return h.filter(x => x < 40).length; });
      const desborde = await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
      // todo lo que se lee en la página, también dentro de los widgets, y sus etiquetas para lectores de pantalla
      const cuerpo = await p.evaluate(() => { const t = [document.body.innerText, document.title]; const rec = r => r.querySelectorAll('*').forEach(e => {
        for (const a of ['title', 'aria-label', 'alt', 'placeholder']) if (e.getAttribute(a)) t.push(e.getAttribute(a));
        if (e.shadowRoot) { t.push([...e.shadowRoot.children].filter(x => x.tagName !== 'STYLE').map(x => x.innerText || '').join('\n')); rec(e.shadowRoot); } }); rec(document); return t.join('\n'); });
      cuerpo.split('\n').forEach(x => textos.add(x));
      const esp = [...textos].filter(x => (x.match(ES) || []).length >= 2 || x.trim() !== 'Español' && /[¿¡«»ñ]|\bProyectar\b/.test(x)).slice(0, 6);
      if (desborde > 0 || falla || vacios || errores.length || esp.length) mal++;
      console.log(ancho, u || '(portada)', 'visores', n, 'pasos', pasos, desborde > 0 ? 'DESBORDA ' + desborde : '', falla, vacios ? 'vacíos ' + vacios : '', [...new Set(errores)].slice(0, 3).join(' | '), esp.length ? '\n    ES? ' + esp.map(x => x.slice(0, 140)).join('\n    ES? ') : '');
    }
    await ctx.close();
  }
  await b.close();
  if (SALIDA) fs.writeFileSync(SALIDA, dicho);
  console.log(mal, 'páginas con algo que mirar');
  process.exitCode = mal ? 1 : 0;
})();
