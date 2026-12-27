<script>
  import { pauseCarousel } from '$lib/pauseCarousel.js';
  import { scrollCarousel } from '$lib/scrollCarousel.js';

  let { label, duration, gap, children } = $props();
</script>

<!-- svelte-ignore a11y_no_noninteractive_tabindex (Keyboard users need to focus the scroll region.) -->
<div
  use:pauseCarousel
  use:scrollCarousel
  class="carousel"
  role="region"
  tabindex="0"
  aria-label={label}
  style:--duration={duration}
  style:--gap={gap}
>
  <div class="scroll-range">
    <div class="track">
      {#each [false, true, true, true, true] as duplicate}
        <div class="carousel-list" aria-hidden={duplicate ? 'true' : undefined}>
          {@render children()}
        </div>
      {/each}
    </div>
  </div>
</div>

<style>
  @media (hover: hover) {
    .carousel:hover .track { animation-play-state: paused; }
  }

  .carousel:focus-visible .track,
  .carousel:global([data-paused]) .track,
  .carousel:global([data-dragging]) .track,
  .carousel:global([data-scrolling]) .track {
    animation-play-state: paused;
  }

  .carousel {
    width: 100%;
    margin-top: var(--carousel-margin, 0);
    padding-block: var(--carousel-padding, 1rem);
    overflow-x: auto;
    overscroll-behavior-x: contain;
    scrollbar-width: none;
    cursor: grab;
    mask-image: linear-gradient(to right, var(--transparent), var(--black) 4%, var(--black) 96%, var(--transparent));
    -webkit-mask-image: linear-gradient(to right, var(--transparent), var(--black) 4%, var(--black) 96%, var(--transparent));
  }

  .carousel:active { cursor: grabbing; }
  .carousel:focus-visible { outline: 2px solid currentColor; outline-offset: -3px; }
  .carousel:global([data-dragging]) { user-select: none; }

  /* Clip the extra trailing list so it fills the animation without extending the scrollbar. */
  .scroll-range { width: max-content; overflow: clip; }
  .track { position: relative; display: flex; width: max-content; animation: marquee var(--duration) linear infinite; will-change: transform; }
  .carousel-list { display: flex; flex: 0 0 auto; gap: var(--gap); padding-right: var(--gap); }

  .carousel-list:last-child { position: absolute; left: 100%; top: 0; }

  /* Four equal lists participate in layout. Each loop travels one list. */
  @keyframes marquee {
    from { transform: translateX(0); }
    to { transform: translateX(-25%); }
  }

  @media (prefers-reduced-motion: reduce) {
    .track { animation: none; }
    .carousel-list[aria-hidden='true'] { display: none; }
  }
</style>
