# Brevo Gear

Static internal tool hub. Entry point: `index.html` -> `modules/<module>/index.html` -> tool pages.

```
index.html, architecture.html (architecture diagram, kept up to date with every change)
modules/crm/index.html, contacts-model-sync.html, custom-object-model-sync.html, custom-object-delete-all.html
modules/mcp/index.html, mcp-prompt-runner.html
modules/loyalty/index.html, loyalty-member-cleanup.html
local-proxy.py   (Loyalty API refuses browser origins: python3 local-proxy.py, then open http://127.0.0.1:8787/modules/loyalty/loyalty-member-cleanup.html)
```

- No build step, no server code. All links are relative, so it works on GitHub Pages and from a local folder.
- API keys are typed in the page and kept in tab memory only. Never commit keys.
- Add a tool: drop a self-contained HTML file in `modules/<module>/`, add a card in that module's `index.html`.
- Deploy: Settings > Pages > Deploy from branch `main` / root. Set Pages visibility to private (organization members only).
worker/loyalty-proxy-worker.js   (Cloudflare Worker relay for the Loyalty API; deploy once, paste its URL ending in /v3 in the Loyalty tool)
