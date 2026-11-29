// Cria (ou troca) um código curto de convite do Shikai.
// Uso: node tools/convite.mjs "<link do convite com #convite=...>" [CÓDIGO]
// Sem CÓDIGO, sorteia um no formato SHIKAI-XXXX-XXXX. Grava em convites.json (raiz do site).
// O convite fica cifrado com o próprio código (PBKDF2-SHA256 + AES-GCM), igual ao que o app decifra.
import { webcrypto as crypto } from 'node:crypto';
import fs from 'node:fs';

const [link, wanted] = process.argv.slice(2);
const m = String(link || '').match(/convite=([\w-]+)/);
if (!m) { console.error('Passe o link do convite (com #convite=...).'); process.exit(1); }
const inv = JSON.parse(Buffer.from(m[1].replace(/-/g, '+').replace(/_/g, '/'), 'base64').toString('utf8'));
if (!inv.k || !Array.isArray(inv.l)) { console.error('Convite incompleto.'); process.exit(1); }

const ABC = 'ABCDEFGHJKLMNPQRSTUVWXYZ23456789';
const pick = n => [...crypto.getRandomValues(new Uint8Array(n))].map(x => ABC[x % 32]).join('');
const code = wanted || `SHIKAI-${pick(4)}-${pick(4)}`;
const norm = code.toUpperCase().replace(/[^A-Z0-9]/g, '');
if (norm.length < 4) { console.error('Código curto demais.'); process.exit(1); }

const enc = new TextEncoder(), b64 = u => Buffer.from(u).toString('base64');
const id = Buffer.from(await crypto.subtle.digest('SHA-256', enc.encode('shikai:' + norm))).toString('hex');
const salt = crypto.getRandomValues(new Uint8Array(16)), iv = crypto.getRandomValues(new Uint8Array(12)), i = 250000;
const base = await crypto.subtle.importKey('raw', enc.encode(norm), 'PBKDF2', false, ['deriveKey']);
const key = await crypto.subtle.deriveKey({ name: 'PBKDF2', hash: 'SHA-256', salt, iterations: i }, base, { name: 'AES-GCM', length: 256 }, false, ['encrypt']);
const d = new Uint8Array(await crypto.subtle.encrypt({ name: 'AES-GCM', iv }, key, enc.encode(JSON.stringify({ k: inv.k, l: inv.l }))));

const file = new URL('../convites.json', import.meta.url);
const all = fs.existsSync(file) ? JSON.parse(fs.readFileSync(file, 'utf8')) : { v: 1, c: {} };
all.c[id] = { s: b64(salt), iv: b64(iv), i, d: b64(d) };
fs.writeFileSync(file, JSON.stringify(all, null, 1) + '\n');
console.log(code);
