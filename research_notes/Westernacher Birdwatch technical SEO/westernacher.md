# Westernacher Consulting (westernacher.com): live technical SEO inventory

All findings come from direct fetches with curl (browser UA) on 2026-12-19: HTML source, response headers, robots.txt, sitemaps, llms.txt. Nothing here says who built or configured what.

## Stack: CMS, page builder, SEO plugin

### Takeaway
The site runs WordPress with Elementor + Elementor Pro on the Kava child theme. Rank Math PRO handles SEO (including its Local SEO module and llms.txt generator) and WPML handles multilingual. Cloudflare APO serves full HTML from the edge cache, with Autoptimize, EWWW and Redis Object Cache behind it.

### Cited Findings
- No `<meta name="generator">` tag on the homepage. WordPress is confirmed by `link: <https://westernacher.com/wp-json/>; rel="https://api.w.org/"` and `/wp-includes/js/jquery/jquery.min.js?ver=3.7.1` — [Homepage](https://westernacher.com/)
- Rank Math: HTML comment `<!-- Search Engine Optimization by Rank Math PRO - https://rankmath.com/ -->`, schema script `class="rank-math-schema-pro"`. On /de/ the comment is localized ("Suchmaschinen-Optimierung durch Rank Math PRO") — [Homepage](https://westernacher.com/), [DE homepage](https://westernacher.com/de/)
- Elementor 4.3.4 (`elementor/assets/js/frontend.min.js?ver=4.3.4`), Elementor Pro 4.3.1. Elementor add-ons: Ultimate Addons for Elementor 1.45.5, Essential Addons Lite 6.8.5, Premium Addons 4.11.111, JetElements 2.9.2.3 — [Homepage](https://westernacher.com/)
- Theme folders: `kava`, `kava-child` — [Homepage](https://westernacher.com/)
- Other plugins seen in asset paths: `sitepress-multilingual-cms` (WPML), `searchwp` 4.6.1.1, `searchwp-live-ajax-search` 1.8.8, `ewww-image-optimizer` (lazysizes), `complianz-gdpr-premium` (cookie consent), HubSpot (`js.hs-scripts.com/8046588.js?integration=WordPress&ver=11.3.75`) — [Homepage](https://westernacher.com/)
- Autoptimize: 30 of 32 stylesheets load from `/wp-content/cache/autoptimize/css/autoptimize_single_*.css`. Autoptimize runs in "single file" mode (no aggregation) — [Homepage](https://westernacher.com/)
- Comment `<!-- Performance optimized by Redis Object Cache. -->` — [Homepage](https://westernacher.com/)
- Tracking: GA4 `gtag/js?id=G-91X26GPQZV`, etracker (`code.etracker.com/code/e.js`), LinkedIn Insight (snap.licdn.com), HubSpot forms — [Homepage](https://westernacher.com/)

### Inferences
- The setup is a large enterprise WordPress install with four Elementor add-on packs stacked on Elementor Pro. That stack explains the heavy front end (see performance).

### Gaps
- The Rank Math version is not exposed (no `ver=` asset from rank-math on the front end). The WPML version is not exposed either.

## Structured data (JSON-LD)

### Takeaway
Each page outputs a single Rank Math PRO `@graph`. It mixes Rank Math's automatic nodes with hand-written custom schema, and the custom nodes reuse the same `@id`s. The homepage graph therefore has two Organization, two WebSite and two WebPage nodes with identical `@id`s and conflicting values. Reference (case study) pages carry the richest custom schema. At least one blog article carries the NewsArticle of a different URL, and service pages output only a BreadcrumbList.

### Cited Findings
**Homepage** — one `<script type="application/ld+json" class="rank-math-schema-pro">` with `@graph` types, in order: `Place, Organization, WebSite, ImageObject, WebPage, Person, Article, VideoObject, Organization, ProfessionalService, WebSite, WebPage, BreadcrumbList, OfferCatalog` — [Homepage](https://westernacher.com/)
- Rank Math nodes: `#place` (PostalAddress Marlene-Dietrich-Platz 5, 69126 Heidelberg, Germany); `#organization` with `ContactPoint` (`+49 6221 187 62 – 0`, "customer support"), `location: {"@id": "#place"}`, `sameAs` Facebook + Twitter; `#website` with `SearchAction` `?s={search_term_string}`; `#webpage`; `Person #author` "Lisa-Marie Kaiser"; `Article #schema-1911455` with `keywords` "sap business consulting,sap integration,sap consulting,sap ewm consulting,..."; `VideoObject` for YouTube `U4i3VFAn43k` — [Homepage](https://westernacher.com/)
- Custom nodes appended to the same graph: a second `Organization` with the same `@id` `https://westernacher.com/#organization`, `foundingDate` 1969, `knowsAbout` [SAP, SAP S/4HANA, SAP EWM, SAP TM, SAP IBP, SAP Business Suite, SAP BTP, SAP Signavio, SAP LeanIX, ...], `sameAs` LinkedIn + YouTube; `ProfessionalService #serviceprovider` with `serviceType` [SAP Consulting, Business Consulting, Supply Chain Consulting, ERP Consulting, Digital Transformation]; a second `WebSite #website` (EntryPoint-style SearchAction, `inLanguage: en`, where the first says `en-US`); a second `WebPage #webpage`; `BreadcrumbList #breadcrumb`; `OfferCatalog #services` listing `Service` items such as "SAP S/4HANA Consulting" and "SAP EWM Co…" — [Homepage](https://westernacher.com/)
- Data errors in the homepage graph:
  - Rank Math Organization `legalName` is `"lisa-marie.kaiser@westernacher.com"` (an email address) and `email` is a personal staff address.
  - The custom Organization logo `https://westernacher.com/wp-content/uploads/logo-westernacher.png` returns **404**. The custom WebPage `primaryImageOfPage` `.../uploads/homepage-hero.jpg` also returns **404**.
  - The VideoObject `description` is YouTube's generic German boilerplate ("Auf YouTube findest du die angesagtesten Videos und Tracks...").
  - The homepage is typed as an `Article` with an author and keywords.
  — [Homepage](https://westernacher.com/), verified by HTTP status checks
- **Service page** `/supply-chain-solutions/supply-chain-planning/sap-epp-ds/`: the graph holds only `BreadcrumbList` (Home > Supply Chain Planning & Execution Solutions > Supply Chain Planning Expertise > ...). It has no WebPage, Organization or Service node — [SAP ePP/DS](https://westernacher.com/supply-chain-solutions/supply-chain-planning/sap-epp-ds/)
- **Office/location page** `/contact-worldwide/`: only `BreadcrumbList`. No per-office Place/LocalBusiness/PostalAddress markup is present. Rank Math Local SEO outputs `local-sitemap.xml` → `/locations.kml` with one Placemark (Heidelberg HQ) and an empty `<Point>` (no coordinates) — [Contact worldwide](https://westernacher.com/contact-worldwide/), [locations.kml](https://westernacher.com/locations.kml)
- **Blog article** `/when-does-automation-become-agentic/`: types `Place, Organization, WebSite, ImageObject, BreadcrumbList (Home > Business Transformation > article), WebPage, NewsArticle, WebPage, Organization, WebSite`. The `NewsArticle` has `@id https://westernacher.com/sap-ace-awards-2026/#article` with headline "Three Customers, Three Big Wins: ... SAP ACE Awards 2026". This is a different post's schema. The page has no Article node for itself — [Article](https://westernacher.com/when-does-automation-become-agentic/)
- **Reference / case study** `/references/clean-core-dna-belenos-on-sap-cloud/`: `Place, Organization, WebSite, ImageObject, BreadcrumbList, [WebPage, FAQPage], VideoObject, Organization, WebPage, Article (articleSection "Customer Success Story"), Quotation ×3, Review (5/5 rating, author CFO Tania Dimitrova), VideoObject, BreadcrumbList, Person ×2`. Duplicates appear here too: two `#webpage` nodes (one typed WebPage+FAQPage), two `#breadcrumb` nodes with different trails (2 items vs Home > References > case), and two VideoObjects — [Belenos reference](https://westernacher.com/references/clean-core-dna-belenos-on-sap-cloud/)
- **DE homepage**: Rank Math nodes use `@id`s with a trailing slash after the fragment (`https://westernacher.com/de/#place/`, `#organization/`, `#website/`), where EN uses `#place` — [DE homepage](https://westernacher.com/de/)

### Inferences
- The pattern fits custom JSON-LD pasted into Rank Math's custom schema (or a code snippet) and merged into Rank Math's own graph without reconciling `@id`s. The result is conflicting definitions of the same entity. This is an inference.
- The NewsArticle bleed on the agentic-AI post looks like a schema template copied from the ACE Awards post (both share `datePublished 2026-12-10T10:32:55+01:00`). This is an inference.
- The site shows real intent toward entity SEO (knowsAbout, ProfessionalService, OfferCatalog, Review/Quotation on case studies, FAQPage) with inconsistent execution. That makes it good material for a "what I would fix or did fix" story.

### Gaps
- Validation was not run in Google's Rich Results Test. Effects in Search Console are unknown.
- Only 5 pages were sampled. Other templates (events, industries) were not inspected.

## Sitemaps, robots.txt, llms.txt

### Takeaway
Rank Math sitemap index with paginated sub-sitemaps (~2,000 URLs), hreflang `xhtml:link` alternates and image entries. A minimal robots.txt. A Rank Math-generated llms.txt exists.

### Cited Findings
- robots.txt contents: `User-agent: * / Disallow: /wp-admin/ / Allow: /wp-admin/admin-ajax.php / Sitemap: https://westernacher.com/sitemap_index.xml` — [robots.txt](https://westernacher.com/robots.txt)
- `/sitemap_index.xml` (footer "XML Sitemap generated by Rank Math SEO Plugin") lists 13 sitemaps. URL counts (`<loc>` incl. image locs excluded): post 1–4 = 199/200/200/124 (≈723); page 1–4 = 200/200/199/137 (≈736); portfolio (references) 1–2 = 200/200 (400); events 1–2 = 121/66 (187); local-sitemap = 1 (locations.kml) — [Sitemap index](https://westernacher.com/sitemap_index.xml)
- The sub-sitemaps include `image:loc` entries (e.g. 654 in page-sitemap1) and `xhtml:link rel="alternate" hreflang` entries (e.g. 1,625 in page-sitemap1). All languages share one sitemap set. Page-sitemap language split: ja 106, de 102, zh-hans 91, zh-hant 77, fr 76, es 75, it 70, EN root ≈139 — [page-sitemap1](https://westernacher.com/page-sitemap1.xml)
- `/llms.txt` returns 200: "Generated by Rank Math SEO, this is an llms.txt file...". 239 lines, 189 links, sections `Sitemaps, Posts, Pages, (empty heading), Theme Parts, Downloads, Portfolio, Events` — [llms.txt](https://westernacher.com/llms.txt)

### Inferences
- The llms.txt exposes "Theme Parts" (Elementor template posts) and an empty `## ` heading, which suggests a default configuration (inference).

### Gaps
- Not checked whether Elementor library/theme-part URLs are indexable.

## Canonicals, meta robots, social tags, hreflang, redirects

### Takeaway
Clean basics. Every sampled page has a self-referencing canonical and `index, follow` with large-snippet directives. Search and 404 pages are noindexed. Redirects are canonical (http→https, www→apex, trailing slash). WPML serves 8 language versions in subfolders with translated slugs and an x-default.

### Cited Findings
- Meta robots on content pages: `follow, index, max-snippet:-1, max-video-preview:-1, max-image-preview:large`. `/?s=sap` and `/nonexistent-xyz/` (404) carry `follow, noindex` — [Homepage](https://westernacher.com/)
- Self-canonicals on all 5 sampled pages (e.g. `<link rel="canonical" href="https://westernacher.com/supply-chain-solutions/supply-chain-planning/sap-epp-ds/" />`) — [SAP ePP/DS](https://westernacher.com/supply-chain-solutions/supply-chain-planning/sap-epp-ds/)
- Redirects: `http://westernacher.com/` → 301 `https://westernacher.com/`; `https://www.westernacher.com/` → 301 apex; `/contact-worldwide` → 301 `/contact-worldwide/` — direct curl checks
- hreflang (homepage): en, de, es, fr, it, zh-hans, zh-hant, ja + `x-default` → `/`. Subfolders `/de/`, `/es/`, `/fr/`, `/it/`, `/zh-hans/`, `/zh-hant/`, `/ja/`. WPML language switcher classes `wpml-ls-statics-footer`, `wpml-ls-statics-shortcode` — [Homepage](https://westernacher.com/)
- Coverage varies per page. The contact page has all 8 languages with localized slugs (`/de/kontakt-weltweit/`, `/es/contacto-en-todo-el-mundo/`, `/zh-hans/quan-qiu-lian-xi/`), but some (it, zh-hant, ja) keep the English slug. The ePP/DS page has only en + de (`/de/supply-chain-loesungen/supply-chain-planning/sap-epp-ds/`). The blog post is English only (en + x-default). References have localized base paths (`/de/referenzen/`, `/es/referencias/`, `/it/referenze/`) — [Contact worldwide](https://westernacher.com/contact-worldwide/), [Belenos reference](https://westernacher.com/references/clean-core-dna-belenos-on-sap-cloud/)
- Open Graph/Twitter: full Rank Math set (og:locale en_US / de_DE on DE, og:type website/article, og:image 1200×630 WebP with alt, og:video for YouTube, `twitter:card summary_large_image`, `twitter:site @Westernacher`, Rank Math "Written by"/"Time to read" labels) — [Homepage](https://westernacher.com/), [DE homepage](https://westernacher.com/de/)
- Title patterns: "SAP ePP/DS: Production Planning | Westernacher", "Belenos Biosciences: SAP S/4HANA Cloud in 12 Weeks | Westernacher". The case study og:title differs from the `<title>` ("From spreadsheets to IPO-ready in 12 weeks: ...") — [Belenos reference](https://westernacher.com/references/clean-core-dna-belenos-on-sap-cloud/)
- Response header `link: <https://westernacher.com/>; rel=shortlink` and the WP REST `alternate` link remain exposed — [Homepage headers](https://westernacher.com/)

### Gaps
- I did not test whether every hreflang target returns 200 and links back (reciprocity). Only /de/, /ja/, /zh-hans/ homepages were confirmed 200.

## Information architecture and internal linking

### Takeaway
A mega-menu built around three layers: Expertise (business capability), SAP product pages, and Services, plus Supply Chain Transformation and Industries. Most URLs are flat single-level slugs. Supply Chain Planning is the exception, a true nested silo with matching breadcrumbs.

### Cited Findings
- Header menu (82 unique links) groups: **Expertise** (Supply Chain, Warehouse Management, Transportation Management, Business Network for Logistics, Yard Logistics, Supply Chain Planning, ERP, Data & Analytics, Business Transformation Management, Sustainability, Sourcing & Procurement, Digital Manufacturing, Asset Management, IoT). **SAP product pages** (SAP EWM, SAP TM, SAP YL, SAP Logistics Management, SAP GTS, SAP IBP, SAP SPP & eSPP, SAP BDC, SAP Analytics Cloud, SAP Datasphere, SAP Cloud ERP, SAP Business Suite, SAP Cloud ERP Private, SAP GROW, SAP GROW Fast, SAP Signavio, SAP LeanIX, SAP Activate, SAP BTP, SAP Green Token, SAP SCT, SAP SDX). **Services** (Digital Transformation, SAP S/4HANA Migration, Application Management, Quality as a Service, International SAP Rollout, OCM, CSV, ...). **Supply Chain Transformation** (5). **Industries** (Discrete Manufacturing, Process Industries, Life Sciences & FMCG, Retail & Wholesale, Logistics Services). Plus References, Events & Webinars, Insights, Careers, About, Partnerships (SAP, Miebach), Contact worldwide — [Homepage](https://westernacher.com/)
- Flat URLs for most pages: `/warehouse-management/`, `/warehouse-management-with-sap-ewm/`, `/sap-ibp/`, `/process-industries/`. Nested silo: `/supply-chain-solutions/supply-chain-planning/{sap-epp-ds, apo-to-sap-ibp-transformation, sales-and-operations-planning-sop, ...}/` and `/internet-of-things-with-sap-iot/{connected-forklift, connected-fleets, ...}/` — [page-sitemap1](https://westernacher.com/page-sitemap1.xml)
- CPT bases: `/references/` (portfolio CPT, 400 URLs across languages), `/events-webinars/`, posts on root slugs with `/category/{name}/` archives (breadcrumb Home > Business Transformation > post) — [Article](https://westernacher.com/when-does-automation-become-agentic/)
- Duplicate-intent pairs exist in the menu: "Warehouse Management" `/warehouse-management/` (Expertise) vs "SAP EWM" `/warehouse-management-with-sap-ewm/`; "Yard Logistics" `/yard-logistics-with-sap-yl/` vs "SAP YL" `/sap-yl/`; "Enterprise Resource Planning" and "SAP Cloud ERP" both point to `/sap-cloud-erp/` — [Homepage](https://westernacher.com/)
- No visible Rank Math breadcrumb HTML (`rank-math-breadcrumb`) appeared on sampled pages. Breadcrumbs exist only in JSON-LD — sampled pages

### Inferences
- The capability-vs-SAP-product split is a deliberate keyword-targeting model (business problem queries vs SAP product queries). It also creates cannibalisation risk on the pairs above (inference).

### Gaps
- In-content internal linking density was not measured.

## Performance signals

### Takeaway
Strong delivery layer: Cloudflare APO edge HTML cache, Brotli, HTTP/3, immutable asset caching, preloaded WebP LCP poster, lazy-loading. The front end is heavy: ~860 KB HTML, 72 unique CSS/JS files (~945 KB compressed), render-blocking jQuery and HubSpot scripts in `<head>`, four Elementor add-on packs, GSAP + Slick from cdnjs. INP and TBT are the obvious Core Web Vitals risks.

### Cited Findings
- Headers: `server: cloudflare`, `cf-cache-status: HIT`, `cf-apo-via: tcache`, `cf-edge-cache: cache,platform=wordpress`, `x-cache: HIT`, `age: 808`, `content-encoding: br`, `alt-svc: h3=":443"`. Also HSTS `max-age=31536000; includeSubDomains`, a CSP with nonce + `strict-dynamic`, `permissions-policy`, `x-frame-options: SAMEORIGIN` — [Homepage headers](https://westernacher.com/)
- Static assets: `cache-control: public, max-age=2592000, immutable`. A JPG upload requested with `Accept: image/webp` still returned `content-type: image/jpeg` with `cf-polished: vary_header_present` (Polish did not convert it) — direct curl check
- Homepage HTML size 859,962 bytes uncompressed (DE homepage 854,973; reference page 716,970) — [Homepage](https://westernacher.com/)
- Homepage requests: 32 stylesheet links (23 in `<head>`, some duplicated: one Autoptimize file appears 3×) and 44 script tags (one Autoptimize JS appears 3×). 72 unique CSS/JS URLs totalling ≈944,776 bytes compressed. 46 inline `<style>` blocks, 54 inline scripts. 35 `defer`, 3 `async` — [Homepage](https://westernacher.com/)
- Render-blocking in `<head>`: `jquery.min.js` and `js.hsforms.net/forms/v2-legacy.js` + `v2.js` have neither defer nor async. No `media="print"` async-CSS pattern — [Homepage](https://westernacher.com/)
- Third-party origins: cdnjs (Slick 1.8.1, GSAP 3.12.2 + ScrollTrigger), apis.google.com/platform.js, HubSpot, etracker, LinkedIn, GA4. dns-prefetch/preconnect hints exist for most of them — [Homepage](https://westernacher.com/)
- LCP handling: `<link rel="preload" as="image" fetchpriority="high">` for `poster-desktop.webp` (min-width: 901px) and `poster-mobile.webp` (max-width: 900px). One `<img fetchpriority>` per page. The hero is a `<video>` (2 video tags) — [Homepage](https://westernacher.com/)
- Images: 29 `<img>` on the homepage, 20 with `loading="lazy"` plus EWWW lazysizes (23 `lazyload` classes). Only 4 use `srcset`, 24 have width attributes. Img sources are mostly PNG (18) and JPG (4), with no `<picture>` and no AVIF. The og/social images and newer uploads are WebP — [Homepage](https://westernacher.com/)
- Fonts: no Google Fonts and no woff2 preload on the homepage. `/contact-worldwide/` has inline `font-display: auto` — [Contact worldwide](https://westernacher.com/contact-worldwide/)

### Inferences
- Edge-cached HTML should give good TTFB worldwide. The remaining CWV risk lies in main-thread work (jQuery + four Elementor add-on runtimes + GSAP + HubSpot) affecting INP/TBT, and in DOM size (~860 KB HTML suggests a very large Elementor DOM). This is inference: no lab or field (CrUX) data was collected.
- `font-display: auto` and the missing font preload are a possible CLS/FOIT source (inference, fonts not fully traced).

### Gaps
- No Lighthouse/PageSpeed or CrUX data was collected, so actual LCP/INP/CLS values are unknown.
- Font files live inside the Autoptimize CSS and were not traced.

## Does /llms.txt exist?

### Takeaway
Yes. Rank Math generates it (see the Sitemaps section).

### Cited Findings
- `https://westernacher.com/llms.txt` → 200 `text/plain`, header line "Generated by Rank Math SEO" — [llms.txt](https://westernacher.com/llms.txt)

### Inferences
- None beyond the above.

### Gaps
- None.
