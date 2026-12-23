/* Game server: serves ./public and a small JSON API for accounts, saves and the leaderboard. */
const http = require('node:http'), fs = require('node:fs'), path = require('node:path'), crypto = require('node:crypto');
const { promisify } = require('node:util');
const scrypt = promisify(crypto.scrypt), openDb = require('./db'), world = require('./world');

const PORT = process.env.PORT || 3000, ADMIN_KEY = process.env.ADMIN_KEY || '', PUBLIC = path.join(__dirname, 'public');
const SESSION_DAYS = 30, MAX_BODY = 64 * 1024, TRUST_PROXY = process.env.TRUST_PROXY === 'true';
let q;

class HttpError extends Error { constructor(status, message) { super(message); this.status = status; } }
const sha = s => crypto.createHash('sha256').update(s).digest('hex');
const now = () => new Date().toISOString();
const same = (a, b) => crypto.timingSafeEqual(Buffer.from(sha(a)), Buffer.from(sha(b)));
const hashPassword = async (password, salt) => (await scrypt(password, salt, 64)).toString('hex');

/* ---------- limits per address, in memory ---------- */
const hits = new Map();
setInterval(() => { const t = Date.now(); for (const [k, v] of hits) if (v.until < t) hits.delete(k); }, 60000).unref();
function limit(key, max, seconds) {
  const t = Date.now(); let h = hits.get(key);
  if (!h || h.until < t) hits.set(key, h = { n: 0, until: t + seconds * 1000 });
  if (++h.n > max) throw new HttpError(429, 'محاولات كثيرة. انتظر شوي وجرب');
}
// Behind Render or nginx the last X-Forwarded-For entry is the one the proxy itself added
const address = req => (TRUST_PROXY && String(req.headers['x-forwarded-for'] || '').split(',').pop().trim()) || req.socket.remoteAddress;

/* ---------- input checks ---------- */
function cleanName(v) {
  const name = String(v || '').normalize('NFKC').trim().replace(/\s+/g, ' ');
  if (name.length < 2 || name.length > 24 || !/^[\p{L}\p{M}\p{N} ._-]+$/u.test(name)) throw new HttpError(400, 'الاسم من حرفين إلى 24 حرف، حروف وأرقام فقط');
  return name;
}
const cleanInt = (v, max) => { if (!Number.isInteger(v) || v < 0 || v > max) throw new HttpError(400, 'نتيجة غير صالحة'); return v; };
const publicPlayer = p => p && { id: p.id, name: p.name, score: p.score, stages: p.stages, right: p.correct, asked: p.answered, won: !!p.won };

/* ---------- sessions: a random token in an HttpOnly cookie; only its hash is stored ---------- */
const cookie = (req, value, age) => `sid=${value}; Path=/; HttpOnly; SameSite=Lax; Max-Age=${age}` + (req.socket.encrypted || (TRUST_PROXY && req.headers['x-forwarded-proto'] === 'https') ? '; Secure' : '');
const tokenOf = req => (/(?:^|;\s*)sid=([a-f0-9]{64})/.exec(req.headers.cookie || '') || [])[1];
async function startSession(req, res, id) {
  const token = crypto.randomBytes(32).toString('hex');
  await q('DELETE FROM sessions WHERE expires_at < $1', [now()]);
  await q('INSERT INTO sessions (token, player_id, expires_at) VALUES ($1, $2, $3)', [sha(token), id, new Date(Date.now() + SESSION_DAYS * 864e5).toISOString()]);
  res.setHeader('Set-Cookie', cookie(req, token, SESSION_DAYS * 86400));
}
async function currentPlayer(req) {
  const token = tokenOf(req); if (!token) return null;
  return (await q('SELECT p.* FROM sessions s JOIN players p ON p.id = s.player_id WHERE s.token = $1 AND s.expires_at > $2', [sha(token), now()]))[0] || null;
}
async function requirePlayer(req) { const p = await currentPlayer(req); if (!p) throw new HttpError(401, 'سجّل دخولك أول'); return p; }
function requireAdmin(req) {
  limit('admin:' + address(req), 60, 300);
  const key = (req.headers.authorization || '').replace(/^Bearer /, '');
  if (!ADMIN_KEY || !key || !same(key, ADMIN_KEY)) throw new HttpError(403, 'مفتاح الإدارة غير صحيح');
}

