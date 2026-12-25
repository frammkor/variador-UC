<script>
  import { pauseCarousel } from '$lib/pauseCarousel.js';

  let { copy, registrationHref } = $props();

  // Public DD_DANCER profiles only (waitingForPublishingFlag = 0). DP filenames use dancerID.
  const dancers = [
    { id: 2, name: 'Edu' },
    { id: 3, name: 'Lau' },
    { id: 5, name: 'Angel' },
    { id: 4, name: 'Agos' },
    { id: 6, name: 'Brayan' },
    { id: 10, name: 'Juli' },
    { id: 7, name: 'Mariano' },
    { id: 11, name: 'Morena' },
    { id: 8, name: 'Lucas' },
    { id: 13, name: 'Agustina' },
    { id: 9, name: 'Enzo' },
    { id: 15, name: 'Lucila' },
    { id: 12, name: 'Janek' },
    { id: 21, name: 'Lee' },
    { id: 17, name: 'Santiago' },
    { id: 20, name: 'Chiqui' },
    { id: 27, name: 'Valu' },
    { id: 34, name: 'Gabriel' },
    { id: 33, name: 'Anahi B.' },
    { id: 40, name: 'Nico' },
    { id: 35, name: 'Nathalia' },
    { id: 48, name: 'Hary' },
    { id: 38, name: 'Eliana' },
    { id: 50, name: 'Guille' },
    { id: 39, name: 'Cande' },
    { id: 55, name: 'Javi' },
    { id: 45, name: 'Kari' },
    { id: 56, name: 'Benja' },
    { id: 58, name: 'Ámbar' },
    { id: 57, name: 'Ger' }
  ];
</script>

<section class="section dancers" id="dancers" aria-labelledby="dancers-title">
  <div class="container heading">
    <p class="eyebrow">{copy.eyebrow}</p>
    <h2 class="section-title" id="dancers-title">{copy.title}</h2>
    <p class="section-intro">{copy.intro}</p>
  </div>

  <div use:pauseCarousel class="carousel" aria-label={copy.carouselLabel}>
    <div class="track" style:--dancer-count={dancers.length}>
      {#each [false, true] as duplicate}
        <div class="dancer-list" aria-hidden={duplicate ? 'true' : undefined}>
          {#each dancers as dancer (dancer.id)}
            <article class="dancer-card">
              <div class="photo">
                <img
                  src={`/images/dancers/DP${dancer.id}.webp`}
                  alt=""
                  width="560"
                  height="560"
                  loading="lazy"
                  draggable="false"
                />
                <div class="identity">
                  <h3>{dancer.name}</h3>
                </div>
              </div>
            </article>
          {/each}
        </div>
      {/each}
    </div>
  </div>

  <div class="container actions">
    <button class="muted-cta" type="button" disabled>{copy.primaryCta}</button>
    <a href={registrationHref}>{copy.registrationCta}</a>
  </div>
</section>

<style>
  .dancers { overflow: hidden; color: var(--white); background: var(--primary-900); }
  .heading { text-align: center; }
  .heading :global(.eyebrow),
  .heading :global(.section-title),
  .heading :global(.section-intro) { margin-inline: auto; color: var(--white); }
  .heading :global(.eyebrow) { color: var(--primary-200); }
  .carousel { width: 100%; margin-top: 0; padding-block: 2.75rem; overflow: hidden; mask-image: linear-gradient(to right, var(--transparent), var(--black) 4%, var(--black) 96%, var(--transparent)); -webkit-mask-image: linear-gradient(to right, var(--transparent), var(--black) 4%, var(--black) 96%, var(--transparent)); }
  .track { display: flex; width: max-content; animation: marquee calc(var(--dancer-count) * 8s) linear infinite; will-change: transform; }
  .dancer-list { display: flex; gap: 2.75rem; padding-right: 2.75rem; }
  .dancer-card { position: relative; width: clamp(10.5rem, 38vw, 13rem); flex: 0 0 auto; isolation: isolate; overflow: hidden; border-radius: .85rem; outline: 1px solid var(--header-color); outline-offset: -1px; color: var(--white); background: var(--primary-500); }
  .photo { position: relative; aspect-ratio: 3 / 4; overflow: hidden; background: var(--primary-500); }
  .photo img { width: 100%; height: 100%; object-fit: cover; -webkit-user-drag: none; }
  .photo::after { position: absolute; z-index: 1; right: 0; bottom: 0; left: 0; height: 46%; content: ''; background: linear-gradient(var(--transparent), color-mix(in srgb, var(--primary-900) 90%, var(--transparent))); pointer-events: none; }
  .identity { position: absolute; z-index: 2; right: 1rem; bottom: 1rem; left: 1rem; text-shadow: 0 2px 10px color-mix(in srgb, var(--primary-900) 72%, var(--transparent)); }
  .identity h3 { margin: 0; color: var(--white); font-size: 1.125rem; font-weight: 600; }
  .actions { display: flex; margin-top: 2.5rem; align-items: center; flex-direction: column; gap: .85rem; }
  .muted-cta { min-height: 3rem; padding: .8rem 1.25rem; border: 1px solid color-mix(in srgb, var(--white) 24%, var(--transparent)); border-radius: 999px; color: color-mix(in srgb, var(--white) 68%, var(--transparent)); background: color-mix(in srgb, var(--white) 8%, var(--transparent)); font-weight: 700; cursor: default; }
  .actions a { color: var(--primary-200); font-size: .875rem; font-weight: 600; }

  @keyframes marquee {
    to { transform: translateX(-50%); }
  }

  @media (prefers-reduced-motion: reduce) {
    .carousel { overflow-x: auto; }
    .track { animation: none; }
    .dancer-list[aria-hidden='true'] { display: none; }
  }
</style>
