// SPDX-License-Identifier: Apache-2.0 OR MIT
//
// Runs only for /404 and /404/ (assets.run_worker_first in wrangler.jsonc).
// The 404 page is published as the root 404.html, which static assets would
// otherwise serve at /404 with a 200 status: search engines then report it
// as a soft 404. Every other path is served by static assets alone.
export default {
  async fetch(request, env) {
    const page = await env.ASSETS.fetch(new URL("/404", request.url));
    return new Response(page.body, { status: 404, headers: page.headers });
  },
};
