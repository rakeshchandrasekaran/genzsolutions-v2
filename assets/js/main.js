(() => {
  const EMAILS = { sales: 'sales@genzsolutions.com', info: 'info@genzsolutions.com' };

  const header = document.querySelector('.site-header');
  const onScroll = () => header && header.classList.toggle('scrolled', window.scrollY > 10);
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  const toggle = document.querySelector('.nav-toggle');
  const nav = document.getElementById('nav');
  if (toggle && nav) {
    toggle.addEventListener('click', () => {
      const open = nav.classList.toggle('open');
      toggle.setAttribute('aria-expanded', String(open));
      toggle.setAttribute('aria-label', open ? 'Close menu' : 'Open menu');
    });
  }

  // Prefill the contact form from the home page quick enquiry (?make=&part=&qty=)
  const params = new URLSearchParams(location.search);
  document.querySelectorAll('form.js-enquiry').forEach(form => {
    ['make', 'part', 'qty', 'category'].forEach(k => {
      const v = params.get(k);
      if (v && form.elements[k] && form.elements[k].type !== 'hidden') form.elements[k].value = v;
    });
  });

  const endpoint = document.body.dataset.formEndpoint || '';
  const val = (f, k) => (f.elements[k] && f.elements[k].value ? f.elements[k].value.trim() : '');

  document.querySelectorAll('form.js-enquiry').forEach(form => {
    const err = form.querySelector('.form-error');
    const fb = form.querySelector('.form-fallback');

    form.addEventListener('submit', async e => {
      e.preventDefault();
      const missing = [];
      form.querySelectorAll('[required]').forEach(el => {
        const ok = el.type === 'checkbox' ? el.checked : el.value.trim() !== '';
        if (!ok) missing.push(el.name === 'consent' ? 'your consent' : (el.closest('label')?.firstChild?.textContent || el.name).trim().toLowerCase());
      });
      const email = val(form, 'email');
      if (email && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) missing.push('a valid email');
      if (missing.length) { err.textContent = 'Please provide: ' + missing.join(', ') + '.'; err.hidden = false; return; }
      err.hidden = true;

      const type = form.dataset.to === 'type' ? val(form, 'type') : form.dataset.to;
      const to = EMAILS[type] || EMAILS.sales;
      const category = val(form, 'category');
      const subject = (form.dataset.subject || ((type === 'info' ? 'General enquiry' : 'Quotation request') + (category ? ' - ' + category : ''))) + ' - ' + val(form, 'name');
      const lines = [['Name', 'name'], ['Company / vessel', 'company'], ['Email', 'email'], ['Phone', 'phone'], ['Category', 'category'], ['Make / brand', 'make'], ['Part number / model', 'part'], ['Quantity', 'qty']]
        .filter(([, k]) => val(form, k)).map(([l, k]) => l + ': ' + val(form, k));
      const body = lines.join('\n') + (val(form, 'message') ? '\n\n' + val(form, 'message') : '');

      if (endpoint) {
        const btn = form.querySelector('button[type=submit]');
        btn.disabled = true;
        try {
          const data = new FormData(form);
          data.append('to', to);
          data.append('subject', subject);
          const res = await fetch(endpoint, { method: 'POST', body: data, headers: { Accept: 'application/json' } });
          if (!res.ok) throw new Error(res.status);
          form.innerHTML = '<div class="form-success"><h2>Thank you</h2><p>Your enquiry has been sent. Our team will reply by email, usually within one business day.</p></div>';
          return;
        } catch (_) {
          err.textContent = 'Sorry, the enquiry could not be sent. Please use one of the options below.';
          err.hidden = false;
          btn.disabled = false;
        }
      } else {
        location.href = 'mailto:' + to + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
      }

      if (fb) {
        const q = s => encodeURIComponent(s);
        fb.querySelector('.js-gmail').href = `https://mail.google.com/mail/?view=cm&fs=1&to=${q(to)}&su=${q(subject)}&body=${q(body)}`;
        fb.querySelector('.js-outlook').href = `https://outlook.live.com/mail/0/deeplink/compose?to=${q(to)}&subject=${q(subject)}&body=${q(body)}`;
        const toLink = fb.querySelector('.js-to');
        toLink.textContent = to; toLink.href = 'mailto:' + to;
        const copy = fb.querySelector('.js-copy');
        copy.onclick = async () => {
          try { await navigator.clipboard.writeText('To: ' + to + '\nSubject: ' + subject + '\n\n' + body); copy.textContent = 'Copied'; }
          catch (_) { copy.textContent = 'Copy not available'; }
        };
        fb.hidden = false;
      }
    });
  });
})();
