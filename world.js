/* The private world at /alam-w-elm. Its files live in world.enc, encrypted with a key made from the
   passcode, so neither the repository nor the server's disk holds them in readable form. The first
   correct passcode after a start unlocks them in memory. */
const crypto = require('node:crypto'), zlib = require('node:zlib'), fs = require('node:fs'), path = require('node:path');
const BASE = '/alam-w-elm/', FILE = path.join(__dirname, 'world.enc'), HOURS = 12;
const KDF = { N: 65536, r: 8, p: 1, maxmem: 128 * 1024 * 1024 };
const derive = (pass, salt) => new Promise((ok, no) => crypto.scrypt(String(pass).normalize('NFKC').trim(), salt, 32, KDF, (e, k) => e ? no(e) : ok(k)));
let files = null, line = Promise.resolve(); const open = new Map(), tags = new Map(), zipped = new Map();

async function unlock(pass) {
  const b = fs.readFileSync(FILE), key = await derive(pass, b.subarray(0, 16)), d = crypto.createDecipheriv('aes-256-gcm', key, b.subarray(16, 28));
  d.setAuthTag(b.subarray(28, 44));
  let plain; try { plain = Buffer.concat([d.update(b.subarray(44)), d.final()]); } catch { return false; }
  if (!files) files = new Map(Object.entries(JSON.parse(zlib.gunzipSync(plain))).map(([n, v]) => [n, Buffer.from(v, 'base64')]));
  return true;
}
// one at a time: each check needs 64 MB
let waiting = 0;
const check = async pass => { if (waiting > 40) throw new Error('busy'); waiting++; const r = line.then(() => unlock(pass)); line = r.catch(() => {}); try { return await r; } finally { waiting--; } };
function grant(cookie) {
  const t = Date.now(); for (const [k, v] of open) if (v < t) open.delete(k);
  const id = crypto.randomBytes(32).toString('hex'); open.set(id, t + HOURS * 36e5); return cookie(id, HOURS * 3600);
}
const allowed = req => { const id = (/(?:^|;\s*)wid=([a-f0-9]{64})/.exec(req.headers.cookie || '') || [])[1]; return !!files && !!id && open.get(id) > Date.now(); };

const GATE = `<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><title>عالم وعلم</title><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@400;600;700&display=swap"><style>
*{box-sizing:border-box}body{margin:0;min-height:100vh;display:grid;place-items:center;padding:16px;color:#f3f1fb;font:17px/1.6 "IBM Plex Sans Arabic",system-ui,sans-serif;background:radial-gradient(90% 70% at 50% 110%,#7a3f5c 0,#2b2f6e 45%,#0f1334 100%)}
form{width:min(100%,400px);text-align:center}svg{width:92px}h1{font-size:28px;line-height:1.3;margin:10px 0 4px}p{margin:0 0 16px;color:#d5d2f0}label{display:block;text-align:start;font-weight:600;margin-bottom:6px}
.f{display:flex;gap:8px}input{flex:1;min-width:0;min-height:52px;border-radius:16px;border:2px solid #5a66b8;background:#171b40;color:#fff;font:600 19px inherit;font-size:19px;padding:6px 16px;direction:ltr;text-align:center}button{min-height:52px;border-radius:16px;border:0;padding:6px 18px;font:700 17px "IBM Plex Sans Arabic",system-ui,sans-serif;cursor:pointer}
#s{background:#2a2f6c;color:#fff}#g{width:100%;margin-top:12px;background:#e8764f;color:#1b1f42;font-size:20px}#g:disabled{opacity:.6}#m{min-height:28px;margin:12px 0 0;color:#ffc9b3;font-weight:600}:focus-visible{outline:3px solid #8fd8f5;outline-offset:3px}</style></head><body>
<form id="f"><svg viewBox="0 0 100 100" aria-hidden="true"><path d="M50 6 88 28v44L50 94 12 72V28Z" fill="#232860" stroke="#8fd8f5" stroke-width="4"/><rect x="33" y="46" width="34" height="26" rx="5" fill="#e8764f"/><path d="M40 46v-8a10 10 0 0 1 20 0v8" fill="none" stroke="#fff" stroke-width="5"/></svg>
<h1>الدخول بكلمة مرور</h1><p dir="auto">Enter the password to open the world</p><label for="p">كلمة المرور · Password</label><div class="f"><input id="p" type="password" autocomplete="current-password" autocapitalize="off" autocorrect="off" spellcheck="false" required maxlength="64"><button id="s" type="button">إظهار</button></div><button id="g">ادخل · Enter</button><p id="m" role="alert"></p></form>
<script>const $=i=>document.getElementById(i);$('p').focus();$('s').onclick=()=>{const h=$('p').type=='password';$('p').type=h?'text':'password';$('s').textContent=h?'إخفاء':'إظهار'};
$('f').onsubmit=async e=>{e.preventDefault();$('g').disabled=true;$('m').textContent='';try{const r=await fetch('/api/world',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify({password:$('p').value})});if(r.ok)return location.reload();$('m').textContent=(await r.json()).error||'صار خطأ. جرب مرة ثانية'}catch{$('m').textContent='ما قدرنا نوصل للسيرفر. تأكد من الإنترنت'}$('g').disabled=false;$('p').select()}</script></body></html>`;

function serve(req, res, pathname, types) {
  res.setHeader('Cache-Control', 'private, no-store'); res.setHeader('X-Robots-Tag', 'noindex');
  if (pathname === BASE.slice(0, -1)) { res.writeHead(302, { location: BASE }); return res.end(); }
  const name = pathname.slice(BASE.length) || 'index.html', ok = allowed(req);
  if (!ok && name === 'index.html') { res.writeHead(200, { 'content-type': types['.html'] }); return res.end(req.method === 'HEAD' ? '' : GATE); }
  const body = ok && files.get(name);
  if (!body) { res.writeHead(ok ? 404 : 401, { 'content-type': types['.txt'] }); return res.end(ok ? 'غير موجود' : 'أدخل كلمة المرور أول'); }
  // unchanged files are not sent twice, and text is compressed: both make the world open faster
  const tag = tags.get(name) || tags.set(name, '"' + crypto.createHash('sha256').update(body).digest('hex').slice(0, 24) + '"').get(name);
  res.setHeader('ETag', tag); res.setHeader('Cache-Control', name.endsWith('.mp3') ? 'private, max-age=86400' : 'private, no-cache');
  if (req.headers['if-none-match'] === tag) { res.writeHead(304); return res.end(); }
  let out = body; if (/\.(js|html|css|json)$/.test(name)) { res.setHeader('Vary', 'Accept-Encoding'); if (/\bgzip\b/.test(req.headers['accept-encoding'] || '')) { out = zipped.get(name) || zipped.set(name, zlib.gzipSync(body, { level: 9 })).get(name); res.setHeader('Content-Encoding', 'gzip'); } }
  res.writeHead(200, { 'content-type': types[path.extname(name)] || 'application/octet-stream', 'content-length': out.length }); res.end(req.method === 'HEAD' ? '' : out);
}
module.exports = { check, grant, serve, derive, owns: p => p === BASE.slice(0, -1) || p.startsWith(BASE) };
