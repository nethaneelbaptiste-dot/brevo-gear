# Brevo Gear: instructions for Claude sessions

Brevo Gear is a static internal tool hub (GitHub Pages, repo `nethaneelbaptiste-dot/brevo-gear`, branch `main`, public). Live: https://nethaneelbaptiste-dot.github.io/brevo-gear/

## Structure
- `index.html` hub, `modules/<module>/index.html` module page, `modules/<module>/<tool>.html` one self-contained tool per file. Relative links only, no build step.
- Modules: `crm` (Contacts model replication, Custom objects model comparison, Custom objects delete all records), `mcp` (MCP Prompt Runner), `loyalty` (Loyalty Member Cleanup). CDP and WLT are "coming soon" cards.
- New tool: start from `templates/tool-template.html`, add a card in the module index, check links with `python3 -m http.server`, push to `main`.

## Rules
- Never commit API keys, MCP tokens or customer data. Keys live in tab memory only; never ask for them in chat; log at most the last four characters.
- Real Brevo calls go from the browser to `https://api.brevo.com/v3` (CORS verified from the Pages origin). Do not publish tools as Claude artifacts for real accounts: their CSP blocks `api.brevo.com`.
- Exception: the Loyalty API (`/v3/loyalty/*`) returns 403 `invalid origin` to browser calls from Pages. Loyalty tools call it through a relay: `worker/loyalty-proxy-worker.js` (Cloudflare Worker owned by the user; its URL is the tool's default, overridable in the tool; redeploy the Worker after any change to the file) or, without cloud, `python3 local-proxy.py`.
- Destructive actions: dry run by default, typed confirmation before deletes.
- Edit tools in place; do not create a second copy.
- `architecture.html` is the architecture diagram of Gear. Whenever a module, tool, relay, API route or hosting piece is added, removed or changes status (confirmed, planned, alternative), update its SVG, the reading notes and the "Last updated" line in the same commit, and copy it to the project folder `Brevo Gear architecture/`.

- `modules/crm/custom-object-schema.html` + `.enc` is passphrase-protected (private preview, AES-GCM). Never commit its plaintext or endpoint details; the plaintext source lives in the Claude project docs.

## Context and history (Claude project "Brevo Gear")
Specs, skills and decisions live in the Claude project docs under `CRM Models/`: `Brevo Gear micro-app structure.md`, `Brevo Contacts model replication/` (spec, SKILL.md, assets), `Brevo MCP Prompt Runner/`, `Brevo Loyalty member cleanup/`. Read the relevant doc before changing a tool, and write decisions back there after the work (project instruction: save outputs as a skill and as a spec).
Skills: `brevo-gear` (hub conventions), `brevo-contacts-model-sync`, `brevo-custom-object-model-sync`, `brevo-custom-object-delete-all`, `brevo-loyalty-member-cleanup`.

## Brand
Brevo tokens: brand #004228, band #C0FFA5, CRM #0B996E, MCP #004228, CDP #1EB8B8, LTY #FDC802, WLT #6358DE. Fonts Alexandria (headings) and Inter. Light and dark via `prefers-color-scheme`.
