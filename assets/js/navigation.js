(() => {
  const themeButton = document.querySelector('[data-theme-toggle]');
  const themeColor = document.querySelector('meta[name="theme-color"]');
  const updateThemeButton = (theme) => {
    if (!themeButton) return;
    const isDark = theme === 'dark';
    themeButton.setAttribute('aria-pressed', String(isDark));
    themeButton.setAttribute('aria-label', isDark ? 'Switch to light mode' : 'Switch to dark mode');
    themeButton.title = isDark ? 'Switch to light mode' : 'Switch to dark mode';
  };

  const activeTheme = document.documentElement.dataset.theme === 'dark' ? 'dark' : 'light';
  updateThemeButton(activeTheme);
  if (themeButton) {
    themeButton.addEventListener('click', () => {
      const nextTheme = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
      if (nextTheme === 'dark') document.documentElement.dataset.theme = 'dark';
      else delete document.documentElement.dataset.theme;
      if (themeColor) themeColor.content = nextTheme === 'dark' ? '#171715' : '#f5f1e9';
      updateThemeButton(nextTheme);
      try {
        localStorage.setItem('atelier-construct-theme', nextTheme);
      } catch {
        // The selected theme remains active for this page if storage is unavailable.
      }
    });
  }

  const menuButton = document.querySelector('.site-header__menu-toggle');
  const navigation = document.querySelector('#site-navigation');

  if (!menuButton || !navigation) return;

  document.body.classList.add('has-js');

  const setMenuOpen = (isOpen) => {
    menuButton.setAttribute('aria-expanded', String(isOpen));
    menuButton.setAttribute('aria-label', isOpen ? 'Close navigation' : 'Open navigation');
    navigation.dataset.open = String(isOpen);
  };

  menuButton.addEventListener('click', () => {
    const isOpen = menuButton.getAttribute('aria-expanded') === 'true';
    setMenuOpen(!isOpen);
  });

  navigation.addEventListener('click', (event) => {
    if (event.target.closest('a')) setMenuOpen(false);
  });

  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && menuButton.getAttribute('aria-expanded') === 'true') {
      setMenuOpen(false);
      menuButton.focus();
    }
  });

  document.addEventListener('pointerdown', (event) => {
    const isOpen = menuButton.getAttribute('aria-expanded') === 'true';
    if (isOpen && !navigation.contains(event.target) && !menuButton.contains(event.target)) {
      setMenuOpen(false);
    }
  });

  window.matchMedia('(min-width: 768px)').addEventListener('change', (event) => {
    if (event.matches) setMenuOpen(false);
  });

  const year = document.querySelector('#current-year');
  if (year) year.textContent = String(new Date().getFullYear());
})();
