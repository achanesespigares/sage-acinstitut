// laboratorio.cjs · ejecuta en Chromium los ejemplos del laboratorio, con el mini-Sage en Pyodide, y una colección de programas que
// no salen bien: errores, cosas que el laboratorio no sabe hacer, un bucle y una recursión sin fin, input(). Con la web servida y
// Pyodide copiado en _build/html/en/pyodide:
//     node en/comprobaciones/laboratorio.cjs [http://localhost:8123/en]
const { chromium } = require('playwright');
const BASE = process.argv[2] || 'http://localhost:8123/en';
const ES = /[¿¡«»ñáéíóú]|\b(el|la|los|las|una|que|para|con|por|está|línea|paso|pasos|función|programa)\b/;
const MALOS = [
  ['falta un paréntesis', 'x = (3 + 4\ny = 2'], ['sangría', 'for k in [1..3]:\nprint(k)'], ['dos puntos', 'for k in [1..3]\n    print(k)'],
  ['nombre', 'a = 2\nb = A + 1'], ['división entre 0', 'a = 1/0'], ['índice', 'L = [1..3]\nL[5]'], ['conversión', 'ZZ(1/2)'],
  ['no está en el lab', 'factor(x^2 - 1)'], ['matriz', 'A = matrix(QQ, [[1, 2], [3, 4]])'], ['módulo', 'import numpy'],
  ['bucle sin fin', 'i = 0\nwhile True:\n    i += 1'], ['recursión sin fin', 'def f(n):\n    return f(n + 1)\nf(1)'],
  ['semilla sin r', 'import random\nrandom.seed(2026)'], ['raise y try', 'try:\n    1/0\nexcept ZeroDivisionError as e:\n    print("caught", e)\nraise ValueError("mine")'],
  ['clase', 'class Point:\n    def __init__(self, a):\n        self.a = a\np = Point(1/2)\np.a'], ['números', 'n = int(7)\nn/2\n7.0//2\n(-7) % 3\nfloat(1/3)\nround(2.5)\n2^-1'],
  ['vacío', ''], ['input sin respuesta', 'n = int(input("n? "))\nn^2']];
(async () => {
  const b = await chromium.launch(); let mal = 0;
  for (const w of [1280, 390]) {
    const p = await (await b.newContext({ viewport: { width: w, height: 1000 } })).newPage();
    p.on('console', m => { if (m.type() === 'error' && !/ERR_|sagecell/.test(m.text())) console.log('  consola:', m.text().slice(0, 200)); });
    p.on('pageerror', e => { mal++; console.log('  error:', e.message.slice(0, 200)); });
    await p.goto(BASE + '/chapters/lab'); await p.locator('.lab-ej').waitFor();
    const ejecuta = async nombre => {
      await p.locator('.lab-run').click();
      await p.waitForTimeout(150);
      await p.locator('.lab-run:not([disabled])').waitFor({ timeout: 120000 });
      const r = await p.locator('.lab').evaluate(lab => {
        const estado = lab.querySelector('.lab-estado').textContent, error = lab.querySelector('.lab-res .lab-error'), c = lab.querySelector('.lab-res .tz');
        if (!c) return { estado, dice: error ? error.textContent : '', todo: '' };
        const s = c.querySelector('.tz-sigue'); let k = 0; const t = new Set(); const coge = () => c.querySelector('.tz-narr').textContent.split('\n').forEach(x => t.add(x));
        coge(); while (!s.disabled && k++ < 3000) { s.click(); coge(); }
        const pista = lab.querySelector('.lab-pista');
        return { estado, dice: c.querySelector('.tz-cuenta').textContent + ' | ' + c.querySelector('.tz-consola').textContent.trim().split('\n').slice(-3).join(' ⏎ ') + ' | ' + c.querySelector('.tz-narr').textContent.slice(0, 330) + (pista ? ' | PISTA ' + pista.innerText.replace(/\n+/g, ' ') : ''),
          todo: [...t].join('\n') + c.innerText, sale: c.scrollWidth > c.clientWidth + 1, fin: s.disabled };
      });
      const es = ES.test(r.estado + r.dice + r.todo), falla = es || r.sale || r.fin === false;
      if (falla) mal++;
      if (w === 1280 || falla) console.log((falla ? '✗ ' : '· ') + w, nombre, '→', r.estado, '|', r.dice, es ? 'ESPAÑOL: ' + (r.estado + r.dice + r.todo).match(ES)[0] : '', r.sale ? 'SE SALE' : '');
    };
    const n = await p.locator('.lab-ej option').count();
    for (let i = 0; i < n - 1; i++) {
      const nombre = await p.locator('.lab-ej option').nth(i + 1).textContent();
      await p.locator('.lab-ej').selectOption(String(i)); await ejecuta(nombre);
    }
    for (const [nombre, cod] of MALOS) { await p.locator('.lab-cod').fill(cod); await ejecuta(nombre); }
    await p.locator('.lab-in').fill('12'); await ejecuta('input con respuesta');
    console.log(w, 'desborde', await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth));
  }
  await b.close(); console.log(mal, 'fallos'); process.exitCode = mal ? 1 : 0;
})();
