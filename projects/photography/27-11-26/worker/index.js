// Sends the bare domain to www, then hands everything to the static site.
export default {
  fetch(req, env) {
    const u = new URL(req.url);
    if (u.hostname === 'hadiphotographylondon.com') {
      u.hostname = 'www.hadiphotographylondon.com'; u.protocol = 'https:';
      return Response.redirect(u.toString(), 301);
    }
    if (u.protocol === 'http:') { u.protocol = 'https:'; return Response.redirect(u.toString(), 301); }
    return env.ASSETS.fetch(req);
  }
};
