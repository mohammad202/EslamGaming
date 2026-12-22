// assembles src/ into public/ (needs Python 3)
import { spawnSync } from 'node:child_process';
import { readFileSync, writeFileSync, copyFileSync, rmSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
const src = fileURLToPath(new URL('.', import.meta.url)), pub = fileURLToPath(new URL('../public/', import.meta.url));
const ok = ['python3', 'python', 'py'].some(c => spawnSync(c, ['-X', 'utf8', 'build.py'], { cwd: src, stdio: 'inherit' }).status === 0);
if (!ok) { console.error('Python 3 is needed to build'); process.exit(1); }
copyFileSync(src + 'game.js', pub + 'game.js');
writeFileSync(pub + 'index.html', readFileSync(src + 'index.html', 'utf8').replace(/https:\/\/cdnjs\.cloudflare\.com\/ajax\/libs\/three\.js\/r128\/three\.min\.js/, 'vendor/three.min.js'));
for (const f of ['game.js', 'index.html']) rmSync(src + f);
console.log('public/ updated');
