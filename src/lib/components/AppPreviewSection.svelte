<script>
  import { fade } from 'svelte/transition';

  let { copy, previewCopy, PreviewComponent, tone = 'purple', ctaHref = undefined } = $props();
  let activeStep = $state(0);
</script>

<section
  class:purple={tone === 'purple'}
  class:light={tone === 'light'}
  class="section preview-section"
  aria-labelledby="preview-title"
>
  <div class="container preview-layout">
    <div class="preview-copy">
      {#if copy.title}
        <p class="eyebrow">{copy.eyebrow}</p>
        <h2 class="section-title" id="preview-title">{copy.title}</h2>
      {/if}
      <div class="steps" aria-live="polite" aria-atomic="true">
        {#key activeStep}
          <div class="step-copy" transition:fade={{ duration: 220 }}>
            {#if copy.title}
              <h3>{activeStep + 1}. {copy.steps[activeStep].title}</h3>
            {:else}
              <h2 class="section-title" id="preview-title">{copy.steps[activeStep].title}</h2>
            {/if}
            <p>{copy.steps[activeStep].description}</p>
          </div>
        {/key}
      </div>
    </div>

    <div class="preview-demo">
      <PreviewComponent copy={previewCopy} bind:activeStep />
    </div>
    {#if ctaHref && copy.cta}
      <a class="cta" href={ctaHref} target="_blank" rel="noreferrer">{copy.cta}</a>
    {/if}
  </div>
</section>

<style>
  .preview-section.purple {
    color: var(--white);
    background: var(--primary-500);
  }

  :global(.landing-intro) .preview-section.purple {
    position: relative;
    border-radius: 1.25rem 1.25rem 0 0;
    box-shadow: 0 -0.75rem 2rem color-mix(in srgb, var(--primary-900) 32%, transparent);
    background: linear-gradient(
      to bottom,
      var(--primary-500) calc(100% - var(--section-space)),
      var(--primary-900)
    );
  }

  .preview-section.light {
    color: var(--text-color);
    background: var(--background-color);
  }

  .preview-layout {
    display: grid;
    justify-items: center;
    gap: 1rem;
  }

  .purple :global(.label) {
    color: var(--primary-200);
  }

  .purple :global(.progress button) {
    background: color-mix(in srgb, var(--white) 38%, var(--transparent));
  }

  .purple :global(.progress button.active) {
    background: var(--white);
    box-shadow: 0 0 0 3px color-mix(in srgb, var(--white) 18%, var(--transparent));
  }

  .preview-copy {
    width: 100%;
    max-width: 34rem;
    text-align: center;
  }

  .steps {
    display: grid;
    min-height: 8rem;
    align-items: center;
  }

  .preview-copy > .section-title {
    text-wrap: balance;
  }

  .preview-copy .eyebrow {
    margin-bottom: 0.75rem;
    text-wrap: balance;
  }

  h3 {
    margin-bottom: 0.75rem;
    color: inherit;
    font-size: clamp(1.5rem, 3vw, 2rem);
    line-height: 1.15;
    text-wrap: balance;
  }

  .cta {
    display: inline-flex;
    align-items: center;
    min-height: 3rem;
    padding: 0.8rem 1.25rem;
    border-radius: 999px;
    background: var(--white);
    color: var(--primary-600);
    text-decoration: none;
    font-weight: 700;
  }

  .cta:hover {
    background: var(--primary-50);
  }

  .step-copy {
    grid-area: 1 / 1;
  }

  .preview-copy .section-title {
    margin-inline: auto;
  }

  .purple .preview-copy .section-title,
  .purple .preview-copy p {
    color: var(--white);
  }

  .step-copy p {
    margin-bottom: 0;
    line-height: 1.2rem;
  }

  .preview-demo {
    display: grid;
    justify-items: center;
  }

  @media (min-width: 55rem) {
    :global(.landing-intro) .preview-section.purple {
      border-radius: 2rem 2rem 0 0;
    }

    .preview-layout {
      grid-template-columns: minmax(17rem, 0.75fr) minmax(0, 1.25fr);
      column-gap: 5rem;
      align-items: center;
    }

    .preview-copy {
      grid-column: 2;
      grid-row: 1;
      justify-self: start;
      text-align: left;
    }

    .preview-layout:has(.cta) {
      grid-template-columns: minmax(20rem, 0.75fr) minmax(0, 1.25fr);
      grid-template-rows: 2fr 1fr;
    }

    .preview-layout:has(.cta) .preview-copy {
      align-self: end;
    }

    .preview-layout:has(.cta) .preview-demo {
      grid-row: 1 / 3;
    }

    .cta {
      grid-column: 2;
      place-self: start;
    }

    .preview-copy .section-title {
      margin-inline: 0;
    }

    .preview-demo {
      grid-column: 1;
      grid-row: 1;
    }
  }
</style>
