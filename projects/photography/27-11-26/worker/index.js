// Sends the bare domain to www, handles blog comments, then hands everything to the static site.
const FROM = { email: 'comments@hadiphotographylondon.com', name: 'Hadi Photography website' };
const clip = (v, n) => String(v || '').replace(/\r/g, '').trim().slice(0, n);

// Spam is dropped without an email. A real visitor types into the form, which sets "ck" to the time they started;
// scripts that post the form directly never run it. Real comments here do not carry links or pharmacy words.
const SPAM_WORDS = /\b(viagra|cialis|valtrex|valacyclovir|pills?|pharmacy|casino|porn|xxx|crypto|bitcoin|forex|loan|payday|seo services?|backlinks?|escort|cbd|replica|weight loss)\b/i;
function spam(f, text, name, site) {
  const ck = /^h([0-9a-z]{6,12})$/.exec(clip(f.get('ck'), 20));
  if (!ck) return 'no-js';
  const age = Date.now() - parseInt(ck[1], 36);
  if (age < 3000 || age > 2 * 864e5) return 'timing';
  const all = text + ' ' + name;
  if (/https?:\/\/|www\.|<a\s|\[url|\.(shop|xyz|top|ru|cn|click|online|site)\b/i.test(all)) return 'link';
  if (SPAM_WORDS.test(all) || SPAM_WORDS.test(site)) return 'words';
  if (/[Ѐ-ӿ一-鿿]/.test(all)) return 'script';
  return '';
}

async function comment(req, env) {
  const back = (path, state) => Response.redirect(new URL(path + '?comment=' + state + '#respond', req.url).toString(), 303);
  let f; try { f = await req.formData(); } catch (e) { return new Response('Bad request', { status: 400 }); }
  const page = clip(f.get('page'), 300);
  const path = /^\/blog\/[\w\-\/]*$/.test(page) ? page : '/blog/';
  if (clip(f.get('website_url'), 50)) return back(path, 'sent');            // honeypot: bots fill every field
  const text = clip(f.get('comment'), 5000), name = clip(f.get('author'), 120), email = clip(f.get('email'), 200);
  if (!text || !name || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return back(path, 'missing');
  const why = spam(f, text, name, clip(f.get('url'), 200));
  if (why) { console.log('comment dropped:', why, name); return back(path, 'sent'); }   // silent: bots see success
  if (!env.EMAIL || !env.COMMENT_TO) return back(path, 'error');
  const title = clip(f.get('title'), 200) || path, site = clip(f.get('url'), 200);
  try {
    await env.EMAIL.send({
      from: FROM, to: env.COMMENT_TO, replyTo: { email, name },
      subject: 'New blog comment: ' + title,
      text: 'New comment on "' + title + '"\nhttps://www.hadiphotographylondon.com' + path + '\n\n' +
            'From: ' + name + ' <' + email + '>' + (site ? '\nWebsite: ' + site : '') + '\n\n' + text + '\n\n(Reply to this email to answer ' + name + ' directly.)',
    });
  } catch (e) { console.log('comment send failed', e.code, e.message); return back(path, 'error'); }
  return back(path, 'sent');
}

// Old WordPress addresses: posts lived at /slug/ as well as /blog/slug/, and every rule in _redirects
// has to work with the trailing slash WordPress always used. One hop, permanent where the rule is.
async function oldAddress(u, env) {
  const p = u.pathname, slug = p.replace(/^\/+|\/+$/g, '');
  if (slug && !slug.includes('/') && !slug.includes('.')) {
    const t = new URL('/blog/' + slug + '/', u.origin);
    if ((await env.ASSETS.fetch(new Request(t))).status === 200) return Response.redirect(t.toString(), 301);
  }
  if (p.length > 1 && p.endsWith('/')) {
    const t = new URL(p.replace(/\/+$/, '') + u.search, u.origin);
    const r = await env.ASSETS.fetch(new Request(t, { redirect: 'manual' }));
    const loc = r.headers.get('location');
    if (r.status >= 301 && r.status <= 308 && loc) return Response.redirect(new URL(loc, u.origin).toString(), r.status);
  }
  return null;
}

export default {
  async fetch(req, env) {
    const u = new URL(req.url);
    if (u.hostname === 'hadiphotographylondon.com') {
      u.hostname = 'www.hadiphotographylondon.com'; u.protocol = 'https:';
      return Response.redirect(u.toString(), 301);
    }
    if (u.protocol === 'http:') { u.protocol = 'https:'; return Response.redirect(u.toString(), 301); }
    if (u.pathname === '/api/comment') return req.method === 'POST' ? comment(req, env) : new Response('Method not allowed', { status: 405 });
    const res = await env.ASSETS.fetch(req);
    if (res.status !== 404 || (req.method !== 'GET' && req.method !== 'HEAD')) return res;
    return (await oldAddress(u, env)) || res;
  }
};
