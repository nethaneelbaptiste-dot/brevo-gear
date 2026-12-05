// Brevo Gear relay for the Loyalty API (Cloudflare Worker, module syntax).
// Why: api.brevo.com/v3/loyalty/* answers 403 "invalid origin" to calls that carry a browser Origin header.
// This Worker receives the call from the Gear page (allowed origin only), forwards it to Brevo WITHOUT Origin,
// and returns the answer with CORS headers. It stores nothing and logs nothing; the api-key header is passed through.
// Only /v3/loyalty/* (GET, POST, DELETE) and /v3/contacts/* (GET only) are forwarded, and only with a Brevo-looking key.
// An Origin check stops other websites, not scripts: the key-format and method limits keep misuse small.
const ALLOWED_ORIGINS = ["https://nethaneelbaptiste-dot.github.io"]; // add more Gear hosts here if needed
const UPSTREAM = "https://api.brevo.com";
const EXPOSE = "x-sib-ratelimit-limit,x-sib-ratelimit-remaining,x-sib-ratelimit-reset,retry-after";

export default {
  async fetch(req) {
    const origin = req.headers.get("Origin") || "";
    const ok = ALLOWED_ORIGINS.includes(origin);
    const cors = {
      "access-control-allow-origin": ok ? origin : ALLOWED_ORIGINS[0],
      "access-control-allow-headers": "api-key,content-type,accept",
      "access-control-allow-methods": "GET,POST,DELETE,OPTIONS",
      "access-control-expose-headers": EXPOSE,
      "access-control-max-age": "600",
      "vary": "Origin",
    };
    const json = (status, message) => new Response(JSON.stringify({ message }), { status, headers: { ...cors, "content-type": "application/json" } });
    if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: cors });
    if (!ok) return json(403, "origin not allowed by the Gear relay");
    const u = new URL(req.url);
    if (!/^\/v3\/(loyalty|contacts)(\/|$)/.test(u.pathname)) return json(403, "path not allowed by the Gear relay");
    if (!["GET", "POST", "DELETE"].includes(req.method)) return json(405, "method not allowed");
    if (u.pathname.startsWith("/v3/contacts") && req.method !== "GET") return json(405, "contacts are read-only through the Gear relay");
    if (!/^xkeysib-[A-Za-z0-9-]{20,}$/.test(req.headers.get("api-key") || "")) return json(401, "a Brevo API key (xkeysib-...) is required");
    const h = new Headers();
    for (const k of ["api-key", "accept", "content-type"]) if (req.headers.get(k)) h.set(k, req.headers.get(k));
    const r = await fetch(UPSTREAM + u.pathname + u.search, { method: req.method, headers: h, body: req.method === "GET" ? undefined : req.body });
    const out = new Headers(cors);
    for (const k of ["content-type", "retry-after", "x-sib-ratelimit-limit", "x-sib-ratelimit-remaining", "x-sib-ratelimit-reset"]) if (r.headers.get(k)) out.set(k, r.headers.get(k));
    return new Response(r.body, { status: r.status, headers: out });
  },
};