/* ---------- API ---------- */
const DUMMY_SALT = crypto.randomBytes(16).toString('hex');
const routes = {
  'GET /api/me': async req => ({ game: 'elm', me: publicPlayer(await currentPlayer(req)) }),

  'POST /api/register': async (req, res, b) => {
    limit('reg:' + address(req), 60, 3600);              // generous: an office often shares one address
    const name = cleanName(b.name), password = String(b.password || '');
    if (password.length < 8 || password.length > 100) throw new HttpError(400, 'كلمة المرور 8 أحرف على الأقل');
    const salt = crypto.randomBytes(16).toString('hex'), id = crypto.randomUUID(), t = now();
    const rows = await q('INSERT INTO players (id, name, name_key, salt, hash, created_at, seen_at) VALUES ($1, $2, $3, $4, $5, $6, $7) ON CONFLICT (name_key) DO NOTHING RETURNING *',
      [id, name, name.toLowerCase(), salt, await hashPassword(password, salt), t, t]);
    if (!rows.length) throw new HttpError(409, 'الاسم مستخدم. اختر اسم ثاني أو ادخل لحسابك');
    await startSession(req, res, id); return { me: publicPlayer(rows[0]) };
  },
  'POST /api/login': async (req, res, b) => {
    const key = cleanName(b.name).toLowerCase(); limit('login:' + address(req), 100, 600); limit('name:' + key, 10, 600);
    const p = (await q('SELECT * FROM players WHERE name_key = $1', [key]))[0];
    const hash = await hashPassword(String(b.password || '').slice(0, 100), p ? p.salt : DUMMY_SALT);   // same work either way
    if (!p || !same(hash, p.hash)) throw new HttpError(401, 'الاسم أو كلمة المرور غير صحيحة');
    await q('UPDATE players SET seen_at = $1 WHERE id = $2', [now(), p.id]);
    await startSession(req, res, p.id); return { me: publicPlayer(p) };
  },
  'POST /api/logout': async (req, res) => { const t = tokenOf(req); if (t) await q('DELETE FROM sessions WHERE token = $1', [sha(t)]); res.setHeader('Set-Cookie', cookie(req, '', 0)); return { ok: true }; },

  'GET /api/save': async req => { const p = await requirePlayer(req); return { save: p.save ? JSON.parse(p.save) : null }; },
  'POST /api/save': async (req, res, b) => {
    const p = await requirePlayer(req); limit('save:' + p.id, 240, 600);
    if (b.save !== null && (typeof b.save !== 'object' || Array.isArray(b.save))) throw new HttpError(400, 'حفظ غير صالح');
    const text = b.save && JSON.stringify(b.save); if (text && text.length > 20000) throw new HttpError(413, 'الحفظ كبير');
    await q('UPDATE players SET save = $1, seen_at = $2 WHERE id = $3', [text, now(), p.id]); return { ok: true };
  },
  /* Scores come from the browser, so they can never be fully trusted. These checks stop the obvious fakes. */
  'POST /api/score': async (req, res, b) => {
    const p = await requirePlayer(req); limit('score:' + p.id, 60, 600);
    const stages = cleanInt(b.stages, 20), asked = cleanInt(b.asked, 5000), right = cleanInt(b.right, asked), score = cleanInt(b.score, 20000 + 12000 * stages);
    const won = b.won === true && stages === 20 ? 1 : 0;
    const rows = await q(`UPDATE players SET plays = plays + 1, won = CASE WHEN $1 > won THEN $1 ELSE won END, seen_at = $2,
        stages = CASE WHEN $3 > score THEN $4 ELSE stages END, correct = CASE WHEN $3 > score THEN $5 ELSE correct END,
        answered = CASE WHEN $3 > score THEN $6 ELSE answered END, score = CASE WHEN $3 > score THEN $3 ELSE score END WHERE id = $7 RETURNING *`, [won, now(), score, stages, right, asked, p.id]);
    return { me: publicPlayer(rows[0]) };
  },
  'POST /api/world': async (req, res, b) => {
    // only wrong passwords count, so a whole office behind one address can still come in
    const key = 'world:' + address(req), h = hits.get(key); if (h && h.until > Date.now() && h.n >= 12) throw new HttpError(429, 'محاولات كثيرة. جرب بعد 10 دقائق · Too many tries');
    if (typeof b.password !== 'string' || b.password.length > 64 || !(await world.check(b.password))) { limit(key, 1e9, 600); throw new HttpError(403, 'كلمة المرور غير صحيحة · Wrong password'); }
    res.setHeader('Set-Cookie', world.grant((id, age) => cookie(req, id, age).replace('sid=', 'wid='))); return { ok: true };
  },
  'GET /api/leaderboard': async () => ({ players: (await q('SELECT * FROM players WHERE score > 0 ORDER BY score DESC, seen_at ASC LIMIT 100')).map(publicPlayer) }),

  /* ---- admin: send the key as "Authorization: Bearer ..." ---- */
  'GET /api/admin/players': async req => { requireAdmin(req); return { players: (await q('SELECT * FROM players ORDER BY score DESC')).map(p => ({ ...publicPlayer(p), plays: p.plays, created: p.created_at, seen: p.seen_at })) }; },
  'POST /api/admin/password': async (req, res, b) => {
    requireAdmin(req); const password = String(b.password || ''); if (password.length < 8 || password.length > 100) throw new HttpError(400, 'كلمة المرور 8 أحرف على الأقل');
    const salt = crypto.randomBytes(16).toString('hex'), rows = await q('UPDATE players SET salt = $1, hash = $2 WHERE id = $3 RETURNING id', [salt, await hashPassword(password, salt), String(b.id)]);
    if (!rows.length) throw new HttpError(404, 'اللاعب غير موجود'); await q('DELETE FROM sessions WHERE player_id = $1', [String(b.id)]); return { ok: true };
  },
  'POST /api/admin/delete': async (req, res, b) => { requireAdmin(req); await q('DELETE FROM sessions WHERE player_id = $1', [String(b.id)]); await q('DELETE FROM players WHERE id = $1', [String(b.id)]); return { ok: true }; }
};

