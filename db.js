/* Storage. PostgreSQL when DATABASE_URL is set (production); otherwise a local SQLite file.
   Queries are written once with $1 placeholders and work on both. */
const SCHEMA = [
  `CREATE TABLE IF NOT EXISTS players (
     id TEXT PRIMARY KEY, name TEXT NOT NULL, name_key TEXT NOT NULL UNIQUE,
     salt TEXT NOT NULL, hash TEXT NOT NULL, save TEXT,
     score INTEGER NOT NULL DEFAULT 0, stages INTEGER NOT NULL DEFAULT 0,
     answered INTEGER NOT NULL DEFAULT 0, correct INTEGER NOT NULL DEFAULT 0,
     won INTEGER NOT NULL DEFAULT 0, plays INTEGER NOT NULL DEFAULT 0,
     created_at TEXT NOT NULL, seen_at TEXT NOT NULL)`,
  `CREATE INDEX IF NOT EXISTS players_score ON players (score DESC)`,
  `CREATE TABLE IF NOT EXISTS sessions (
     token TEXT PRIMARY KEY, player_id TEXT NOT NULL REFERENCES players(id) ON DELETE CASCADE, expires_at TEXT NOT NULL)`
];

module.exports = async function open() {
  let run;
  if (process.env.DATABASE_URL) {
    const { Pool } = require('pg');
    const pool = new Pool({ connectionString: process.env.DATABASE_URL, ssl: process.env.PGSSL === 'true' ? { rejectUnauthorized: true } : undefined });
    // own schema, so the game can share one database with another app without touching its tables
    pool.on('connect', c => c.query('SET search_path TO elm_game').catch(e => console.error(e.message)));
    pool.on('error', e => console.error('database connection lost:', e.message));
    run = async (sql, params = []) => (await pool.query(sql, params)).rows;
    await run('CREATE SCHEMA IF NOT EXISTS elm_game');
  } else {
    const { DatabaseSync } = require('node:sqlite');
    const file = process.env.DB_FILE || require('node:path').join(__dirname, 'data.sqlite');
    const db = new DatabaseSync(file);
    db.exec('PRAGMA foreign_keys = ON; PRAGMA journal_mode = WAL');
    run = async (sql, params = []) => db.prepare(sql.replace(/\$(\d+)/g, '?$1')).all(...params);
    console.log('using local file', file);
    if (process.env.RENDER) console.warn('WARNING: DATABASE_URL is not set. Accounts and scores are lost on every restart.');
  }
  for (const s of SCHEMA) await run(s);
  return run;
};
