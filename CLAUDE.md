# Brevo Gear: instructions for Claude sessions

Static internal tool hub on GitHub Pages (branch `main`). Conventions, history and specs: see the `brevo-gear` skill and the skill of the tool you change.

## Structure
- `index.html` hub, `modules/<module>/index.html` module page, `modules/<module>/<tool>.html` one self-contained tool per file. Relative links only, no build step.
- Modules: `crm`, `mcp`, `loyalty`. CDP and WLT are "coming soon" cards.
- New tool: start from `templates/tool-template.html`, add a card in the module index, check links with `python3 -m http.server`, push to `main`.

## Rules
- Never commit API keys, MCP tokens or customer data. Keys live in tab memory only; never ask for them in chat; log at most the last four characters.
- Real Brevo calls go from the browser to `https://api.brevo.com/v3`. Do not publish tools as Claude artifacts for real accounts: their CSP blocks `api.brevo.com`.
- Exception: the Loyalty API (`/v3/loyalty/*`) returns 403 `invalid origin` to browser calls from Pages. Loyalty tools call it through a relay (`worker/loyalty-proxy-worker.js`, a Cloudflare Worker; redeploy it after any change to the file) or, without cloud, `python3 local-proxy.py`.
- Destructive actions: dry run by default, typed confirmation before deletes.
- Edit tools in place; do not create a second copy.
- `architecture.html` is the architecture diagram. Whenever a module, tool, relay, API route or hosting piece is added, removed or changes status, update its SVG, the reading notes and the "Last updated" line in the same commit.
- `modules/crm/custom-object-schema.html` + `.enc` is passphrase-protected (AES-GCM). Never commit its plaintext or endpoint details.

## Brand
Brevo tokens: brand #004228, band #C0FFA5, CRM #0B996E, MCP #004228, CDP #1EB8B8, LTY #FDC802, WLT #6358DE. Fonts Alexandria (headings) and Inter. Light and dark via `prefers-color-scheme`.
