# Brevo Gear

Static internal tool hub for repetitive Brevo tasks. Entry point: `index.html` -> `modules/<module>/index.html` -> tool pages.

```
index.html, architecture.html (architecture diagram)
modules/crm/       index.html, contacts-model-sync.html, custom-object-model-sync.html, custom-object-delete-all.html
modules/mcp/       index.html, mcp-prompt-runner.html
modules/loyalty/   index.html, loyalty-member-cleanup.html
worker/            loyalty-proxy-worker.js (relay used by the Loyalty tools)
local-proxy.py     local alternative to the relay
templates/         tool-template.html
```

- No build step, no server code. All links are relative: open it from GitHub Pages or serve the folder locally (`python3 -m http.server`).
- API keys are typed in the page and kept in tab memory only. Never commit keys or customer data.
