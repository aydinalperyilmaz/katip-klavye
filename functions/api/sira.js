// Haftalık sıralama. KV bağlaması: SIRA
// GET  /api/sira            -> { hafta, liste:[{ad,k,y}], toplam }
// POST /api/sira {ad,k,y}   -> { tamam, sira, liste, hafta }
const YASAK_KELIME = ['amk', 'aq', 'sik', 'piç', 'pic', 'göt', 'got', 'amına', 'amina', 'ibne', 'kahpe', 'mal', 'salak', 'gerizekalı', 'fuck', 'porn'];
const YASAK_PARCA = ['orospu', 'yarrak', 'siktir', 'pezevenk', 'http', 'www', '.com', '.net'];
function hafta() {
  const d = new Date(Date.now() + 3 * 3600 * 1000); // Türkiye saati
  const t = new Date(Date.UTC(d.getUTCFullYear(), d.getUTCMonth(), d.getUTCDate()));
  const g = t.getUTCDay() || 7; t.setUTCDate(t.getUTCDate() + 4 - g);
  const y0 = new Date(Date.UTC(t.getUTCFullYear(), 0, 1));
  const w = Math.ceil(((t - y0) / 86400000 + 1) / 7);
  return t.getUTCFullYear() + '-H' + String(w).padStart(2, '0');
}
function yanit(o, kod) {
  return new Response(JSON.stringify(o), { status: kod || 200, headers: { 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store' } });
}
async function oku(env, h) {
  try { return JSON.parse((await env.SIRA.get('h:' + h)) || '[]'); } catch (e) { return []; }
}
export async function onRequestGet({ env }) {
  if (!env.SIRA) return yanit({ hata: 'kapali' }, 503);
  const h = hafta(), l = await oku(env, h);
  return yanit({ hafta: h, liste: l.slice(0, 50).map(x => ({ ad: x.ad, k: x.k, y: x.y })), toplam: l.length });
}
export async function onRequestPost({ request, env }) {
  if (!env.SIRA) return yanit({ hata: 'kapali' }, 503);
  let b; try { b = await request.json(); } catch (e) { return yanit({ hata: 'bicim' }, 400); }
  let ad = String(b.ad || '').normalize('NFC').replace(/\s+/g, ' ').trim();
  const k = Math.floor(Number(b.k)), y = Math.floor(Number(b.y));
  if (ad.length < 2 || ad.length > 16 || !/^[\p{L}\p{N} ._-]+$/u.test(ad)) return yanit({ hata: 'ad', mesaj: 'Rumuz 2-16 karakter olmalı; yalnızca harf, rakam, boşluk, nokta, tire.' }, 400);
  const kucuk = ad.toLocaleLowerCase('tr'), parca = kucuk.split(/[^\p{L}\p{N}]+/u);
  if (YASAK_PARCA.some(w => kucuk.includes(w)) || parca.some(w => YASAK_KELIME.includes(w))) return yanit({ hata: 'ad', mesaj: 'Bu rumuz kullanılamıyor.' }, 400);
  if (!(k >= 1 && k <= 300) || !(y >= 0 && y <= 300) || y * 100 > 25 * (k + y)) return yanit({ hata: 'sonuc', mesaj: 'Bu sonuç sıralamaya alınamıyor.' }, 400);
  // aynı bağlantıdan dakikada bir gönderim
  const ip = request.headers.get('cf-connecting-ip') || '';
  const oz = Array.from(new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(ip + '|' + hafta())))).slice(0, 12).map(x => x.toString(16).padStart(2, '0')).join('');
  if (await env.SIRA.get('rl:' + oz)) return yanit({ hata: 'hiz', mesaj: 'Bir dakika sonra tekrar deneyin.' }, 429);
  await env.SIRA.put('rl:' + oz, '1', { expirationTtl: 60 });
  const h = hafta(); let l = await oku(env, h);
  const anahtar = ad.toLocaleLowerCase('tr');
  const i = l.findIndex(x => x.ad.toLocaleLowerCase('tr') === anahtar);
  if (i >= 0) { if (k > l[i].k) l[i] = { ad, k, y, t: Date.now() }; }
  else l.push({ ad, k, y, t: Date.now() });
  l.sort((a, c) => c.k - a.k || a.y - c.y || a.t - c.t); l = l.slice(0, 200);
  await env.SIRA.put('h:' + h, JSON.stringify(l), { expirationTtl: 60 * 86400 });
  const sira = l.findIndex(x => x.ad.toLocaleLowerCase('tr') === anahtar) + 1;
  return yanit({ tamam: true, sira, hafta: h, toplam: l.length, liste: l.slice(0, 50).map(x => ({ ad: x.ad, k: x.k, y: x.y })) });
}
