# Optional AI search backend

GitHub Pages cannot execute Python. The storefront currently uses typo-tolerant JavaScript search and does not require this folder. A future FastAPI service may accept a normalized query and return product IDs only; keep credentials server-side, validate inputs, rate-limit requests and configure CORS for the published storefront origin.
