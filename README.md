# Code Wafra (كوبونافا)

[العربية](README.ar.md) · English

**Code Wafra** is a bilingual coupon-code site: Arabic and English. It explains how search codes work inside shopping apps, records what was actually observed in each test, and keeps the limits of that evidence visible instead of promising discounts it cannot prove.

Live site: **https://codewafra.com** (Arabic at `/`, English at `/en/`).

![Code Wafra homepage, Arabic](https://github.com/user-attachments/assets/4e37f1a2-4110-44a2-8b84-33325e98c089)

## What this repository is

The full source of the live site: a small static site generator and the content it generates.

- `scripts/build_site.py` builds the HTML pages from one data file. Standard library only, no network access, no third-party packages.
- `data/coupons.json` is the single source of truth for coupon data: store, code, entry point, evidence dates, and which claims are verified and which are not.
- `locales/languages.json` lists the languages both versions read from.
- `scripts/test_site.py` is an offline test suite. It parses the generated HTML and checks canonical links, `hreflang` alternates, JSON-LD blocks, one `h1` per page, meta descriptions, and that every internal link points at a file that exists.
- `assets/site.css` and `assets/site.js` are the styles and the small script. Every page reads and navigates with JavaScript turned off; the script only adds code copying and in-page search.
- `sitemap.xml`, `robots.txt` and `llms.txt` are the indexing files for search engines and AI crawlers.

Pages in the repository: home in Arabic and English, a guide per store (SHEIN, iHerb, Temu), country pages (Saudi Arabia, UAE, Kuwait, Egypt, Canada, UK, USA, Macau), how to use a code, new-user codes, Black Friday, an evidence log, and editorial policy, privacy, about and contact.

## Running it

```bash
python3 scripts/build_site.py     # rebuild the generated pages
python3 scripts/test_site.py      # offline checks over the output
node --check assets/site.js       # syntax check the script
```

Python 3, standard library only. No install step, no build service, no environment variables. The output is plain HTML served as-is, published with GitHub Pages from this repository.

## How it works

`build_site.py` reads `data/coupons.json` and writes the pages. Arabic and English read the same data, so a fact changes in one place.

The data file keeps what is known apart from what is not. For each code it records the store, the entry point, the country tested, the date the evidence was reviewed, and which claims stay unverified, for example whether a discount was actually applied in the cart. The evidence log page publishes that record as it stands, including the gaps.

## Who maintains it

The site's owner, [@tototete909090-collab](https://github.com/tototete909090-collab). The site earns affiliate commission when a visitor uses one of its codes, and every page says so.

## License

The source code in this repository is MIT licensed, see [LICENSE](LICENSE). The site content is not covered by that licence: the Arabic and English page copy, the coupon data in `data/coupons.json`, and the videos and images under `assets/evidence` remain the owner's and are not licensed for reuse.
