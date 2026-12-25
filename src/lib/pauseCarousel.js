/** @param {HTMLElement} carousel */
export function pauseCarousel(carousel) {
  /** @param {PointerEvent} event */
  function handlePress(event) {
    if (!event.isPrimary) return;

    if (event.pointerType === 'touch' && event.target instanceof Node && carousel.contains(event.target)) {
      carousel.toggleAttribute('data-paused');
    } else {
      resume();
    }
  }

  function resume() {
    carousel.removeAttribute('data-paused');
  }

  document.addEventListener('pointerdown', handlePress);
  carousel.addEventListener('pointercancel', resume);

  return {
    destroy() {
      document.removeEventListener('pointerdown', handlePress);
      carousel.removeEventListener('pointercancel', resume);
    }
  };
}
