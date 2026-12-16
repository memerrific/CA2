# CA2 Website — Shared AI Work Log

This is the single canonical hand-over log for everyone working on the CA2 website, including Claude and ChatGPT/Codex. Do not create a separate assistant-specific log.

## Working agreement

Before making any change:

1. Pull or inspect the latest `main` branch.
2. Read this file from the top.
3. Check the latest commit and changed files so newer work is not overwritten.
4. Check whether a page is generated. If it is, edit its source or generator and regenerate it rather than editing generated output alone.

After making any change:

1. Test the affected desktop and mobile layouts.
2. Add a new entry directly below **Latest entries**, with the newest entry first.
3. Use the current Europe/London date and time.
4. Record the author, commit, files changed, what was completed, deployment status, and anything the next person needs to know.
5. Update this log in the same commit where practical, or in an immediate follow-up commit.
6. Never remove another contributor's work without recording the reason.

## Entry template

```text
### 2026-12-16 Europe/London — Claude (incorporated, no surname)

- Commit: included in this commit
- Files changed: `about.html`, `index.html`, service and town pages (regenerated), `tools/build_services.py`, `tools/build_towns.py`, `tools/seo.py`, `llms.txt`
- Completed: "Established 2019" is now "Incorporated 2019" everywhere; 2019 is when the limited company was formed, and Callum worked as a sole trader (own jobs and subcontracting) before that. About intro says so. Callum's surname removed from the website (About at-a-glance shows "Founder: Callum"; schema founder and foundingDate removed; llms.txt "Founder: Callum"). Insurance row removed from the at-a-glance box (the Insurance section sits just below it).
- Rules: do not use "established" or "founded" for 2019; do not put Callum's surname on the site. The footer LinkedIn icon still links to his personal profile (URL contains his surname): left in place pending Callum's decision.
- Deployment: pushed to `main`.

### 2026-12-16 Europe/London — Claude (insurance out of footer)

- Commit: included in this commit
- Files changed: `tools/site_shared.py`, `styles.css`, all pages (footer, asset version 20261216-4), `WEBSITE_ROADMAP.md`
- Completed: Insurance line removed from the footer at Callum's request. Insurance stays on the About page (`about.html#insurance`), FAQ and llms.txt.
- Deployment: pushed to `main`.

### 2026-12-16 Europe/London — Claude (insurance)

- Commit: included in this commit
- Files changed: `about.html` (Insurance section `#insurance`, at-a-glance line), `faq.html` (question + FAQPage schema), `tools/site_shared.py` (footer line) and all pages, `llms.txt`, `styles.css`, `WEBSITE_ROADMAP.md`
- Completed: Insurance from Callum: public liability £2m, employer's liability £10m, professional indemnity £100,000, legal expenses £150,000, certificates on request. Swimming pool cover not added (not yet held).
- Checks performed: About page and footer at 1440px and 390px, no overflow; FAQ JSON-LD parses.
- Deployment: pushed to `main`.

### 2026-12-16 Europe/London — Claude (enquiry buttons, terms, UK English)

- Commit: included in this commit
- Files changed: every page, `script.js`, `contact.html`, `book.html`, `terms.html`, `cookies.html`, `tools/site_shared.py`, `tools/page_template.py`, `tools/build_*.py`, `tools/build_redirects.py`, `sitemap.xml`, `WEBSITE_ROADMAP.md`
- Completed: All "Book a service" buttons are now "Make an enquiry" and every booking link goes to `contact.html#enquiry`; arriving with that hash loads the Tradify enquiry form straight away (cookie policy updated to match). `book.html` kept but noindex and out of the sitemap; old Wix booking URLs forward to the enquiry form. Terms page no longer says "Working draft" / "Drafting scope" / "Still to tailor": it now says it summarises how CA2 works and the full terms come with each written quotation. UK English check: no American spellings in visible text.
- Checks performed: hero button → contact page with the Tradify iframe loaded; plain contact page still click-to-load; 45 pages at 1440px and 390px, no errors.
- Deployment: pushed to `main`.
- Pending / hand-over: insurance details (see roadmap); Terms page content is still a summary, Callum may want final terms checked by a solicitor.

### 2026-12-16 Europe/London — Claude (launch: rebrand, domain, indexing)

