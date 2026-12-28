# Dandy Dancers · PHP migration requirements

**Audience** PHP implementer, QA engineer and migration agent

**Reference** SvelteKit revision `531e8b91a010b2465d940d7cfe2ee9b32ad659aa` · 27 December 2026

**Scope** 11 public guest routes, two languages, four page types, two illustrative phone flows and one shared carousel behavior.

> **Every screen is intended for guests.** A visitor who has never signed in must be able to open every URL directly, explore every step, read every answer and follow every contact or application link. A guest can be a prospective customer or a dancer interested in joining. Neither journey requires an account.

## Start here

1. Read the access contract and route table below. Treat an unexpected login redirect as a release blocker.
2. Use the [visual references](#visual-references) to reconstruct layout and [interaction requirements](interactions.md) for the behavior screenshots cannot show.
3. Load [English](reference/en.json) and [Spanish](reference/es.json) text directly. Import the [ordered public roster](reference/dancers.json). Preserve the [head and link contract](reference/routes.json) and [asset manifest](reference/assets.json).
4. Run the [acceptance plan](acceptance.md) against the PHP implementation. Report differences by requirement ID. Document intentional deviations separately.

The current application is a bilingual public introduction to professional tango dance partners in Buenos Aires. It serves adults aged 18 or older of every gender and level, including international visitors. Its goals are to explain the service, introduce the dancers, invite WhatsApp inquiries and direct prospective dancers to an external form. The status is **launching soon**. Dandy Dancers is a professional tango and cultural service. Dating and escort services are outside its scope.

### Guest access and system boundaries

| ID | Required behavior | Pass condition |
|---|---|---|
| G01 | Make all routes below public, including every registration and legal page. Apply the same policy to images, CSS, JavaScript, icons, sitemap, robots and LLM files. | Each works in a fresh browser profile with no session, cookies, token, invitation or prior navigation. |
| G02 | The two personas share guest permissions. Do not introduce an account creation form, age gate, role prompt, identity check or mandatory onboarding. | No user ID, dancer record or account lookup is needed to render a page. The age restriction is a service fact. |
| G03 | The PHP host may serve authenticated areas elsewhere. Mount this route group outside mandatory authentication and keep it independent of private layouts. | A signed-out request receives the public page. Do not expose private data or change the visitor's login state. Behavior of a separate signed-in application is outside scope. |
| G04 | Keep guest browsing read-only. Step changes, scrolling, opening dialogs and expanding FAQs are browser-local. | A fresh load starts at step 1. No booking, message, application, availability, review or payment is created. No storage or tracking consent is required to navigate. |
| G05 | All live conversion actions are outbound links. Only the destination service can complete them. | A WhatsApp link opens a prefilled inquiry. The application CTA opens Google Forms. Neither automatically sends or submits data. Third-party sign-in policies are outside this site's control. |
| G06 | Separate search visibility from permission to view. | A page marked `noindex` still returns its content to a guest. Do not protect it with a login or remove it from the language switcher. |

### Routes and indexing

Use the canonical origin `https://dandydancers.com`. Serve UTF-8 HTML at slash-terminated paths. The first URL segment controls language. Each localized row expands to two routes. Preserve browser back, direct reloads, fragment links and ordinary anchor navigation without a client-side router.

| ID | Paths | Response for a new guest | Search contract |
|---|---|---|---|
| R01 | `/` | Current English fallback HTML with immediate refresh to `./en/` and a Continue link. At hosting cutover use an HTTP 301 or 308 to `/en/`. | Current HTML has `noindex, follow`, canonical English and language alternates. Omit the root from the sitemap. |
| R02 | `/en/` · `/es/` | 200, main customer landing | Indexable by default. Self-canonical, reciprocal alternates, social metadata and JSON-LD. Only these two URLs belong in the sitemap. |
| R03 | `/en/taxi-dancer-registration/` · `/es/taxi-dancer-registration/` | 200, public information and external application links | Both robots and googlebot specify `noindex, nofollow`. Current output omits canonical and alternates. |
| R04 | `/en/terms-of-service/` · `/es/terms-of-service/` | 200, terms placeholder | Both directives specify `noindex, follow`. Self-canonical and translated alternates. |
| R05 | `/en/privacy-policy/` · `/es/privacy-policy/` | 200, privacy placeholder | Same as R04. |
| R06 | `/en/cookies-policy/` · `/es/cookies-policy/` | 200, cookies placeholder | Same as R04. |

**R07** Use an explicit route map. English is the fallback for language lookup. Do not turn arbitrary paths into additional English landing pages. Preserve the existing slugs. Normalize missing trailing slashes at the web server, keep query strings, avoid redirect chains and return an actual 404 for unknown pages. This normalization is a target hosting recommendation. Only the generated slash paths were inspected.

**R08** EN and ES links open the equivalent page in that language, including each individual legal document. Set the document language in the initial response. Mark the current language with `aria-current="page"` and underline it. No locale cookie, IP detection or browser-language redirect is necessary. The service also lists German, French, Turkish, Portuguese, Greek and Polish. These have no public language routes.

## Visual references

Captured from the production build in local Chrome 159 at 1× scale with motion allowed. Desktop viewport was 1440 × 900. Mobile was a 390 × 844 touch emulation. Full-page images extend below the viewport. Carousels were frozen at a repeatable starting position for capture. A fixed WhatsApp button appears only once in a full-page capture and must stay attached to the viewport during use.

| [English landing, full size](screenshots/01-landing-en.jpg) | [Spanish mobile entry](screenshots/02-hero-es.jpg) | [Same page after 450 px of scroll](screenshots/03-cover-es.jpg) |
|---|---|---|
| <img src="screenshots/01-landing-en.jpg" width="165" alt="Order of the six landing sections and footer"> | <img src="screenshots/02-hero-es.jpg" width="245" alt="Mobile tagline, two-line heading, photo and actions"> | <img src="screenshots/03-cover-es.jpg" width="245" alt="Rounded purple panel covering the dimmed hero"> |

| Screen | Reference | What to inspect |
|---|---|---|
| Definition dialog | [04 · English](screenshots/04-definition-en.jpg) | Backdrop, close control and text width |
| Customer demo | [05 · Step 2](screenshots/05-phone-en.jpg) | Dots above the phone, side arrows, white CTA and synchronized copy |
| Founder dialog | [06 · English](screenshots/06-founder-en.jpg) | Biography, external links and modal spacing |
| Recruitment | [07 · Full English page](screenshots/07-registration-en.jpg) | Separate visual hierarchy, form CTAs, comparison and FAQ |
| Dancer demo | [08 · Request details](screenshots/08-request-en.jpg) | Mock profile, schedule, illustrative amount and lower navigation |
| Comparison | [09 · Spanish mobile](screenshots/09-comparison-es.jpg) | Partial next card, progress dots and highlighted Dandy row |
| Legal | [10 · Spanish privacy page](screenshots/10-legal-es.jpg) | Placeholder layout and stacked mobile footer |

## Shared shell and integrations

**S01 · Header.** On all localized pages use the near-black header, light wordmark linking to the current language home, two-part tagline, outlined Instagram and WhatsApp icons and EN / ES selector. Keep email in the footer. Preserve both phrases as wrapping units. In Spanish the natural break follows “silla”. On mobile show a distinct tagline strip with a fine top border. On desktop place it beside the logo with a vertical divider. The header scrolls away.

**S02 · Footer.** Render the home logo, WhatsApp number, email, section navigation, Instagram handle, © 2026 Dandy Dancers and three legal links. Landing navigation order is benefits, dancers, testimonials, founder, dancer registration. On nested pages point section links back to the same language home. Include the additional local `#faq` link on registration. Use the localized navigation labels, including `why.linkLabel` instead of the marketing eyebrow.

**S03 · Persistent contact.** Show the round green WhatsApp link with white filled glyph, border and shadow at lower right. It is present across the site, including nested pages. Use a 60 px circle inset 16 px on small screens and 64 px inset 24 px from 768 px. It must not cover active controls or appear above a modal. Preserve its accessible name and focus ring.

**S04 · Destination contract.** Use real anchors. WhatsApp, forms, founder website and Instagram open in a new tab with `rel="noreferrer"`. Internal links stay in the same tab. Preserve email as a mail link. Never put a visitor's personal data in the URL.

| Action | Destination or value |
|---|---|
| Customer inquiry | `https://wa.me/5491155284015?text=` plus the message encoded once with PHP `rawurlencode`. Visible number is +54 9 11 5528-4015. |
| English prefill | Hi, I am interested in the taxi dancer service. |
| Spanish prefill | Hola, me interesa el servicio de taxi dancers. |
| Apply as a dancer | `https://forms.gle/xBP9ziEp49dAr5hq9` |
| Business email | `mailto:contact.dandydancers@gmail.com` |
| Brand Instagram | `https://www.instagram.com/dandydancers/` |
| Founder website and Instagram | `https://francocespi.com/` and `https://www.instagram.com/franco.cespi/` |

## Main landing page

**L01 · Composition.** Render header → hero → three-step phone preview → dancers → benefits → testimonials → founder → footer. Keep the hero and phone preview in one isolated wrapper to constrain sticky positioning. The current order supersedes earlier design drafts. Use exactly one H1. Each major section has an H2. Use H3 for step titles, dancer names and benefit titles.

| ID | Section | Required content and actions |
|---|---|---|
| L02 | Hero | Place “Book” or “Contratá” on line one and “Taxi Dancers” on line two. Include localized support text, inline underlined definition button, primary inquiry and secondary registration link. Keep the image visible behind the copy. |
| L03 | Phone preview | Eyebrow and fixed H2 in the copy column, numbered changing H3, short description, mock phone, illustration disclaimer and white inquiry button. Desktop phone left, copy right. On mobile place the copy above the phone and the CTA beneath it. |
| L04 | `#dancers` | Center a heading and introduction on dark plum. Present 30 public dancers in the exact order in the roster. Show photo and display name only, with a bottom contrast gradient. Keep portraits sharp and unmirrored at 3:4. Do not attach scores, invented biographies, profile links or availability. Follow with inquiry and registration actions. |
| L05 | `#why` | Six benefits in source order about belonging, dance level, classes, community, practice and peace of mind. White rounded cards on a plum-to-lavender gradient. Put each title on the left and a 24 × 24 outlined icon at top right. Use a star, check, graduation cap, people, checked shield and leaf. Description underneath. Add inquiry and the second definition trigger. |
| L06 | `#testimonials` | Use the two-part heading with its highlighted ending. Show five localized blockquotes with a decorative opening mark, italic body, divider, name and customer label. Keep attribution upright. Use the shared scrolling behavior and follow with an inquiry CTA. Keep existing copy separate from verified review data. |
| L07 | `#about` | Circular founder photo with purple border, eyebrow, heading, short description and a button opening Franco Cespi’s full biography with both founder links. Stack on narrow screens. |
| L08 | Conversion consistency | Five main inquiry buttons use “Hire a taxi dancer” or “Contratar un taxi dancer”. Also provide header, footer and floating WhatsApp links, for eight identical inquiry destinations per landing. Three registration links come from hero, dancers and footer. |

## Dancer recruitment and legal screens

**D01 · Recruitment is guest-facing.** It explains how a professional dancer can join. Render the localized header, photographic introduction with one H1, two explanatory paragraphs and application CTA. Follow with six recruitment benefits on the light patterned background, a second apply CTA, the dancer phone demo, comparison, third apply CTA, FAQ and shared footer. The three apply links go to the same Google Form. The header, footer and floating WhatsApp contact links remain available.

**D02 · Content distinctions.** Use `registration.why` without the landing icons or definition modal. Keep the recruitment preview separate from the customer demo. It shows interest in a request, followed by possible selection. Marking availability does not confirm a job. The informational copy mentions rate setting, notification and scheduling. The migrated public site implements no scheduling engine.

**D03 · Comparison.** Preserve four topics covering rate, time, confirmation and choice of dance partner. Compare working independently, through others and through Dandy Dancers. At 1024 px and wider render the topic column plus three alternatives. Below that, show a horizontally snapping sequence of four cards with two alternatives above the highlighted Dandy option. Keep localized labels, swipe hint and synchronized position buttons.

**D04 · FAQ.** Render all seven question and answer pairs at `#faq` using native disclosure semantics. The first starts open. Opening a second leaves the first open. Retain the rotating chevron. Questions cover the process, confirmation, advance availability, request details, who sets rates, overlapping requests and venue changes or cancellation.

**P01 · Legal placeholders.** Reuse a single template with a whitelisted document key, localized eyebrow, H1 and coming-soon message. Retain header, locale switch, floating contact and footer. These routes have no approved policy text yet. Do not fabricate legal terms or silently publish them as complete policies.

## PHP handoff

**Architecture recommendation.** The source is Svelte 5 and SvelteKit 2, built with Vite and adapter-static. It prerenders HTML and hydrates browser interactions. GitHub Actions builds with Node 22 and publishes `build/` on pushes to master or manual dispatch. The current workflow only publishes static output. A PHP runtime requires a PHP-capable host and its own deployment path. The target framework, server and PHP version are open decisions. Preserve the public contract regardless of the chosen stack.

| Source in the reference project | Suggested PHP responsibility |
|---|---|
| `src/routes/`, `src/hooks.server.js`, `src/lib/i18n/` | Explicit public GET routes, locale resolution and translation loading |
| `LandingPage.svelte`, `RegistrationPage.svelte`, `LegalPlaceholderPage.svelte` in `src/lib/` | Three page templates plus the root redirect |
| `src/lib/components/SeoHead.svelte`, `SiteHeader`, `SiteFooter`, `SocialLinks`, `FloatingWhatsApp` | Shared HTML layout and localized head, navigation and contact partials |
| Hero, About, Why, FAQ, comparison, preview and carousel components | Server-rendered partials with small browser modules for local behavior |
| `src/lib/config.js` | One configuration source for contacts, external form and message generation |
| `src/app.css`, component style blocks and inline SVGs | CSS tokens and explicitly scoped styles. Preserve the SVG paths and isolate repeated class names such as `.cta`, `.phone` and `.label`. |
| `static/` | Serve contents from the public web root. Preserve case, filenames, slash paths and MIME types. Keep source, fixtures and configuration outside the public document root. |

Use the host project's existing conventions. Render content, metadata and links in PHP before any JavaScript executes. Escape text and attributes for their output context, serialize JSON-LD safely, and use allowlisted locale and page keys. Avoid shared-cache leakage from private pages. No database, API connection, PHP session, authentication provider or Node process is required for these screens. A future live roster integration is a separate scope. Prefer the supplied public snapshot for parity.

**Handoff order.** Implement guest routing, language and head first. Port the shared shell and outbound links. Build the three page templates from the reference content. Then add interactive behavior, responsive rules and reduced motion. Run the checker and manual tests before any deployment. Keep the original site available until parity is accepted.
