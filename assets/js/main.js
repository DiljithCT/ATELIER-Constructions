(() => {
  const reducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  const photos = document.querySelectorAll('main img:not(.home-hero__image)');

  if (!reducedMotion && 'IntersectionObserver' in window) {
    const imageObserver = new IntersectionObserver((entries, observer) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add('is-in-view');
        observer.unobserve(entry.target);
      });
    }, { rootMargin: '0px 0px -6% 0px', threshold: 0.12 });

    photos.forEach((image) => {
      const frame = image.parentElement;
      if (!frame) return;
      frame.classList.add('image-reveal-frame');
      imageObserver.observe(frame);
    });
  }

  const intro = document.querySelector('.site-intro');
  if (!intro || reducedMotion) return;

  const atelier = intro.querySelector('.site-intro__atelier');
  if (atelier) {
    const letters = atelier.textContent.trim();
    atelier.replaceChildren(...Array.from(letters, (letter, index) => {
      const span = document.createElement('span');
      span.textContent = letter;
      span.style.setProperty('--letter-delay', `${70 + index * 38}ms`);
      return span;
    }));
  }

  const sessionKey = 'atelier-construct-intro-seen';

  try {
    if (window.sessionStorage.getItem(sessionKey)) return;
    window.sessionStorage.setItem(sessionKey, 'true');
  } catch {
    // If session storage is unavailable, skip the intro so the page stays immediate.
    return;
  }

  const revealDelay = 1150;
  const transitionFallback = 900;

  intro.hidden = false;

  window.setTimeout(() => {
    intro.classList.add('is-leaving');

    const finishIntro = () => {
      intro.hidden = true;
      intro.remove();
    };

    intro.addEventListener('transitionend', finishIntro, { once: true });
    window.setTimeout(finishIntro, transitionFallback);
  }, revealDelay);
})();