- Commit: included in this commit
- Files changed: every page, `CNAME`, `robots.txt`, `llms.txt`, `sitemap.xml`, `script.js`, `feed.js`, `README.md`, `tools/site_shared.py`, `tools/seo.py`, `tools/build_sitemap.py`, `tools/build_towns.py`, `tools/build_services.py`, `tools/build_redirects.py` (new), redirect pages `services.html`, `tests.html`, `gallery.html`, `reviews.html`, `service-page/*.html` (new)
- Completed:
  - Rebrand decided by Callum: the business is "CA2 Heating & Plumbing" (CA2 Heating & Plumbing Ltd). All "CA2 Mechanical & Electrical" text replaced; nav item "Mechanical & Electrical" is now "Heating Systems"; Systems page title "Heating & Mechanical Systems in Sussex". Removed the rule in `tools/site_shared.py` that rewrote "CA2 Heating & Plumbing" back to "Mechanical & Electrical". The logo image still says Mechanical & Electrical (Callum to replace).
  - Launch: all URLs now https://www.ca2plumbing.com/; `CNAME` set to www.ca2plumbing.com (was apex; canonicals, sitemap and robots already used www, matching the old Wix site). noindex removed from all pages except 404, thank-you and redirect pages. DNS confirmed: apex A records to GitHub, www CNAME to memerrific.github.io, Google MX untouched.
  - Redirect pages for old Wix URLs (/services, /tests, /gallery, /reviews, /service-page/boiler-service, /service-page/service-diagnostics). 404 page uses `<base href="/">` so its assets load on nested paths.
  - Booking page: removed "mock calendar", "Demonstration", "Prototype" wording; slots are described as preferred times, confirmed by CA2; fallback phone/email shown under the send button.
  - Service and town page trust lists now match the homepage (no "Reply within one working day").
  - robots.txt explicitly allows Googlebot, Google-Extended (Gemini), Bingbot and AI assistants; business JSON-LD now includes Burgess Hill, West Sussex (from the old Wix site).
- Checks performed: all generators re-run, only intended diffs; JSON-LD parses on every page; 45 pages at 1440px and 390px with no errors, broken links or overflow.
- Deployment: pushed to `main`.
- Pending / hand-over: Callum to confirm GitHub Settings → Pages shows www.ca2plumbing.com and tick "Enforce HTTPS" once the certificate is issued; submit sitemap in Search Console; update Google Business Profile name/website; new logo image; town list vs Burgess Hill base.

### 2026-12-15 Europe/London — Claude (SEO, AEO, GEO)

- Commit: included in this commit
- Files changed: `tools/seo.py` (new), `llms.txt` (new), `favicon.ico`, `assets/favicon-32.png`, `assets/apple-touch-icon.png`, `assets/icon-512.png` (new), `about.html` ("CA2 at a glance" box), `index.html` (title), `tools/build_towns.py` (shorter titles), `styles.css` (`.quick-answer`, `.glance`), `README.md`, all pages (icons, JSON-LD, asset version 20261215-2)
- Completed: Favicon from the logo mark. Homepage business JSON-LD (HVACBusiness/Plumber, founder Callum Anscombe, credentials, areas; no MCS, reviews or awards). BreadcrumbList on 35 pages, Article on all 17 guides. "Quick answer" box under each guide lead (text lives in `tools/seo.py`, keep consistent with the guide). `llms.txt` facts file. Town titles shortened to "Heating Engineer in <Town> | CA2".
- Checks performed: all JSON-LD parses; `tools/seo.py` is idempotent (ran twice, no change); all 46 pages at 1440px and 390px, no JS errors, broken links or overflow.
- Deployment: pushed to `main`.
- Pending / hand-over: town list may not match where Callum works (Wix site says based in Burgess Hill; no page for Burgess Hill, Haywards Heath, Lewes). Awaiting Callum. Domain switch from Wix in progress (see chat); `llms.txt`, `tools/seo.py` BASE_URL and `tools/page_template.py` BASE_URL change at launch.

### 2026-12-15 Europe/London — Claude (grant wording)

- Commit: included in this commit
- Files changed: `tools/build_services.py`, `tools/build_towns.py`, `heat-pumps.html`, `heating-engineer-littlehampton.html` (regenerated), `systems.html`, `WEBSITE_ROADMAP.md`
- Completed: CA2 installs heat pumps through its partnership with Nu-Heat (MCS certified); this covers every heat pump job, any brand. Site now says eligible customers can claim the Boiler Upgrade Scheme grant through that route, while CA2 works towards its own MCS. Do not say CA2 itself is MCS certified.
- Checks performed: generators dry-run first showed no drift from the committed pages.
- Deployment: pushed to `main`.

