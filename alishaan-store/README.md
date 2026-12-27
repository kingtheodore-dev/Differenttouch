# Alishaan Dress & Decor

A responsive luxury storefront starter inspired by the supplied Alishaan reference: midnight navy, deep teal, antique gold and warm ivory. Includes a local-first storefront, product catalogue, fuzzy search, cart, saved items, customer demo accounts, admin catalogue tools, promotions, soft archive/restore, JSON import/export, and an optional Python search-service hook.

> **Important:** This is a functional local prototype, not a production commerce backend. Browser localStorage and demo credentials are not secure, are device-specific, and can be edited by visitors. Do not accept payments, store sensitive customer data, or expose this demo admin login on a public deployment. Connect server-side authentication, database, authorization, inventory, order processing and payment verification first.

## Run locally

Requirements: Node.js 18+ and npm.

```bash
npm install
npm run dev
```

Open the local URL printed by Vite (normally http://localhost:5173). To create a production static bundle:

```bash
npm run build
npm run preview
```

## Demo admin

Visit `http://localhost:5173/admin` (or append `/admin` to your deployed preview URL).

- Email: `admin@alishaan.local`
- Password: `AlishaanDemo!2026`

The footer also includes a Studio login link. This is a local demonstration gate only; anyone with the demo credentials can enter. Replace it with server-side authentication and authorization before any public launch.

## Features

- **Storefront:** responsive navigation, collections, editorial hero, product cards and quick view.
- **Catalogue:** seeded placeholder products with `price: 0` and `priceLabel: TBD`; admin can update prices, create items, import/export JSON, and archive/restore.
- **Search:** frontend typo-tolerant edit-distance ranking over product name, category and description.
- **Cart:** size selection, quantity adjustment, removal, subtotal and active percentage promo calculation. Items without a confirmed price cannot be added.
- **Accounts:** browser-local demo registration/sign-in and saved products. Passwords are plain local demo data; replace immediately for production.
- **Promotions:** admin-created codes can be paused/activated.
- **Metrics:** registered account count and sales count are derived from local demo records. Sales remain zero until real order records exist; no fake live counters are presented.
- **AI hook:** `/ai-search` contains a FastAPI lexical-search baseline ready to replace with embeddings or a lightweight semantic model.

## Project structure

```text
alishaan-store/
├── assets/
│   ├── inspiration-homepage.jpg
│   ├── brand-card-original.jpg
│   └── alishaan-logo-panel.jpg
├── ai-search/
│   ├── app.py
│   └── requirements.txt
├── data/
│   └── products.json
├── src/
│   ├── main.js
│   ├── store.js
│   └── style.css
├── .env.example
├── .gitignore
├── index.html
├── package.json
└── README.md
```

## Product data and Google Drive catalogue

The supplied Drive folder could not be read in this build environment (Google Drive access is not enabled here), so no unverified products have been invented from it. The starter catalogue contains clearly marked sample placeholders only. Once you export the source list as CSV or JSON, use the Admin → Products → Import JSON workflow (the importer expects a JSON array using the fields in `data/products.json`). Alternatively replace `data/products.json` before starting the app.

## Connect a free database and authentication later

### Supabase (suggested path)
1. Create a Supabase project and define `products`, `profiles`, `orders`, `order_items`, `promotions`, and `saved_items` tables.
2. Enable Supabase Auth (email/password or magic link).
3. Add Row Level Security policies: public users can read active products/promotions; only authenticated users can manage their own profile, saved items and orders; only a server-verified admin role can mutate catalogue/promotions/archive.
4. Add the Supabase JS client and create a repository adapter implementing the same operations currently handled by `Store` in `src/store.js`.
5. Keep service-role credentials on a trusted server only. A Vite `VITE_*` value is public and must never contain a service-role key.
6. Move admin authorization to server-side policies/claims. Hiding a route in JavaScript is not security.

Firebase alternative: use Firebase Authentication + Firestore, enable Security Rules, and implement the same repository interface.

## Connect the Python AI search service

```bash
cd ai-search
python -m venv .venv
# Windows: .venv\\Scripts\\activate
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app:app --reload --port 8001
```

Health check: `GET http://localhost:8001/health`. Search: `POST http://localhost:8001/search` with `{ "query": "teal embroidered dress", "products": [...] }`. Configure `VITE_AI_SEARCH_URL` and add a frontend adapter/fallback so the store continues to work if the service is unavailable. Add CORS, rate limiting, request validation and authentication before exposing it publicly.

## Before launch checklist

- Replace demo auth and localStorage with a secure backend and role-based access control.
- Review every product, image licence, size, stock and real price.
- Confirm currency, tax, shipping zones, returns and privacy policies.
- Implement server-side order creation, stock reservation and payment webhooks.
- Add image storage/CDN and validate uploaded file types and sizes.
- Add automated tests, error monitoring, backups, accessibility review and SEO metadata.
- Configure HTTPS, environment secrets and production hosting.
