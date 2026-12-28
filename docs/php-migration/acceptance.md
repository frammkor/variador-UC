# PHP parity and release checklist

[Requirements](README.md) · [Interaction details](interactions.md) · [Guest checker](verify.py)

## Instructions for the migration agent

Work in the designated PHP application. Treat the supplied Svelte project and screenshots as read-only reference material. Preserve all existing public routes and guest access. Use the target application's conventions for public routes, templates, styles and JavaScript. Maintain the paths below even if template names change. Do not deploy, contact customers, submit forms or create real bookings as part of testing.

Record the tested commit, host, device, browser, locale and motion preference. For each failed check include the requirement ID, actual and expected outcomes, reproduction steps and screenshot. Treat unverified conditions as open. Pass the release gate only after reviewing the differences with the project owner.

### Baseline files

| File | Purpose |
|---|---|
| [reference/en.json](reference/en.json) and [reference/es.json](reference/es.json) | Resolved UTF-8 dictionaries from `translations.js`. Preserve accents, punctuation, Argentine voseo, arrays and paragraph boundaries. Some keys are unused. Use the source templates to decide what to render. |
| [reference/dancers.json](reference/dancers.json) | Ordered array of 30 public display names, stable numeric IDs and local WebP paths. Use a name and image from the same row. Do not sort by name or ID. |
| [reference/routes.json](reference/routes.json) | Browser-independent snapshot of the initial HTML for all 11 paths. Keys include language, title, H1s, metadata, canonical, alternates, JSON-LD, resolved link counts and important fragment IDs in document order. |
| [reference/assets.json](reference/assets.json) | Public paths, byte counts and SHA-256 digests of 60 tracked static files. Includes legacy assets for lossless copying. The manifest does not imply that every asset is currently displayed. |
| [screenshots](screenshots/) | Ten visual baselines with state descriptions in the [image index](README.md#visual-references). Use the full-page images for section order and the viewport shots for interaction states. |

The source tree contains all component styles, icons, example fixtures and assets. Use `static/images/dancers/DP{id}.webp` for the published roster. Portrait files are 560 × 560 before the CSS crop. The public list came from records with `waitingForPublishingFlag = 0`. If the PHP host later replaces the snapshot with a live feed, it must also exclude inactive records. Preserve the curated order and expose only approved public data. No raw SQL, applicant details, contact lists or source spreadsheets belong in the public site.

## Repeatable checks

Run from the reference repository root. The portable archive includes the reference source and the requirements at the same relative paths. Python 3 uses only its standard library. Only rebuilding the Svelte reference needs Node and npm.

```sh
# Optional rebuild of the original reference with Node 22
npm ci
npm run check
npm run build
python3 docs/php-migration/verify.py build --assets

# Against the PHP server, replace the example origin with the actual test origin
python3 docs/php-migration/verify.py http://127.0.0.1:8080 --permanent-root --assets
```

The checker sends independent anonymous GETs with no cookie jar or credentials. Redirects are failures except for the explicitly selected root behavior. Use an origin without a path prefix. Omit `--permanent-root` to test the old HTML root. Omit `--assets` to limit file checks to robots, sitemap and both LLM files. A nonzero exit reports differences. No outbound CTA is followed.

This is a strict comparison. Equivalent URL encoding, a different metadata convention or recompressed assets can produce differences. Review the actual change before updating a baseline. The checker does not prove complete text equivalence, test CSS or JavaScript, inspect private backend state or validate external service availability. Use the scenarios below as well.

## Browser and guest scenarios

| Test | Steps | Expected result |
|---|---|---|
| QA01 · G01–G06 | In a fresh browser context with cookies blocked, open each path directly, including both registration URLs and all six legal paths. Reload and use Back. | No login, authorization challenge, account modal, mandatory consent dependency, missing images or redirect to a private dashboard. No private identifying data in HTML. |
| QA02 · R01–R08 | Check the bare origin, both languages and every language switch from a nested page. Request a made-up path. | Correct slash path, language and equivalent document. Root ends at English. Unknown path returns 404. |
| QA03 · S01–S04 | Inspect each header, footer, logo, localized fragment, contact and legal link. Compare decoded WhatsApp text and form URLs with the fixtures. Do not submit anything. | All visible labels and targets agree. Five inquiry buttons and three recruitment links on each landing. Three Google Forms CTAs on each application page. No doubled encoding or hardcoded Spanish message on English pages. |
| QA04 · L01–L08 | Compare the full page to screenshot 01. Check the text in both dictionaries and the 30 ID/name/photo pairs in a single carousel list. | Correct order, two-line H1, no dancer scores or blur, six distinct icons, five italic quotes, founder and footer. No missing or transposed portraits. |
| QA05 · H01–H03 | Scroll slowly past the header, to halfway cover, then reverse. Repeat in short landscape, portrait and with keyboard focus inside the hero. | All CTAs become reachable. The phone panel covers the pinned image, copy fades smoothly, and the hero releases at the end of the wrapper. Keyboard focus remains visible. |
| QA06 · M01–M02 | Open the definition from both locations and the founder dialog. Test inside click, Escape, close and backdrop. Traverse with Tab. | Correct content and external destinations. The background cannot receive focus. Focus returns to the invoking control without losing scroll position. |
| QA07 · T01–T02 | Navigate 1 → 2 → 3 → 2 → 1 using arrows, dots, swipes, phone tap, Enter and Space. Test a vertical scroll starting over the phone. | One change per action, fixed H2 and matching numbered H3. Only right arrow on first, both on middle, only left on last. No real reservation request. |
| QA08 · C01–C05 | On both carousels, mouse-drag, swipe, use trackpad and keyboard in both directions. Cross the boundary several times, resize and wait through autoplay reset. | No blank runway, sudden jump, duplicate announcements or lost position. Hover and touch pause work. Scroll resumes after idle and release of pause conditions. Vertical scrolling still works. |
| QA09 · D01–D02, T03 | Open recruitment as a logged-out guest. Explore all three states. Inspect the selected request, sample calculation and confirmation wording. | Correct dancer-facing content, dots below phone and no duplicate customer controls. The example amount is 3 × US$30. No real availability is submitted. |
| QA10 · D03–D04, C06 | Swipe all four topics on mobile, click dots, then widen past 1024 px. Open two FAQ items and close one with the keyboard. | Selected dot tracks the nearest topic. Desktop shows all rows. Seven answers are available. First initially open and independent toggles work. |
| QA11 · V01–V03, A01–A04 | Test 320×568, 390×844, 768×1024, 880×900, 1024×768, 1440×900 and 3840×1080. Check 200% zoom, keyboard, device rotation and a physical touch device where available. | No page-wide horizontal overflow, clipped labels or unreachable actions. Side arrows remain visible on the middle phone step. Full-width tracks and comparisons handle their own overflow. |
| QA12 · A03–A04 | Toggle reduced motion on and off. Disable JavaScript and fetch each page again. | Reduced motion yields static hero and manual lists. Raw HTML includes navigation, main copy, metadata and outbound links. FAQ remains a native disclosure. |
| QA13 · P01 | Open all three legal documents in each language. | Matching title, coming-soon copy, footer, no invented policy text and no search indexing. |

## Search and hosting contract

- **E01** Use one descriptive localized title, meta description and H1 in the initial response. Keep absolute canonical URLs at `https://dandydancers.com`, independent of test hostname. Use the exact page-specific robots policies in the [route table](README.md#routes-and-indexing). Check response headers for accidental site-wide noindex rules.
- **E02** On both landing pages include EN, ES and x-default alternate links. English is the default. Preserve reciprocal alternates on both sitemap entries. The legal placeholders also have document-specific alternates but remain excluded from the sitemap.
- **E03** Preserve Open Graph website type, brand, localized title, description, URL, locale and alternate locale (`en_US`, `es_AR`). Keep Twitter summary_large_image and the dedicated `/images/DD-social.png` at 1200 × 630. Keep `DD-logo.png` for Organization, `DD-logo-light.png` for dark surfaces, the three root icon files and `franco-cespi.webp` for the founder.
- **E04** Emit valid JSON-LD on the landings. Reuse origin-root fragment IDs `#organization`, `#founder`, `#website`, `#service` and each localized page URL plus `#webpage`. Preserve graph links, founder Franco Cespi, 2026 founding year, Buenos Aires city in Argentina, audience, contact and languages from the snapshot. Do not infer Review, AggregateRating, Offer, FAQPage or LocalBusiness schema from examples or a visible FAQ.
- **E05** Serve `/robots.txt`, `/sitemap.xml`, `/llms.txt` and `/llms-full.txt` without an account or redirect to a generic page. Keep the crawler allow rule and sitemap URL. Maintain the launching-soon status and service boundaries in both languages and LLM files. Keep website languages distinct from service languages.
- **E06** On the PHP host verify public HTTPS, redirects, MIME types, case-sensitive paths and direct navigation. Ensure that server rewrites do not swallow icons, photos or machine-readable files. After deployment verify both sitemap URLs return the intended indexable 200 page. Submit the sitemap to Google Search Console and Bing Webmaster Tools when hosting changes, using authorized accounts. Check that the bare domain redirects permanently at HTTP level.

## Review before release

| Observation | Decision for the migration |
|---|---|
| Customer-facing copy invites booking while the LLM files describe a prelaunch service. | Preserve WhatsApp inquiries and the demonstration label. Do not infer live checkout, actual rates or booking availability. Get a separate launch decision before changing status. |
| The project checklist still describes a logo fallback. | The current implementation and image file already use a dedicated 1200 × 630 PNG. Preserve that asset. |
| Public profiles, sample data and unverified testimonials coexist. | Keep public photos separate from mock phone fixtures. Confirm testimonial permissions and authenticity before treating them as verified. Keep all examples out of structured offers and ratings. |
| Legal pages remain placeholders. | Retain the current noindex policy. The owner supplies approved policies and any future indexing decision. |
| The existing deployment publishes a static folder. | Configure PHP execution, TLS, redirects and rollback on the target infrastructure before DNS cutover. Keep the original deployment available for rollback. |
| A framework may apply auth or private layouts by default. | Test every public route without a session after middleware and production caching are enabled. Do not weaken protection on unrelated private routes. |

**Sign-off evidence.** Supply the checker output, screenshots for both languages at desktop and phone sizes, interaction test results, known differences and the final HTTP redirect/SEO report. This reference package captures the original system. It makes no claim that a PHP implementation has been deployed or verified.