### 2026-12-15 Europe/London — Claude (launch fixes)

- Commit: included in this commit
- Files changed: `styles.css`, `privacy.html`, `cookies.html`, `WEBSITE_ROADMAP.md`, `tools/site_shared.py` and all pages (asset version 20261215-1)
- Completed: Plumbing page service cards now stack on phones and tablets (the `.plumbing-grid` three-column rule was overriding the mobile one-column rule, so cards ran off screen). Privacy and cookie policies no longer call the site "temporary"; review date 15 December 2026.
- Decisions from Callum: booking stays as the demo for launch. LCL Awards logo stays (Callum is LCL approved). Production domain is ca2plumbing.com.
- Checks performed: plumbing.html at 390, 768, 1024 and 1440px, no horizontal overflow.
- Deployment: pushed to `main`.

### 2026-12-15 Europe/London — Claude (sitemap)

- Commit: included in this commit
- Files changed: `sitemap.xml`, `tools/build_sitemap.py` (new), `README.md`
- Completed: Sitemap rebuilt from every page (44 pages; 404 and thank-you excluded). Nine pages were missing, including heat-pumps, oil-boilers, underfloor-heating, water-pressure and four guides. `tools/build_sitemap.py` now generates it; at launch change `SITE_URL` and re-run.
- Deployment: pushed to `main`.

### 2026-11-05 Europe/London — Claude (reference review)

- Commit: included in this commit
- Files changed: `WEBSITE_ROADMAP.md` (new)
- Completed: Reviewed youroption.co.uk (Option Energy Solutions) as a reference. Notes, "fix now" items, "can do now" items and a "Later: only once it is true" table are in `WEBSITE_ROADMAP.md`. No website pages changed.
- Rule from Callum: do not put anything on the site that CA2 doesn't have yet (MCS, review counts or ratings, awards, Heat Geek Elite, approved-installer status). Park those in the roadmap's Later table.
- Pending / hand-over: Callum to confirm the footer "LCL Awards" logo, approve the Littlehampton grant wording fix, and send the Ordo site address. Read `WEBSITE_ROADMAP.md` before adding trust, review or pricing content.

### 2026-10-25 Europe/London — Claude (process cards)

- Commit: included in this commit
- Files changed: `script.js`, `tools/site_shared.py` and all pages (asset version 20261025-3)
- Completed: "From first conversation to handover" cards (homepage and town pages) now flip once on mouse hover and stay flipped; moving the mouse away no longer flips them back. Touch and keyboard still toggle on tap/Enter.
- Checks performed: hovered all four cards at 1440px, moved the mouse away; all stayed flipped; clicking does not flip back.
- Deployment: pushed to `main`.

### 2026-10-25 Europe/London — Claude (qualifications)

- Commit: included in this commit
- Files changed: `index.html`, `about.html`, `styles.css` (new `.quals` block at the end), `tools/site_shared.py` and all pages (asset version 20261025-2)
- Completed: Homepage hero trust list now follows Callum's LinkedIn certifications: Established 2019, Heat Geek trained, Level 3 heat pump qualified, OFTEC certified, Unvented hot water (G3), Water Regulations qualified. "East & West Sussex" and "Reply within one working day" removed from the homepage. New "Qualifications" section on `about.html` lists each certificate with issuer, validity and credential ID (G3 has no ID on LinkedIn).
- Wording rules: say "Level 3 heat pump qualified" (BPEC), never "MCS". OFTEC is assessed by NICEIC, expires March 2030; WRB Nov 2028; G3 Jun 2028. Update the About page when these renew.
- Checks performed: homepage and about page at 1440px and 390px; no JS errors or horizontal overflow.
- Deployment: pushed to `main`.
- Pending / hand-over: service pages (`tools/build_services.py`) and town pages (`tools/build_towns.py`) still show the old trust list ("OFTEC qualified ... East & West Sussex / Reply within one working day"); not changed yet, awaiting Callum's decision.

### 2026-10-25 Europe/London — Claude

