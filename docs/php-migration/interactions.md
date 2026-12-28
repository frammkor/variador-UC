# Interaction and presentation requirements

[Requirements](README.md) · [Acceptance tests](acceptance.md)

Implement equivalent behavior in PHP templates, CSS and client-side JavaScript. Keep the UI usable by guests. Each component owns its transient state. Moving through a demo must not navigate, submit a form or change another component.

## V · Layout system

**V01.** Preserve the CSS variables in `src/app.css`. Use border-box sizing, zero body margin, a 320 px minimum viewport and a 72rem maximum centered content width. Use 1rem gutters per side up to 768 px and 2rem above that breakpoint. Full-bleed photos, gradients and scrolling tracks extend outside the content container. Section padding is `clamp(4rem, 10vw, 7rem)` on each vertical edge.

**V02.** Retain the Inter-first system sans-serif stack. The baseline does not download a font. Use warm white surfaces, near-black header, plum backgrounds, high-contrast white hero text, bold tight headlines, widely tracked uppercase eyebrows and rounded pill CTAs. Keep visible hover and focus states. Standard CTAs have at least 3rem height and 700 weight. Use the supplied logo, inline icons and photos.

### Color contract

Use the [Dandy MVP color palette in Figma](https://www.figma.com/design/CaOcR5ifPn5UJO4LKFD0aU/Dandy-MVP?node-id=8021-4225) and the matching `src/app.css` variables. This palette supersedes the colors in the earlier migration screenshots. Preserve those screenshots as layout references. Use the values below for color comparisons, before gradients, transparency or image blending.

| Site role | CSS source | Hex |
|---|---|---|
| Page canvas and browser theme | `--background-color` | `#F5F5F4` |
| Cards, dialogs and reversed text | `--white` | `#FFFFFF` |
| Header, footer and body text | `--header-color` · `--body-color` | `#0D0D0E` |
| Heading and muted copy | `--heading-color` · `--muted-color` | `#44403C` · `#57534E` |
| Tagline and inactive language | `--header-text-color` · `--header-muted-color` | `#D6D3D1` · `#A8A29E` |
| Primary buttons and preview panel | `--primary-500` | `#904CAC` |
| Text on the white preview CTA | `--primary-600` | `#7F498D` |
| Benefits gradient, top to bottom | `--primary-900` · `--primary-800` · `--testimonials-background` | `#1A0622` · `#432371` · `#EED0FA` |
| Phone header gradient | `--preview-header-color` · `--preview-header-end-color` | `#0D0D0E` · `#1C1917` |
| Avatar fallback and confirmation panel | `--warm-surface` · `--primary-surface` | `#FAFAF9` · `#FBF3FE` |
| Uppercase social heading on dark footer | `--social-accent` | `#CF55FF` |
| WhatsApp button and hover, external brand | `--whatsapp-500` · `--whatsapp-600` | `#25D366` · `#1EBE5D` |

### Design swatches

Combine the column name and step to obtain the CSS token, for example `--gray-700`. The site uses a subset of these swatches. Keep the full scales available for shared PHP components.

| Step | Primary | Secondary | Gray |
|---|---|---|---|
| 25 | `#FBF3FE` | `#FEF6F0` | — |
| 50 | `#F8EAFD` | `#FEF0E6` | `#FAFAF9` |
| 100 | `#F5E2FC` | `#FEEDE2` | `#F5F5F4` |
| 200 | `#EED0FA` | `#FDE4D3` | `#E7E5E4` |
| 300 | `#D5B2E2` | `#FCCFB0` | `#D6D3D1` |
| 400 | `#BC85D2` | `#FAAE7B` | `#A8A29E` |
| 500 | `#904CAC` | `#CC8B79` | `#78716C` |
| 600 | `#7F498D` | `#9F6976` | `#57534E` |
| 700 | `#714674` | `#6A464F` | `#44403C` |
| 800 | `#432371` | `#352327` | `#292524` |
| 900 | `#1A0622` | `#23171A` | `#1C1917` |

| Feedback | 50 | 100 | 500 |
|---|---|---|---|
| Success | `#DFF7F0` | `#B7E1D5` | `#40AC8D` |
| Warning | `#FFECDB` | `#FDCEA8` | `#DC8534` |
| Danger | `#F9EDEF` | `#F3D2D6` | `#B94E4B` |
| Info | `#DAEDF9` | `#C7E9FF` | `#3498DB` |

The three medal colors are `--medal-1` `#BA9845`, `--medal-2` `#CA633A` and `--medal-3` `#78716C`. The common swatches are `--not-black` `#0D0D0E` and `--white` `#FFFFFF`. The green WhatsApp pair is specific to that external service. Keep it independent of the success palette.

**Mapping decisions.** The Figma board labels two secondary chips 800. The chip between 500 and 700 maps to 600, while the darker chip between 700 and 900 maps to 800. The palest success chip uses its bound Success/50 variable despite a repeated 100 caption. Use the blue Info column for feedback. The separate Brasil variants and reference logo colors are outside the Dandy site palette. Reserve the social accent for the uppercase social heading.

**V03.** Breakpoints are in rem. Pixel equivalents assume a 16 px root.

| Width or condition | Changes |
|---|---|
| Below 48rem | 90 px logo, 70 px header row, 55 px tagline strip, 15 px tagline. One benefit per row. Stack founder, FAQ and footer. |
| From 48rem / 768 px | 120 px logo, 96 px row, 39 px tagline strip. Two benefit columns. Founder, footer and FAQ use columns. FAQ heading sticks 2rem from top. Testimonial heading becomes left aligned. |
| Portrait below 55rem / 880 px | Use portrait hero treatment below. Keep centered phone and copy, then CTA. |
| From 55rem / 880 px | Hero copy aligns left. Phone and steps share a two-column grid with a 5rem gap. White CTA sits below the copy. Larger top corner radii on the purple panel. |
| From 64rem / 1024 px | Put the tagline beside the logo at 18 px, remove the separate strip, show three benefit columns and change recruitment comparison to four columns. |

## H · Hero cover transition

**H01.** Use `/images/main-hero-milonga-v3.webp` at cover size with the reference gradient. Use center positioning on wide screens. In mobile portrait use 82.13% horizontal position and a vertical gradient with the lightest area at 65%. Place the copy near the top and actions near the bottom using flex, auto margin and 8rem top padding on actions. Keep the central faces visible. Do not force a fixed height that clips the last action.

**H02.** The initial minimum height equals 100svh minus the two header heights. Headline line height is 0.95 with −0.055em tracking. Desktop headline size is `min(14vw, 6.5rem)`, narrow portrait is `min(12vw, 4.5rem)`. Supporting copy uses `clamp(1.25rem, 5vw, 18pt)` with 1.4 line height. Preserve the explicit break before “Taxi Dancers” and the inline underlined definition action.

**H03.** The hero and the purple preview share an isolated wrapper. The preview follows in normal flow, is relatively positioned, has a top shadow and rounded upper corners of 1.25rem or 2rem. On scroll it paints over the pinned hero. The effect ends within this wrapper. Later sections must never trap the hero.

Use this observable behavior from `HeroSection.svelte` when motion is allowed. Measure again after viewport or hero size changes. Coalesce scroll updates with animation frames.

```text
visibleHeight = min(hero.offsetHeight, window.innerHeight)
pinTop = visibleHeight - hero.offsetHeight
progress = clamp((pinTop - wrapper.getBoundingClientRect().top) / visibleHeight, 0, 1)
overlayOpacity = 0.55 * progress
copyOpacity = clamp(1.5 - 2 * progress, 0, 1)
```

A negative pin offset lets a tall hero scroll until its lower actions are visible. At half cover the overlay is 27.5% opaque and the copy is 50% opaque. Scrolling upward reverses both. The overlay ignores pointer events. Disable pinning and fading while a hero descendant has visible keyboard focus. With reduced motion, use ordinary document flow and full opacity.

![Spanish portrait hero partly covered by the following panel](screenshots/03-cover-es.jpg)

## M · Dialogs

**M01.** The hero definition trigger and the link-style button below the benefits open the same localized dialog. The founder button opens a separate dialog with a longer biography and two external links. Each dialog has a heading used for its accessible name, a labeled close button, a dark translucent backdrop and internal scrolling. Max width is 38rem with at least 1rem viewport clearance. Keep the page position.

**M02.** Use native modal dialog behavior or equivalent. Move focus inside, contain keyboard focus, and restore it to the initiating control when closed. Escape, the close button and clicking the backdrop dismiss. Clicking the content must not dismiss. Only the intended dialog opens.

## T · Phone simulations

**T01.** Both phones start at index 0 and have exactly three states. Keep the screen, active indicator and nearby copy synchronized. Change text in a polite, atomic live region with a 220 ms fade in normal motion. Use actual localized text, independently rendered status bar, clock, header, mock menu, speaker and rounded screen. The small print identifies an illustrative preview. The image of a control inside the demo must never initiate a real transaction.

| Action | Result |
|---|---|
| Click or tap phone, press Enter or Space on it | Advance one step, bounded at step 3. Prevent Space from also scrolling the page. |
| Swipe left or right by at least 35 CSS px | Advance or retreat one step respectively. Capture the pointer and suppress the synthetic click after the swipe. Preserve vertical page scrolling. |
| Choose an indicator | Go directly to its step. Expose current step with `aria-current="step"`. |
| Customer previous or next button | Decrement or increment by one. Hide and disable the button when there is no destination. Never wrap between 1 and 3. |
| Reload or open the other locale | Initialize the corresponding page with its first step and localized labels. |

**T02 · Customer.** Keep the eyebrow and H2 fixed throughout. Use the changing numbered H3 from `previewSection.steps` and the internal screen strings from `hero.preview`. Three 4 px dots sit above the mockup, with a halo on the selected dot. The two slim 4 × 8 px chevrons sit halfway down the outside edges of the phone. Give them up to 44 × 44 px hit areas, constrained to 9vw width on narrow devices. At step 1 only next is visible, at step 2 both, at step 3 only previous. Hiding an arrow cannot move the phone or dots.

1. Show two example milongas. Nuevo Chiqué is selected and La Viruta is muted.
2. Show the example dancer list with Fran, Tito and Edu. The second row is selected. Include avatars, illustrative age and hourly amount, pending message and Continue affordance. Keep these separate from the public roster.
3. Show the checkmark and localized confirmation summary for Nuevo Chiqué, 24 Oct at 22:00 with Tito. No actual reservation exists.

![English customer phone at the middle step with both side arrows](screenshots/05-phone-en.jpg)

**T03 · Dancer.** Use `registration.previewSection` and `registration.preview`. Preserve the changing H2, bottom indicators and small disclaimer. The customer-only top controls and white CTA do not appear here.

1. Render five example searches grouped into three day sections. The list scrolls inside the phone.
2. Use the second example request. Show Sophie, the sample profile and schedule, party size, duration, venue, availability action and example total calculated from the sample rate multiplied by hours.
3. Show the availability acknowledgment with venue and time. Keep the distinction between expressing interest and being chosen.

The source fixtures live in `PhonePreview.svelte` and `TaxiRegistrationPreview.svelte`. Sample venue ratings, applicant ratings, prices, dates and outcomes belong only to the illustrations. They do not authorize offers, real listings, review schema or email delivery.

## C · One scrolling implementation for both lists

**C01.** Use one component for dancers and testimonials. Maintain independent scroll positions and pause state. A track spans the full viewport with subtle 4% masks on both sides. Clip the track inside its own region, avoiding horizontal document scroll. Use an accessible region name and keyboard focus. Only one logical list should be announced.

| Parameter | Dancers | Testimonials |
|---|---|---|
| Logical items | 30, order from roster | 5, locale order |
| Cycle | 8 s per profile, currently 240 s | 65 s |
| Gap including the seam | 2.75rem | 1.5rem |
| Width | `clamp(10.5rem, 38vw, 13rem)` | `min(84vw, 24rem)`, then `min(38vw, 28rem)` at 768 px |
| Presentation | 3:4, cover crop, gradient, name | Minimum 18rem tall, 2rem padding, italic quote, bottom-aligned attribution |

**C02 · Loop.** In the reference, four equal lists determine the scroll width. A fifth absolutely positioned copy fills the trailing edge within a clipped wrapper. The linear CSS transform runs from 0 to −25% of the four-list width, exactly one list including the trailing gap. The reset puts identical cards at identical positions. Only the first copy is exposed to assistive technology. Keep intrinsic card widths and prevent flex shrink. A different implementation is acceptable if it passes the same seam, performance and accessibility checks.

**C03 · Manual interaction.** Let horizontal trackpad movement, native swipes and arrow keys scroll the region. Support primary mouse drag with pointer capture and grab cursor. Do not translate ordinary vertical wheel events into horizontal movement. Preserve native vertical scrolling. Give each list an independent focus ring.

**C04 · Continuity.** If one list measures W, begin around scrollLeft W. Below 0.5W add W, above 1.5W subtract W. These shifts must be invisible. Track size changes and preserve the fractional progress after resize. Keep manual position when animation restarts.

**C05 · Pausing.** Pause while hovered on a hover-capable device, visibly focused, dragging or scrolling. Manual scroll has an 800 ms idle delay after the last event. A primary touch tap toggles pause. A second tap or a press outside clears that pause. A canceled pointer must not strand the carousel. Resume only when all pause reasons have cleared. With reduced motion, render one manually scrollable list and disable automatic motion and repositioning.

**C06 · Separate comparison.** The comparison in recruitment uses finite scroll snapping, not the infinite marquee. Determine its active topic from the card whose left offset is closest to the container's scroll position. A dot scrolls to that card. Only the narrow layout shows progress dots and a hint.

## A · Accessibility and resilience

- **A01** Use localized landmarks, headings, labels and accessible control names. Preserve the active language, current preview step, keyboard navigation and visible focus. Disabled arrows cannot receive focus. Provide touch targets larger than the glyph.
- **A02** Use the visible dancer name as the adjacent text alternative and hide duplicate decorative portraits and icons from screen readers. Name the founder portrait. Keep explicit image dimensions, lazy load below the fold and preserve logo link names.
- **A03** Honor changes to reduced motion without reload. Test static hero, manual lists, FAQ transitions and floating-button hover. Prefer instant demo and comparison transitions when motion is reduced. This last refinement is a target accessibility recommendation.
- **A04** Without JavaScript, serve meaningful text, navigation, links, first demo state, metadata and working native FAQ disclosures. JavaScript enhances the dialogs, cover progress, preview controls and wrapping. Avoid caching state between requests or initializing listeners twice.
