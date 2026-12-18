# ProductPilot

Honest, research-based buying guides and tech news — live at
[getproductpilot.site](https://getproductpilot.site).

## Structure

- `site-src/` — Python static-site generator. `build.py` renders the whole
  site (home, categories, guides, news, legal pages) plus `styles.css`.
- `site-src/api/chat.js` — Vercel serverless function behind the "Ask AI"
  chat widget (top-right corner on every page).
- `docs/` — project checklists and plans.

## Build & deploy

```bash
cd site-src
python3 build.py          # writes the static site to the deploy folder
```

The generated folder is deployed to Vercel (project `productpilot`) with the
custom domain getproductpilot.site. `vercel.json` in the output keeps it a
plain static site; `api/chat.js` is picked up automatically as a serverless
function.

## AI chat widget setup (owner only)

The chat widget calls an OpenAI-compatible chat API **server-side only** —
the API key is never in client code or in this repo. To switch it on, set
these environment variables in the Vercel dashboard
(Project `productpilot` → Settings → Environment Variables), then redeploy:

| Variable | Required | Default | Meaning |
|---|---|---|---|
| `AI_CHAT_API_KEY` | Yes | — | API key for your AI provider |
| `AI_CHAT_BASE_URL` | No | `https://api.openai.com/v1` | OpenAI-compatible base URL |
| `AI_CHAT_MODEL` | No | `gpt-4o-mini` | Model name |

Until `AI_CHAT_API_KEY` is set, the widget shows a friendly
"not switched on yet" message instead of breaking.

Never commit a real key. `.env*` files are git-ignored; keep it that way.

## Notes

- Retailers: Amazon (main), eBay, AliExpress, plus labelled direct-brand
  links. Affiliate disclosure is on every page.
- No fake prices, reviews or lab-test claims — guides are research-based.

> Note: product/news images (112 JPG) are not in this repo; they live in the Vercel deployment of getproductpilot.site.