- Commit: included in this commit
- Files changed: `styles.css`, `tools/site_shared.py` (ASSET_VERSION), all pages (asset version bump to 20261025-1)
- Completed: Homepage hero fade fixed on wide screens. The photo was sized from the hero height and anchored right, so on screens wider than about 2000px it stopped short of the fade and showed a hard edge. The photo now sits in a box from 18% to the right edge (`background-size: cover`), so it always fills that area, and the fade is measured across the photo itself, starting further left. The dark overlay behind the headline is slightly lighter to match. Mobile is unchanged (full-bleed photo).
- Checks performed: homepage at 390, 1280, 1440, 1880, 2560 and 3440px wide.
- Deployment: pushed to `main`.
- Pending / hand-over: `tools/site_shared.py` ASSET_VERSION was behind the pages (20261015-6 vs 20261016-3); now in step.

### YYYY-MM-DD HH:MM Europe/London — Claude or ChatGPT/Codex

- Commit: full SHA or “included in this commit”
- Files changed:
- Completed:
- Generated pages/source:
- Checks performed:
- Deployment:
- Pending / hand-over:
```

## Latest entries

### 2026-10-16 22:46 Europe/London — ChatGPT/Codex

- Commit: included in this commit
- Files changed: `styles.css`, `index.html`, `AI_WORK_LOG.md`
- Completed: Moved the desktop hero's visible photograph and blend substantially farther left so the plant-room image begins close to the headline instead of reading as a centre-screen divider. Increased the overlapping image area and moved both the image mask and dark overlay transition left while keeping the right side fully clear. Mobile remains unchanged.
- Checks performed: Preserved the no-seam overlapping construction, headline contrast, right-side clarity and stylesheet cache bust.
- Deployment: pushed to `main` for GitHub Pages.
- Pending / hand-over: Callum prefers the hero image to visually meet the text; do not return the transition to the centre of the viewport.


### 2026-10-16 22:42 Europe/London — ChatGPT/Codex

- Commit: included in this commit
- Files changed: `styles.css`, `index.html`, `AI_WORK_LOG.md`
- Completed: Removed the visible vertical seam in the desktop homepage hero. The high-resolution plant-room image now extends farther beneath the text side and its actual left edge is softened with a CSS transparency mask before the separate dark readability overlay is applied. Mobile retains its existing full-cover treatment without the desktop mask.
- Checks performed: Confirmed the screenshot's line matched the photograph boundary; preserved the sharp right-hand image, unchanged hero content and unchanged mobile crop; updated the stylesheet cache version.
- Deployment: pushed to `main` for GitHub Pages.
- Pending / hand-over: Do not return the desktop photograph to a non-overlapping right-hand panel. The image and dark area must overlap so no physical image edge can become visible.


### 2026-10-16 22:32 Europe/London — ChatGPT/Codex

- Commit: included in this commit
- Files changed: `assets/plant-room-wide-hd.webp`, `assets/icon-heating.png`, `assets/icon-heat-pump.png`, `assets/icon-ufh.png`, `assets/icon-controls.png`, `assets/icon-bathroom.png`, `assets/icon-maintenance.png`, `assets/icon-backups/original-white-background/`, `styles.css`, `index.html`, `AI_WORK_LOG.md`
- Completed: Restored Callum's untouched 1448×1086 plant-room source as the homepage hero; stopped stretching the photograph across the full desktop viewport; positioned it at the right/bottom and separated the left-to-right dark fade into its own CSS layer. Removed the white canvases from all six homepage service icons and supplied genuine transparent PNG backgrounds. Left the “Oil heating” wording unchanged.
- Image backups: The six previous white-background icons are preserved under `assets/icon-backups/original-white-background/`.
- Checks performed: CSS and HTML diff checks passed; hero source dimensions confirmed at 1448×1086; each replacement icon confirmed as a 256×256 RGBA PNG with transparent alpha and visually compared with its original subject.
- Deployment: pushed to `main` for GitHub Pages.
- Pending / hand-over: Review the hero on Callum's wide monitor after GitHub Pages refreshes. Keep the image right-aligned and do not restore full-viewport `background-size: cover` on desktop, as that was the source of the visible softness.

### 2026-10-16 21:18 Europe/London — Claude

- Commit: included in this commit
- Files changed: `assets/ca2-mechanical-electrical-logo.png`
- Completed: Restored the full-resolution logo (900×278). On 15 Oct I had shrunk it to 486×150 to save page weight, which made it look soft on high-resolution and scaled screens. Do not downscale the logo below about 3× its displayed height (it displays at up to 70px tall).
- Note: the homepage hero image `assets/plant-room-wide.jpg` is only 1200×900 and is stretched full-width, so it looks soft on wide screens. It has not been changed by Claude. It needs a higher-resolution original (ideally 2400px or more on the long edge) from Callum.
- Deployment: pushed to `main`.

### 2026-10-15 22:13 Europe/London — Claude

- Commit: included in this commit
- Files changed: `index.html`
- Completed: Reverted the homepage section order at Callum's request. It is back to: hero → service icons → About CA2 → FAQs → orange CTA strip → process → Recent projects. Callum wants About near the top, so visitors learn who CA2 is before seeing projects. The order is static HTML; there is no JS reordering. All other sweep changes stay.
- Checks performed: homepage loads with the expected section order and no errors.
- Deployment: pushed to `main`.
- Pending / hand-over: don't move About CA2 below projects.

### 2026-10-15 22:15 Europe/London — Claude

- Commit: included in this commit
- Files changed: `index.html`, `script.js`, `styles.css`, `feed.js`, `case-studies.html`, `systems.html`, `contact.html`, `README.md`, `sitemap.xml`, `data/projects.json` (renamed from `data/instagram.json`), `.github/workflows/instagram.yml`, `tools/site_shared.py`, `tools/fetch_instagram.py`; **removed** `projects.html` and `tools/build_projects.py`; all pages regenerated
- Completed:
  - **One footer.** The services/accreditations block and the bottom bar are now a single static footer from `tools/site_shared.py`. "Renovations & interiors" column replaced by "Areas we cover"; services link to their pages. The script no longer injects a second footer block, and the homepage's static copy was removed.
  - **Homepage order** (now static HTML, the JS reordering was removed): hero → service icons → Recent projects → process → About → FAQs → orange CTA strip.
  - **Instagram strip removed** from the homepage (Callum: too many photo rows, and projects are to be curated by hand). Recent Projects is manual: `data/projects.json` feeds a hidden-until-populated "Latest jobs" section at the top of `case-studies.html`. `projects.html` deleted; "Projects" in the nav and footer goes to `case-studies.html`. The Instagram workflow is manual-only and writes `data/instagram.json`, which the site does not display.
  - **Layout:** `.wrap` is now full width with a 32px gutter (14px on mobile) everywhere, so page headings line up with the content (Callum prefers left-to-right, not centred).
  - **Fixes:** hidden leftover image placeholder labels ("MECHANICAL & ELECTRICAL 1" etc. from `imageSlotMap`); collapsed the empty grey box on the contact page before the Tradify form loads; replaced "Credentials and launch direction" note on `systems.html` with a plain qualifications line; "Ventilation & future services" card rewritten as "Ventilation & MVHR"; Instagram added to contact page.
- Checks performed: full-page screenshots of 15 pages at 1440px and 390px reviewed; all pages load with no JS errors or horizontal overflow; no broken internal links.
- Deployment: pushed to `main`.
- Pending / hand-over: booking page still says "Prototype only" and "mock calendar" by design until booking is connected (Callum said leave for now).

### 2026-10-15 22:00 Europe/London — Claude

- Commit: included in this commit
- Files changed: `index.html`, `feed.js`, `styles.css`, all pages (asset version bump to 20261015-3)
- Completed: Homepage strip heading changed to "Latest work / Fresh from Instagram." (Callum's wording). Strip now spans the full page width like the other homepage sections, with tiles filling the row. Feed tile captions now cut at a word boundary with an ellipsis, three lines maximum.
- Checks performed: homepage at 1440px and 390px.
- Deployment: pushed to `main`.
- Pending / hand-over: the strip still shows the fallback project photos until the Instagram token is added (see README).

### 2026-10-15 21:56 Europe/London — Claude

- Commit: included in this commit
- Files changed: `privacy.html`
- Completed: Privacy policy now states that enquiry and customer details are kept in CA2's job-management system (CRM) and the legal bases for that; adds a business-transfer clause (records may pass to a new owner if the business is sold, with customers told); sets retention to "normally no longer than 12 months" for enquiries that don't proceed, and "at least six years" for accounting records.
- Generated pages/source: `privacy.html` is hand-written (not generated).
- Checks performed: page loads on desktop and mobile with no errors or overflow.
- Deployment: pushed to `main`.
- Pending / hand-over: Callum to check the ICO self-assessment for the data protection fee, and to delete non-proceeding enquiries from the CRM after about 12 months so practice matches the policy.

### 2026-10-15 21:51 Europe/London — Claude

- Commit: included in this commit
- Files changed: `book.html`, `thank-you.html`, `script.js`, `styles.css`, `faq.html`, `privacy.html`, `blog.html`, `sitemap.xml`, all pages (footer legal line, asset version), `assets/` (logo and icons resized), `tools/build_services.py` (new), `tools/build_guides.py`, `tools/build_towns.py`, `tools/site_shared.py`, new pages listed below
- Completed:
  - Booking: optional photo upload (up to 6, with previews). Because booking still uses `mailto:`, photos can't be attached; the email notes how many photos there are, and the thank-you page offers a pre-filled WhatsApp button to send them. Revisit when a form service is connected.
  - Thank-you page: personalised for bookings (`?type=booking&name=&photos=`), shows next steps.
  - New service pages: `heat-pumps.html`, `oil-boilers.html`, `underfloor-heating.html`, `water-pressure.html` (with FAQPage schema). Linked from the Services dropdown (`script.js` primaryLinks), footer and town pages.
  - New guides: `blog-how-combi-boilers-work.html`, `blog-how-heat-pumps-work.html`, `blog-oil-boiler-service.html`, `blog-pipe-sizing.html`; listed on `blog.html`.
  - FAQPage schema added to `faq.html`.
  - Footer legal line now includes "Registered in England and Wales" and the registered office address (Companies Act website disclosure).
  - Privacy policy: trading name, LinkedIn, WhatsApp photos and the on-site Instagram copies added; review date updated. Cookie policy checked: still accurate (no non-essential cookies; maps/Tradify are click-to-load).
  - Logo PNG and service icons resized (about 60% smaller). Project JPGs were already well compressed; no change.
- Generated pages/source: service pages from `tools/build_services.py`; guides from `tools/build_guides.py`; towns from `tools/build_towns.py`; `projects.html` from `tools/build_projects.py`; shared header contact and footer from `tools/site_shared.py` (re-run after any footer change). Note: `script.js` also rewrites the main nav links at runtime and injects the services/accreditations block on pages without one.
- Checks performed: internal link check (no missing files); every page loaded on desktop 1440px and mobile 390px with no JS errors or horizontal overflow; booking flow tested end to end with two photos through to the thank-you page.
- Deployment: pushed to `main` (GitHub Pages).
- Pending / hand-over: booking still `mailto:` (form service on hold at Callum's request); mock time slots kept for now; Instagram feed needs `INSTAGRAM_TOKEN` secret (see README); Google review rating to be added once 10+ reviews.

### 2026-10-15 21:45 Europe/London — ChatGPT/Codex

- Commit: included in this commit
- Files changed: `AI_WORK_LOG.md`
- Completed: Created this shared coordination log and established one hand-over process for Claude and ChatGPT/Codex.
- Checks performed: Confirmed that no `AI_WORK_LOG.md` already existed on `main`.
- Deployment: Repository-only documentation; no website deployment required.
- Pending / hand-over: Both assistants must read this file before future website work and add an entry after making changes.

### 2026-10-15 — Current website baseline (recorded by ChatGPT/Codex)

- Baseline commit: `74f740a7280a42924bc17d96b3358aa3051152c1`
- Recorded author of baseline work: Claude
- Completed: Rebranded the site to CA2 Mechanical & Electrical; added header phone and WhatsApp actions; standardised the footer; added the homepage trust strip; removed the MCS logo and described Heat Geek accurately as training; clarified that gas and LPG work is handled by Gas Safe registered partners; added four guides; added nine heating-engineer town pages; added `projects.html` and the homepage Latest Work feed; added the Instagram update workflow with existing project-photo fallbacks; added lazy loading; and updated the sitemap.
- Generated pages/source: Generator scripts are under `tools/`. Treat those scripts as the source of truth for their generated pages. The Instagram workflow is at `.github/workflows/instagram.yml`.
- Pending / hand-over: Review the current live site and repository before changing navigation, generated pages, project imagery, guides, booking, footer, or SEO files. Do not assume an older local checkout is current.

## Notes

- The live site is published from this repository with GitHub Pages.
- Never commit passwords, API keys, access tokens, private calendar credentials, customer information, or form submissions.
- Public business contact details may appear in the website, but secrets must be stored in the appropriate GitHub or hosting secret store.
