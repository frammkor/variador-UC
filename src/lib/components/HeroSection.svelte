<script>
  let { copy, modalCopy, openModal, registrationHref, ctaHref } = $props();
</script>

<section class="hero">
  <div class="container hero-layout">
    <div class="hero-copy">
      <h1>{copy.title}<br />{copy.titleSecondLine}</h1>
      <p class="supporting">
        {copy.supporting}
        <button class="definition-trigger" type="button" onclick={openModal}>{modalCopy.title}</button>
      </p>
      <div class="actions">
        <a class="primary-cta" href={ctaHref} target="_blank" rel="noreferrer">{copy.cta}</a>
        <a class="registration-link" href={registrationHref}>{copy.registrationCta}</a>
      </div>
    </div>

  </div>
</section>

<style>
  .hero {
    display: grid;
    min-height: calc(100svh - var(--header-main-height) - var(--header-tagline-height));
    padding-block: clamp(3rem, 8vw, 6rem);
    overflow-x: clip;
    background:
      linear-gradient(
        90deg,
        color-mix(in srgb, var(--primary-900) 78%, var(--transparent)) 0%,
        color-mix(in srgb, var(--primary-900) 56%, var(--transparent)) 52%,
        color-mix(in srgb, var(--primary-900) 32%, var(--transparent)) 100%
      ),
      url('/images/main-hero.webp') center / cover no-repeat;
  }

  .hero-layout {
    display: grid;
    gap: 3rem;
    align-items: center;
  }

  .hero-copy {
    max-width: 42rem;
    margin-inline: auto;
    text-align: center;
  }

  h1 {
    margin-bottom: 1.25rem;
    margin-inline: auto;
    color: var(--white);
    font-size: min(14vw, 6.5rem);
    line-height: 0.95;
    letter-spacing: -0.055em;
  }

  .supporting {
    max-width: 38rem;
    margin-bottom: 1.75rem;
    margin-inline: auto;
    color: color-mix(in srgb, var(--white) 92%, var(--transparent));
    font-size: clamp(1.25rem, 5vw, 18pt);
    line-height: 1.4;
    text-wrap: pretty;
  }

  .definition-trigger {
    display: inline;
    margin: 0;
    padding: 0;
    border: 0;
    color: var(--white);
    background: var(--transparent);
    font: inherit;
    font-weight: 600;
    text-decoration: underline;
    text-decoration-color: var(--primary-200);
    text-decoration-thickness: 1px;
    text-underline-offset: 0.2em;
    text-shadow: 0 1px 0.4rem color-mix(in srgb, var(--primary-900) 75%, var(--transparent));
    cursor: pointer;
  }

  .definition-trigger:hover {
    color: var(--primary-100);
  }

  .definition-trigger:focus-visible {
    outline: 3px solid var(--primary-200);
    outline-offset: 3px;
  }

  .actions {
    display: inline-grid;
    justify-items: center;
    gap: 0.75rem;
  }

  .primary-cta {
    display: inline-flex;
    min-height: 3rem;
    padding: 0.8rem 1.25rem;
    align-items: center;
    justify-content: center;
    border: 1px solid var(--primary-500);
    border-radius: 999px;
    color: var(--white);
    background: var(--primary-500);
    font-weight: 700;
    text-decoration: none;
  }

  .registration-link {
    color: var(--primary-200);
    font-size: 0.875rem;
    font-weight: 600;
    text-underline-offset: 0.2em;
  }

  @media (width < 55rem) and (orientation: portrait) {
    .hero {
      padding-block: 2rem;
      background:
        linear-gradient(
          color-mix(in srgb, var(--primary-900) 68%, transparent) 0%,
          color-mix(in srgb, var(--primary-900) 60%, transparent) 40%,
          color-mix(in srgb, var(--primary-900) 18%, transparent) 65%,
          color-mix(in srgb, var(--primary-900) 76%, transparent) 100%
        ),
        url('/images/main-hero-mobile.webp') center / cover no-repeat;
    }

    /* Leave the foreground faces visible between the copy and the actions. */
    .hero-copy {
      align-self: stretch;
      display: flex;
      flex-direction: column;
      align-items: center;
    }

    h1 {
      font-size: min(12vw, 4.5rem);
    }

    .actions {
      margin-top: auto;
      padding-top: 8rem;
    }
  }

  @media (min-width: 55rem) {
    .hero-copy {
      margin-inline: 0;
      text-align: left;
    }

    h1,
    .supporting {
      margin-inline: 0;
    }
  }
</style>
