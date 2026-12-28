# Alishaan Dress & Decor — Complete GitHub Pages storefront prototype

This ZIP contains a full static storefront and local demonstration studio. It is designed to be copied into the existing GitHub Pages publishing folder, not deployed as a nested folder.

## Install into the existing GitHub Pages repository

1. Download and unzip this archive.
2. Open your existing repository and navigate to the folder currently published at `Differenttouch/alishaan-store/`.
3. Back up the current files first.
4. Copy the **contents of this ZIP** into that publishing folder. `index.html`, `assets/`, `data/`, and `src/` must sit together at the publishing root. Do not add another nested `alishaan-store/` folder.
5. Commit and push. The site uses relative asset paths and is compatible with a GitHub Pages project subpath.

This archive does not connect to or modify your GitHub repository automatically.

## Run locally

Use VS Code Live Server, or run `python -m http.server 8080` from this folder and open `http://localhost:8080/`. Python is only a local static-file server; the storefront itself is HTML, CSS and vanilla JavaScript. No build step or Node installation is required.

## Demo studio

Open `admin.html`, or choose **Studio access** from the site footer. You can also navigate to `index.html#admin`.

- Email: `admin@alishaan.local`
- Password: `AlishaanDemo!2026`

These credentials are deliberately public demo credentials. The admin gate is client-side and is **not secure**. Do not use it for real customer records, private pricing, payment, inventory or production administration.

## Included prototype features

- Simplified fixed header with only profile, centered brand and working product search.
- Three-image hero slider with leftward slide transitions, a short pause and slow zoom easing.
- Existing editorial homepage concepts retained: Curated Collections, Featured Pieces, atelier, decor and newsletter.
- Editable Bridal & Couture, The Dress Edit, Home & Decor and Featured Pieces editorial pages; the first product receives a large editorial presentation and remaining pieces appear in a compact product grid.
- Rich-text content fields preserve pasted inline font styling without a separate font menu.
- Separate Women, Men, Boys and Girls category pages; two-column product grids on mobile.
- Stepped auto-moving product lanes with manual previous/next controls.
- Product details, sizes, cart, wishlist and typo-tolerant catalogue search.
- Account drawer, local profile details and immediately applied selectable themes.
- Alishaan Coins page and admin-configurable demo earning/redemption thresholds.
- Demo order creation, individual product cancellation with confirmation, purchase history and staged delivery animation (packing, dispatch preparation, near delivery, delivered). It does not use GPS.
- Admin studio for product add/edit/archive/restore/reordering, homepage hero and category labels, collection content and ordering, multiple product images, image uploads, promotions, reward rules, demo orders and JSON backup.
- Starter placeholder catalogue with unconfirmed prices clearly labelled.

## Important technical limits

GitHub Pages serves static files. Browser localStorage is local to one browser/device and is not a secure database. This prototype cannot provide real multi-device customer accounts, shared stock, shared coins, reliable shared order status, protected admin access, payment collection, or durable uploaded product images. Uploaded demo images and data stay in the current browser and may be lost if browser storage is cleared. The site deliberately labels these flows as demo functionality.

Before real commerce, connect a server/database and server-side authentication/authorization, image storage, payment provider, order workflow, email/SMS notifications and inventory transactions. Do not put private API keys in this frontend.

## Search and optional Python AI

The built-in JavaScript search works without a backend and includes typo-tolerant matching. `integrations/ai-search/` contains an optional FastAPI integration outline only. GitHub Pages cannot run Python; deploy that service separately if AI search is later required. The storefront continues to work without it.

## Folder layout

- `index.html` — storefront shell
- `src/css/main.css` — responsive design system
- `src/js/main.js` — storefront, account, order and demo studio interactions
- `data/products.json` — starter placeholder catalogue
- `assets/brand/` — brand mark and supplied reference images
- `integrations/` — future backend integration notes

## Data and currency

Starter prices are marked TBC. The demo uses EUR formatting based on the existing project configuration; change the currency formatter in `src/js/main.js` if the store's final operating currency differs. Product photos use HTTPS image sources and require internet access to load.

## UI refinement update

This package includes a focused refinement of the previous redesign:

- The account menu is now a compact side drawer over the current page; it does not navigate away from or reset the storefront scroll position.
- Home is available inside the account drawer. Cart, orders, wishlist, coins, history, addresses, support and account settings remain linked.
- Sign-in/sign-out controls are located in Account Settings. Guest users see Sign in; a local demo profile sees Sign out.
- Royal Navy, Midnight, Rose Velvet and Ivory Teal themes now use complete global colour-token sets and persist in browser storage. The selected theme applies across storefront, overlays and subpages.
- The four boxed department tiles have been replaced with product carousels for For Her, For Him, For Boys and For Girls. Each department also opens its full catalogue page.
- A persistent floating cart button opens the same cart data as the account drawer's cart link.
- About Us, Terms of Service and Privacy Policy pages are linked from the account drawer and footer. The terms and privacy content is starter demo copy and must be replaced with business-approved policies before a public production launch.

The website remains a static GitHub Pages demo. Local profile, cart, theme, order and admin data are browser-local and are not shared securely across customers or devices. Real authentication, shared inventory/orders, payments and legally final policies require a backend and business review.


## Version 3 update notes

- The initial homepage now hydrates from the catalogue on first load; the previous static placeholder shell could leave hero slides, collections and product lanes empty.
- Returning from a category or editorial route to Home rebuilds the homepage correctly.
- Added the four named appearance modes: Classic, Black & White, Soft Pink and Ivory Teal. Theme tokens now propagate through the shared page shell, navigation, overlays, cards and controls.
- Replaced account-menu text glyphs with consistent inline SVG line icons.
- Added local catalogue pagination via “Load more pieces” for long department listings. The catalogue grows as products are added in Studio; the current demo data remains finite until more products are entered.
- Added a Studio setting for changing the header/footer logo, alongside existing hero-image and collection-image controls.
- Product image failures now fall back to the Alishaan mark instead of a broken-image icon. Hero and catalogue photography still use the configured image URLs; use uploaded/local image files in Studio for reliable hosting.

### Validation note
The JavaScript module syntax, product JSON and CSS stylesheet were checked. A full interactive browser run could not be completed in this build environment because browser navigation is blocked by the environment, so test on a local static server or GitHub Pages preview before production use.