function readBody(req) {
  return new Promise((resolve, reject) => {
    // JSON only: a plain form on another site cannot send this type
    if (!/^application\/json/.test(req.headers['content-type'] || '')) return reject(new HttpError(415, 'JSON فقط'));
    let size = 0; const parts = [];
    req.on('data', c => { if ((size += c.length) > MAX_BODY) { reject(new HttpError(413, 'الطلب كبير')); req.destroy(); } else parts.push(c); });
    req.on('end', () => { try { const b = JSON.parse(Buffer.concat(parts).toString() || '{}'); if (!b || typeof b !== 'object') throw 0; resolve(b); } catch { reject(new HttpError(400, 'طلب غير مفهوم')); } });
    req.on('error', reject);
  });
}

/* ---------- static files ---------- */
const TYPES = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css', '.webp': 'image/webp', '.png': 'image/png', '.txt': 'text/plain; charset=utf-8', '.mp3': 'audio/mpeg' };
const zlib = require('node:zlib'), zipped = new Map();
function serveFile(req, res, pathname) {
  let rel; try { rel = decodeURIComponent(pathname); } catch { rel = '/'; }
  if (rel === '/') rel = '/index.html'; if (rel === '/admin') rel = '/admin.html';
  const file = path.normalize(path.join(PUBLIC, rel));
  if (!file.startsWith(PUBLIC + path.sep) || !fs.existsSync(file) || !fs.statSync(file).isFile()) { res.writeHead(404, { 'content-type': 'text/plain; charset=utf-8' }); return res.end('غير موجود'); }
  const h = { 'content-type': TYPES[path.extname(file)] || 'application/octet-stream', 'cache-control': /vendor/.test(rel) ? 'public, max-age=604800' : 'no-cache' }, text = /\.(js|html|css)$/.test(file);
  if (text) h.vary = 'Accept-Encoding'; const small = text && /\bgzip\b/.test(req.headers['accept-encoding'] || ''); if (small) h['content-encoding'] = 'gzip';
  res.writeHead(200, h); if (req.method === 'HEAD') return res.end();
  if (small) { let z = zipped.get(file); if (!z) zipped.set(file, z = zlib.gzipSync(fs.readFileSync(file), { level: 9 })); return res.end(z); }
  fs.createReadStream(file).pipe(res);
}

async function handle(req, res) {
  const { pathname } = new URL(req.url, 'http://x');
  res.setHeader('X-Content-Type-Options', 'nosniff'); res.setHeader('Referrer-Policy', 'same-origin'); res.setHeader('X-Frame-Options', 'SAMEORIGIN');
  if (pathname === '/healthz') return res.end('ok');
  if (!pathname.startsWith('/api/')) { if (req.method !== 'GET' && req.method !== 'HEAD') { res.writeHead(405); return res.end(); } return world.owns(pathname) ? world.serve(req, res, pathname, TYPES) : serveFile(req, res, pathname); }
  const send = (status, body) => { res.writeHead(status, { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' }); res.end(JSON.stringify(body)); };
  try {
    const route = routes[`${req.method} ${pathname}`]; if (!route) throw new HttpError(404, 'غير موجود');
    send(200, await route(req, res, req.method === 'POST' ? await readBody(req) : null));
  } catch (e) { if (!e.status) console.error(e); if (!res.headersSent) send(e.status || 500, { error: e.status ? e.message : 'صار خطأ في السيرفر' }); }
}

openDb().then(run => { q = run; http.createServer(handle).listen(PORT, () => console.log('ready on port ' + PORT + (ADMIN_KEY ? '' : ' (admin page off: set ADMIN_KEY)'))); })
  .catch(e => { console.error('database could not be opened:', e.message); process.exit(1); });
