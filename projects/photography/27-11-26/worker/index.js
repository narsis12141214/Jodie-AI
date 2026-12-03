// Sends the bare domain to www, handles blog comments, then hands everything to the static site.
const FROM = { email: 'comments@hadiphotographylondon.com', name: 'Hadi Photography website' };
const clip = (v, n) => String(v || '').replace(/\r/g, '').trim().slice(0, n);

async function comment(req, env) {
  const back = (path, state) => Response.redirect(new URL(path + '?comment=' + state + '#respond', req.url).toString(), 303);
  let f; try { f = await req.formData(); } catch (e) { return new Response('Bad request', { status: 400 }); }
  const page = clip(f.get('page'), 300);
  const path = /^\/blog\/[\w\-\/]*$/.test(page) ? page : '/blog/';
  if (clip(f.get('website_url'), 50)) return back(path, 'sent');            // honeypot: bots fill every field
  const text = clip(f.get('comment'), 5000), name = clip(f.get('author'), 120), email = clip(f.get('email'), 200);
  if (!text || !name || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return back(path, 'missing');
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

export default {
  async fetch(req, env) {
    const u = new URL(req.url);
    if (u.hostname === 'hadiphotographylondon.com') {
      u.hostname = 'www.hadiphotographylondon.com'; u.protocol = 'https:';
      return Response.redirect(u.toString(), 301);
    }
    if (u.protocol === 'http:') { u.protocol = 'https:'; return Response.redirect(u.toString(), 301); }
    if (u.pathname === '/api/comment') return req.method === 'POST' ? comment(req, env) : new Response('Method not allowed', { status: 405 });
    return env.ASSETS.fetch(req);
  }
};
