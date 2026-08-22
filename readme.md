# GYMBRO.TREN0 — Digital Fitness Store

Everything for your storefront: the website, 4 workout program PDFs, 1 nutrition
guide PDF, and 5 free "preview" PDFs (first 2 pages of each product, already
linked from the site).

```
gymbro-tren0/
├── site/                      ← your website. Upload this whole folder.
│   ├── index.html
│   ├── styles.css
│   ├── script.js
│   ├── config.js              ← EDIT THIS: brand name, prices, checkout links
│   └── previews/               ← free 2-page preview PDFs (already linked)
├── product-pdfs-full/          ← the real products. Do NOT put these in /site.
│   ├── beginner-3day-foundations.pdf
│   ├── upper-lower-4day.pdf
│   ├── hypertrophy-5day.pdf
│   ├── strength-focused-4day.pdf
│   └── balanced-nutrition-guide.pdf
└── README.md                   ← you are here
```

**Important:** the full product PDFs are kept separate from `/site` on purpose.
If you upload them to your website's public folder, anyone could guess or find
the URL and download them for free. Instead, upload them to whichever
checkout platform you choose (below) — that's what handles secure delivery
after someone actually pays.

---

## 1. Preview the site locally (optional)

Open `site/index.html` directly in a browser — double-click it. Everything
works with no build step, no npm install, no server required.

---

## 2. Put the site online

Pick whichever is easiest for you — all three are free for a simple site like this.

### Option A — Netlify (easiest, drag-and-drop)
1. Go to [app.netlify.com/drop](https://app.netlify.com/drop)
2. Drag the whole `site` folder onto the page.
3. Netlify gives you a live URL immediately (e.g. `random-name.netlify.app`).
4. In **Site settings → Domain management**, add your own domain if you buy one
   (e.g. from Namecheap or Google Domains) and point its DNS at Netlify.

### Option B — Vercel
1. Create a free account at [vercel.com](https://vercel.com).
2. Install the CLI (`npm i -g vercel`) or connect a GitHub repo containing the
   `site` folder, and deploy. Vercel auto-detects it as a static site.

### Option C — GitHub Pages (free, good if you're already using GitHub)
1. Create a new GitHub repo, push the contents of `site/` to it.
2. In the repo, go to **Settings → Pages**, set the source to your main branch.
3. GitHub gives you a URL like `yourusername.github.io/reponame`.

Any of these let you connect a custom domain (like `gymbrotren0.com`) later —
just buy the domain from a registrar and follow that platform's DNS instructions.

---

## 3. Connect real checkout links

Right now every "Buy" button in `config.js` has `checkoutUrl: "#"` — clicking
one just shows a reminder toast instead of navigating anywhere. Replace those
with real links from a payment platform that can deliver a file automatically
after purchase. Two good options:

### Option A — Gumroad or Payhip (simplest, no code)
Both are built specifically for selling downloadable files like yours.
1. Create a product for each program (upload the matching PDF from
   `product-pdfs-full/`), set your real price, and publish it.
2. Copy the product's checkout link (Gumroad: "Share" → copy link. Payhip: the
   product page URL).
3. Paste that link into the matching product's `checkoutUrl` in `config.js`.
4. The buyer pays, and Gumroad/Payhip emails them the PDF automatically — you
   don't have to do anything per-sale.
5. Do this once per product (4 programs + 1 nutrition guide) and once per
   bundle — for a bundle, Gumroad/Payhip let you attach multiple files to one
   product, or you can create a single "bundle" product with all the relevant
   PDFs attached.

### Option B — Stripe Payment Links
1. In your [Stripe Dashboard](https://dashboard.stripe.com), go to
   **Payment links → New**, create one per product/bundle with your price.
2. Stripe Payment Links don't deliver files on their own — you'll need to
   connect a simple automation (e.g. a free [Zapier](https://zapier.com) zap:
   "New Stripe payment → send email with file attached/link") so the buyer
   actually receives their PDF.
3. Paste each Payment Link URL into the matching `checkoutUrl` in `config.js`.

Either way, the edit is the same: open `site/config.js`, find the product, and
change:
```js
checkoutUrl: "#",
```
to:
```js
checkoutUrl: "https://your-real-checkout-link-here.com",
```

---

## 4. Edit branding, prices, and everything else

`site/config.js` is the one file that controls the whole storefront:

- **Brand name, TikTok/Instagram links, contact email** — top of the file, in `brand`.
- **Every product's name, description, what's included, price, and checkout link** — in `workoutPrograms` and `mealPlans`.
- **Bundles** (which products they include, price, discount shown) — in `bundles`.
- **FAQ questions and answers** — in `faq`.

You never need to touch `index.html`, `styles.css`, or `script.js` for routine
updates like a price change — just edit `config.js` and refresh the page (or
re-upload the folder if it's already live).

The one manual edit worth making in `index.html` is the **About** section —
replace the placeholder photo block and paragraph text with your real photo
and story (marked clearly with comments in the file).

---

## 5. About the product PDFs

All 5 PDFs in `product-pdfs-full/` are ready to sell as-is: cover page, table
of contents, weekly schedules, exercise tables with sets/reps/rest, warm-up
guidance, substitutions, progression instructions, and a blank printable
progress tracker (programs) or grocery list/recipes/meal planner (nutrition
guide). Every guide states clearly that it's general fitness/nutrition
education, not individualized medical or professional advice — keep that
disclaimer in place.

If you want to tweak any program's exercises, sets/reps, or the nutrition
content, the source is in the Python scripts used to generate them
(`build_workouts.py`, `build_nutrition.py`, `brand.py`) — ask me and I can
regenerate any PDF with your changes.

---

## 6. Before you launch — a short checklist

- [ ] Replace every `checkoutUrl: "#"` in `config.js` with a real link
- [ ] Replace `brand.tiktok`, `brand.instagram`, `contactEmail` with your real links
- [ ] Replace the About section text/photo in `index.html`
- [ ] Update the refund-policy line in the FAQ to match what you'll actually offer
- [ ] Double check prices in `config.js` match what you set up in Gumroad/Payhip/Stripe
- [ ] Test one full purchase yourself before sharing the link on TikTok
