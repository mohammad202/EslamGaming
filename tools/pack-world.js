// WORLD_PASSWORD=... node tools/pack-world.js <folder>   encrypts the world's files into world.enc
const fs = require('node:fs'), path = require('node:path'), zlib = require('node:zlib'), crypto = require('node:crypto'), { derive } = require('../world');
(async () => {
  const dir = process.argv[2], pass = process.env.WORLD_PASSWORD; if (!dir || !pass) { console.error('usage: WORLD_PASSWORD=... node tools/pack-world.js <folder>'); process.exit(1); }
  const o = {}; (function walk(d) { for (const f of fs.readdirSync(d, { withFileTypes: true })) { const p = path.join(d, f.name); if (f.isDirectory()) walk(p); else o[path.relative(dir, p).split(path.sep).join('/')] = fs.readFileSync(p).toString('base64'); } })(dir);
  const salt = crypto.randomBytes(16), iv = crypto.randomBytes(12), c = crypto.createCipheriv('aes-256-gcm', await derive(pass, salt), iv), body = Buffer.concat([c.update(zlib.gzipSync(JSON.stringify(o))), c.final()]);
  fs.writeFileSync(path.join(__dirname, '..', 'world.enc'), Buffer.concat([salt, iv, c.getAuthTag(), body])); console.log('packed', Object.keys(o).join(', '));
})();
