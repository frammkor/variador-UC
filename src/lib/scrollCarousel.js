/** @param {HTMLElement} carousel */
export function scrollCarousel(carousel) {
  const list = carousel.querySelector('.carousel-list');
  if (!list) return;

  const reduced = window.matchMedia('(prefers-reduced-motion: reduce)');
  const controller = new AbortController();
  const { signal } = controller;
  let width = 0;
  let lastX = 0;
  let resumeTimer = 0;

  const measure = () => {
    const next = list.getBoundingClientRect().width;
    if (!next) return;
    const progress = width ? (carousel.scrollLeft / width) % 1 : 0;
    width = next;
    carousel.scrollLeft = (reduced.matches ? progress : 1 + progress) * width;
  };

  // Keep a copy on either side so scrolling can continue in both directions.
  function onScroll() {
    if (reduced.matches || !width) return;
    const x = carousel.scrollLeft;
    if (x < width / 2) carousel.scrollLeft = x + width;
    else if (x > 1.5 * width) carousel.scrollLeft = x - width;

    carousel.setAttribute('data-scrolling', '');
    window.clearTimeout(resumeTimer);
    resumeTimer = window.setTimeout(() => carousel.removeAttribute('data-scrolling'), 800);
  }

  const observer = new ResizeObserver(measure);
  observer.observe(list);
  reduced.addEventListener('change', measure, { signal });
  carousel.addEventListener('scroll', onScroll, { signal });

  carousel.addEventListener('pointerdown', (event) => {
    if (event.pointerType !== 'mouse' || event.button !== 0) return;
    lastX = event.clientX;
    carousel.setPointerCapture(event.pointerId);
    carousel.setAttribute('data-dragging', '');
  }, { signal });

  carousel.addEventListener('pointermove', (event) => {
    if (event.pointerType !== 'mouse' || !carousel.hasPointerCapture(event.pointerId)) return;
    carousel.scrollLeft += lastX - event.clientX;
    lastX = event.clientX;
  }, { signal });

  carousel.addEventListener('lostpointercapture', () => {
    carousel.removeAttribute('data-dragging');
  }, { signal });

  return {
    destroy() {
      controller.abort();
      observer.disconnect();
      window.clearTimeout(resumeTimer);
    }
  };
}
