(() => {
  const dialog = document.createElement('dialog');
  if (!dialog.showModal) return;
  dialog.className = 'enquiry-modal';
  dialog.setAttribute('aria-labelledby', 'enquiry-modal-title');
  dialog.innerHTML = '<button type="button" class="enquiry-close" aria-label="Close enquiry">&times;</button><h2 id="enquiry-modal-title">Send an enquiry</h2><div class="enquiry-body"></div><div class="enquiry-feedback" role="status" aria-live="polite"></div>';
  document.body.append(dialog);
  const body = dialog.querySelector('.enquiry-body');
  const feedback = dialog.querySelector('.enquiry-feedback');
  const toast = document.createElement('div');
  toast.className = 'enquiry-toast';
  toast.setAttribute('role', 'status');
  toast.setAttribute('aria-live', 'polite');
  document.body.append(toast);
  let form, opener, sending = false, loading = false, timer, completed = false, successMessage;
  const notify = (message) => {
    clearTimeout(timer);
    toast.replaceChildren(document.createTextNode(message));
    const close = document.createElement('button');
    close.type = 'button';
    close.textContent = 'Dismiss';
    close.onclick = () => toast.replaceChildren();
    toast.append(close);
    timer = setTimeout(() => toast.replaceChildren(), 10000);
  };
  const close = () => { if (!sending) dialog.close(); };
  dialog.querySelector('.enquiry-close').onclick = close;
  dialog.addEventListener('cancel', (event) => { if (sending) event.preventDefault(); });
  dialog.addEventListener('close', () => {
    document.body.classList.remove('enquiry-open');
    opener?.focus();
    if (successMessage) { notify(successMessage); successMessage = ''; }
  });
  const install = (element) => {
    form = element;
    form.action = '/contact/';
    // Cloning removes the separate page's JavaScript submit listener.
    body.replaceChildren(form);
    const button = form.querySelector('[type="submit"]');
    const setState = (state, label) => {
      button.dataset.state = state;
      button.textContent = label;
      button.disabled = state === 'loading' || state === 'complete';
    };
    setState('idle', 'Submit enquiry');
    form.addEventListener('input', () => {
      if (!sending && !completed) setState('idle', 'Submit enquiry');
    });
    form.addEventListener('submit', async (event) => {
      event.preventDefault();
      if (sending || completed) return;
      feedback.textContent = '';
      form.querySelectorAll('[aria-invalid]').forEach(field => field.setAttribute('aria-invalid', 'false'));
      form.querySelectorAll('.form-field__error').forEach(error => error.textContent = '');
      sending = true;
      setState('loading', 'Sending...');
      feedback.textContent = 'Sending your enquiry...';
      form.setAttribute('aria-busy', 'true');
      try {
        const response = await fetch(form.action, {method: 'POST', body: new FormData(form), headers: {Accept: 'application/json'}});
        if (!response.headers.get('content-type')?.includes('application/json')) throw new Error();
        const result = await response.json();
        if (!response.ok) {
          let first;
          Object.entries(result.errors || {}).forEach(([name, errors]) => {
            const field = form.elements.namedItem(name);
            if (!field) return;
            field.setAttribute('aria-invalid', 'true');
            const error = document.getElementById(field.id + '-error');
            if (error) error.textContent = errors.map(item => item.message).join(' ');
            first ||= field;
          });
          feedback.textContent = result.errors?.__all__?.map(item => item.message).join(' ') || 'Please correct the highlighted fields.';
          setState('error', first ? 'Review and submit' : 'Try again');
          first?.focus();
          return;
        }
        completed = true;
        setState('complete', 'Sent successfully');
        feedback.textContent = result.message;
        successMessage = result.message;
        form.querySelectorAll('input, textarea').forEach(field => field.disabled = true);
      } catch {
        setState('error', 'Try again');
        feedback.textContent = 'We could not confirm your submission. Your details are still here. Please try again when your connection is available.';
      } finally {
        sending = false;
        form.removeAttribute('aria-busy');
      }
    });
  };
  const open = async (trigger) => {
    if (loading) return;
    if (completed) {
      form.reset();
      form.querySelectorAll('input, textarea').forEach(field => field.disabled = false);
      const button = form.querySelector('[type="submit"]');
      button.dataset.state = 'idle';
      button.textContent = 'Submit enquiry';
      button.disabled = false;
      feedback.textContent = '';
      completed = false;
    }
    opener = trigger;
    dialog.showModal();
    document.body.classList.add('enquiry-open');
    if (!form) {
      loading = true;
      feedback.textContent = 'Loading enquiry form…';
      try {
        const response = await fetch('/contact/');
        if (!response.ok) throw new Error();
        const page = new DOMParser().parseFromString(await response.text(), 'text/html');
        const source = page.querySelector('#contact-form');
        if (!source) throw new Error();
        install(document.importNode(source, true));
        feedback.textContent = '';
      } catch {
        feedback.innerHTML = 'Unable to load the form. <a href="/contact/" data-enquiry-fallback>Open the contact page</a>.';
      } finally { loading = false; }
    }
    if (dialog.open) form?.querySelector('input:not([type="hidden"])')?.focus();
  };
  const existing = document.querySelector('#contact-form');
  if (existing) {
    const button = document.createElement('button');
    button.type = 'button';
    button.className = 'button button--primary';
    button.textContent = 'Send an enquiry';
    button.onclick = () => open(button);
    const copy = existing.cloneNode(true);
    existing.replaceWith(button);
    install(copy);
  }
  document.addEventListener('click', (event) => {
    const link = event.target.closest('a[href]');
    if (!link || link.hasAttribute('data-enquiry-fallback') || event.ctrlKey || event.metaKey || event.shiftKey || event.altKey) return;
    const url = new URL(link.href);
    if (url.origin !== location.origin || url.pathname !== '/contact/') return;
    event.preventDefault();
    open(link);
  });
})();
