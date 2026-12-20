(() => {
  const forms = document.querySelectorAll('#contact-form, #quote-form');

  forms.forEach((form) => {
    const fields = Array.from(form.querySelectorAll('input:not([type="hidden"]), select, textarea'));
    const status = form.querySelector('[role="status"]');

    const getErrorMessage = (field) => {
      const value = field.value.trim();

      if (field.required && !value) {
        const fallbackMessages = {
          'contact-name': 'Please enter your full name.',
          'contact-email': 'Please enter your email address.',
          'contact-subject': 'Please enter a subject.',
          'contact-message': 'Please write a message.'
        };

        return field.dataset.requiredError || fallbackMessages[field.id] || 'Please complete this field.';
      }

      if (field.type === 'email' && value && field.validity.typeMismatch) {
        return field.dataset.typeError || 'Enter a valid email address.';
      }

      if (field.type === 'tel' && value && field.validity.patternMismatch) {
        return field.dataset.patternError || field.title || 'Enter a valid phone number.';
      }

      if (field.validity.tooShort) {
        return field.dataset.minlengthError || `Enter at least ${field.minLength} characters.`;
      }

      if (field.validity.badInput) {
        return field.dataset.typeError || 'Enter a valid value.';
      }

      if (field.type === 'date' && value) {
        const today = new Date();
        const localToday = new Date(today.getTime() - today.getTimezoneOffset() * 60000)
          .toISOString().slice(0, 10);
        if (value < localToday) return 'Choose today or a future date.';
      }

      return '';
    };

    const validateField = (field) => {
      field.value = field.value.trim();
      const error = getErrorMessage(field);
      const errorElement = document.getElementById(`${field.id}-error`);

      field.setAttribute('aria-invalid', String(Boolean(error)));
      if (errorElement) errorElement.textContent = error;

      return !error;
    };

    const clearFormStatus = () => {
      if (!status) return;
      status.textContent = '';
      status.removeAttribute('data-state');
    };

    fields.forEach((field) => {
      field.addEventListener('blur', () => {
        if (field.required || field.value.trim()) validateField(field);
      });

      const handleInput = () => {
        if (field.getAttribute('aria-invalid') === 'true') validateField(field);
        clearFormStatus();
      };

      field.addEventListener('input', handleInput);
      field.addEventListener('change', handleInput);
    });

    form.addEventListener('submit', (event) => {

      let firstInvalidField = null;
      fields.forEach((field) => {
        if (!validateField(field) && !firstInvalidField) firstInvalidField = field;
      });

      if (firstInvalidField) {
        event.preventDefault();
        if (status) {
          status.dataset.state = 'error';
          status.textContent = 'Please review the highlighted fields before continuing.';
        }
        firstInvalidField.focus();
      }
    });
  });
})();
