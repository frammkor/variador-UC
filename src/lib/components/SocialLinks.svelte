<script>
  import { socialLinks } from '$lib/config.js';

  let { ariaLabel, whatsappMessage, compact = false, includeEmail = true } = $props();

  const links = $derived(socialLinks.filter((link) => includeEmail || link.id !== 'email'));

  /** @param {(typeof socialLinks)[number]} social */
  function getHref(social) {
    if (social.id !== 'whatsapp' || !whatsappMessage) {
      return social.href;
    }

    const separator = social.href.includes('?') ? '&' : '?';
    return `${social.href}${separator}text=${encodeURIComponent(whatsappMessage)}`;
  }
</script>

{#if links.length > 0}
  <nav class:compact aria-label={ariaLabel}>
    {#each links as social (social.id)}
      {@const href = getHref(social)}
      <a
        class="social-item"
        {href}
        aria-label={social.label}
        title={social.label}
        target={social.external ? '_blank' : undefined}
        rel={social.external ? 'noreferrer' : undefined}
      >
        {#if social.id === 'instagram'}
          <svg viewBox="0 0 24 24" aria-hidden="true">
            <rect x="3" y="3" width="18" height="18" rx="5"></rect>
            <circle cx="12" cy="12" r="4"></circle>
            <circle class="fill" cx="17.5" cy="6.5" r="1"></circle>
          </svg>
        {:else if social.id === 'email'}
          <svg viewBox="0 0 24 24" aria-hidden="true">
            <rect x="3" y="5" width="18" height="14" rx="2"></rect>
            <path d="m4 7 8 6 8-6"></path>
          </svg>
        {:else if social.id === 'whatsapp'}
          <svg viewBox="0 0 24 24" aria-hidden="true">
            <path d="M3.8 17A9.5 9.5 0 1 1 7 20.2L2.5 21.5Z"></path>
            <path
              stroke-width="1.5"
              d="M8 7h2l1.2 3-1.4 1.4a8 8 0 0 0 3 3l1.4-1.4 3 1.2v2a1.2 1.2 0 0 1-1.3 1.2A10.2 10.2 0 0 1 6.8 8.3 1.2 1.2 0 0 1 8 7Z"
            ></path>
          </svg>
        {/if}
        <span class="label">{social.label}</span>
      </a>
    {/each}
  </nav>
{/if}

<style>
  nav {
    display: flex;
    flex-wrap: wrap;
    align-items: center;
    gap: 0.75rem;
  }

  .social-item {
    display: inline-flex;
    min-height: 2.75rem;
    align-items: center;
    gap: 0.4rem;
    color: inherit;
    font-size: 0.875rem;
    font-weight: 650;
    text-decoration: none;
    text-underline-offset: 0.2em;
  }

  a.social-item:hover {
    text-decoration: underline;
  }

  a.social-item:focus-visible {
    border-radius: 0.25rem;
    outline: 2px solid currentColor;
    outline-offset: 3px;
  }

  svg {
    width: 1.2rem;
    height: 1.2rem;
    flex: 0 0 auto;
    fill: none;
    stroke: currentColor;
    stroke-linecap: round;
    stroke-linejoin: round;
    stroke-width: 1.75;
  }

  svg .fill {
    fill: currentColor;
    stroke: none;
  }

  nav.compact {
    flex-wrap: nowrap;
    gap: 0.2rem;
  }

  .compact .social-item {
    width: clamp(1.875rem, 9vw, 2.5rem);
    justify-content: center;
  }

  .compact .social-item:hover {
    color: var(--primary-200);
  }

  .compact .label {
    position: absolute;
    width: 1px;
    height: 1px;
    padding: 0;
    margin: -1px;
    overflow: hidden;
    clip: rect(0, 0, 0, 0);
    white-space: nowrap;
    border: 0;
  }

  .compact svg {
    width: 1.25rem;
    height: 1.25rem;
  }
</style>
