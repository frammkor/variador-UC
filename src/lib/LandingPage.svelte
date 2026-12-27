<script>
  import { getTranslations } from '$lib/i18n/index.js';
  import AboutSection from '$lib/components/AboutSection.svelte';
  import HeroSection from '$lib/components/HeroSection.svelte';
  import SeoHead from '$lib/components/SeoHead.svelte';
  import SiteFooter from '$lib/components/SiteFooter.svelte';
  import SiteHeader from '$lib/components/SiteHeader.svelte';
  import AppPreviewSection from '$lib/components/AppPreviewSection.svelte';
  import PhonePreview from '$lib/components/PhonePreview.svelte';
  import WhySection from '$lib/components/WhySection.svelte';
  import DancersCarouselSection from '$lib/components/DancersCarouselSection.svelte';
  import TestimonialsSection from '$lib/components/TestimonialsSection.svelte';
  import { getWhatsAppHref } from '$lib/config.js';

  let { language } = $props();
  const copy = $derived(getTranslations(language));
  const whatsappHref = $derived(getWhatsAppHref(copy.navigation.whatsappMessage));
  const registrationHref = $derived(`/${language}/taxi-dancer-registration/`);
  const footerLinks = $derived([
    { href: '#why', label: copy.why.linkLabel },
    { href: '#dancers', label: copy.dancers.eyebrow },
    { href: '#testimonials', label: copy.testimonials.eyebrow },
    { href: '#about', label: copy.about.eyebrow },
    { href: registrationHref, label: copy.hero.registrationCta }
  ]);
  const legalLinks = $derived([
    { href: './terms-of-service/', label: copy.legal.terms.title },
    { href: './privacy-policy/', label: copy.legal.privacy.title },
    { href: './cookies-policy/', label: copy.legal.cookies.title }
  ]);

  // Star, checkmark, graduation cap, community, shield and leaf.
  const benefitIcons = [
    'M12 2l3.1 6.4 7 1-5.05 4.95 1.2 7L12 18l-6.25 3.35 1.2-7L1.9 9.4l7-1Z',
    'M3.5 12.5 9 18 20.5 6.5',
    'M1.5 9 12 4l10.5 5L12 14Z M5 11v5.5q7 5 14 0V11 M22.5 9v7',
    'M15 8a4 4 0 1 1-8 0 4 4 0 1 1 8 0M4 21v-1a5 5 0 0 1 5-5h4a5 5 0 0 1 5 5v1M18 4a4 4 0 0 1 0 8M20 15a5 5 0 0 1 2 4v2',
    'M12 22C5 19 4 15 4 10V5l8-3 8 3v5c0 5-1 9-8 12ZM8.5 11.5l2.5 2.5 4.5-5',
    'M5.5 18.5C1 13 5 6 12 5c4-.5 7-1 9-3 1 9-1 18-10 18-2 0-4-.5-5.5-1.5ZM3 22c3-5 7-9 13-12'
  ];

  /** @type {HTMLDialogElement} */
  let modal;

  function openModal() {
    modal.showModal();
  }

  function closeModal() {
    modal.close();
  }

  /** @param {MouseEvent} event */
  function closeOnBackdrop(event) {
    if (event.target === modal) closeModal();
  }
</script>

<SeoHead language={language} title={copy.metaTitle} description={copy.metaDescription} />

<SiteHeader
  {language}
  copy={copy.navigation}
  homeHref="./"
  languageLinks={{ en: '../en/', es: '../es/' }}
/>
<main>
  <div class="landing-intro">
    <HeroSection
      copy={copy.hero}
      ctaHref={whatsappHref}
      {openModal}
      modalCopy={copy.taxiDancer}
      {registrationHref}
    />
    <AppPreviewSection
      copy={copy.previewSection}
      ctaHref={whatsappHref}
      previewCopy={copy.hero.preview}
      PreviewComponent={PhonePreview}
    />
  </div>
  <DancersCarouselSection
    copy={copy.dancers}
    ctaHref={whatsappHref}
    {registrationHref}
  />
  <WhySection
    copy={copy.why}
    icons={benefitIcons}
    definitionLabel={copy.taxiDancer.title}
    {openModal}
    ctaHref={whatsappHref}
    ctaExternal
  />
  <TestimonialsSection copy={copy.testimonials} ctaLabel={copy.hero.cta} ctaHref={whatsappHref} />
  <AboutSection copy={copy.about} />
</main>
<SiteFooter copy={copy.footer} links={footerLinks} {legalLinks} homeHref="./" />

<dialog bind:this={modal} aria-labelledby="taxi-dancer-modal-title" onclick={closeOnBackdrop}>
  <div class="modal-content">
    <button class="close" type="button" aria-label={copy.taxiDancer.modalClose} onclick={closeModal}>
      <span aria-hidden="true">×</span>
    </button>
    <h2 id="taxi-dancer-modal-title">{copy.taxiDancer.title}</h2>
    <p>{copy.taxiDancer.description}</p>
  </div>
</dialog>

<style>
  .landing-intro {
    isolation: isolate;
    background: var(--primary-900);
  }

  dialog {
    width: min(calc(100% - 2rem), 38rem);
    max-height: calc(100vh - 2rem);
    padding: 0;
    overflow: auto;
    border: 1px solid var(--primary-200);
    border-radius: 1rem;
    color: var(--text-color);
    background: var(--background-color);
    box-shadow: 0 1.5rem 4rem color-mix(in srgb, var(--primary-900) 28%, var(--transparent));
  }

  dialog::backdrop {
    background: color-mix(in srgb, var(--primary-900) 68%, var(--transparent));
    backdrop-filter: blur(3px);
  }

  .modal-content {
    position: relative;
    padding: clamp(2rem, 7vw, 3.5rem);
  }

  .modal-content h2 {
    max-width: 18ch;
    margin-bottom: 1.25rem;
    font-size: clamp(1.75rem, 5vw, 2.25rem);
    line-height: 1.15;
  }

  .modal-content > p {
    margin-bottom: 0;
    color: var(--body-color);
    font-size: 1.0625rem;
    line-height: 1.5;
  }

  .close {
    position: absolute;
    top: 1rem;
    right: 1rem;
    display: grid;
    width: 2.5rem;
    height: 2.5rem;
    padding: 0;
    place-items: center;
    border: 0;
    color: var(--heading-color);
    background: var(--transparent);
    font-size: 1.5rem;
    cursor: pointer;
  }

  .close:hover {
    color: var(--primary-500);
  }

  .close:focus-visible {
    outline: 3px solid var(--primary-500);
    outline-offset: 3px;
  }
</style>
