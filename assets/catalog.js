(() => {
  'use strict';

  const arabic = document.documentElement.lang === 'ar';
  const normalize = value => value.normalize('NFKC').toLocaleLowerCase()
    .replace(/[أإآٱ]/g, 'ا').replace(/ى/g, 'ي').replace(/[\u064b-\u065f\u0670\u0640]/g, '')
    .trim().replace(/\s+/g, ' ');
  const copySelector = '[data-catalog-copy-code], [data-catalog-copy-link]';
  const input = document.querySelector('[data-catalog-search]');

  if (input) {
    const form = input.closest('[data-catalog-home]');
    const next = document.querySelector('[data-catalog-next]');
    const localeLink = document.querySelector('[data-catalog-language]');
    const status = document.querySelector('[data-catalog-status]');
    const originalNext = next?.textContent;
    const localePath = localeLink?.getAttribute('href');
    const groups = [...document.querySelectorAll('section.cat, section.codes-hub')].map(element => ({
      element, label: element.querySelector('.cnt')
    }));
    const selector = form ? '.hstore' : 'table.codes tbody tr, section.codes-hub .code-row';
    const rows = [...document.querySelectorAll(selector)].map(element => {
      // Search by store/category and exact code text, not terms from footnotes or disclaimers.
      const references = [...element.querySelectorAll('[data-catalog-copy-code]')]
        .map(button => button.getAttribute('data-catalog-copy-code'));
      const label = element.dataset.s || element.querySelector('.hstore-name, .code-row-main strong')?.textContent || '';
      const route = form ? element.querySelector('.hstore-name')?.getAttribute('href') : '';
      const aliases = route && /^\/[a-z0-9-]+\/$/.test(route) ? route.slice(1,-1).replace(/-/g, ' ') : '';
      return {element, terms: normalize([label, aliases, element.dataset.t, ...references].join(' '))};
    });
    const plural = new Intl.PluralRules('ar');
    const numbers = new Intl.NumberFormat('ar');
    function countText(count) {
      if (!count) return arabic ? 'لا توجد نتائج مطابقة.' : 'No matching stores or codes.';
      if (!arabic) return `${count} ${count === 1 ? 'result' : 'results'}`;
      const number = numbers.format(count);
      return ({one:'نتيجة واحدة',two:'نتيجتان',few:`${number} نتائج`})[plural.select(count)] || `${number} نتيجة`;
    }
    function withQuery(path, value) {
      const params = new URLSearchParams();
      if (value) params.set('q', value);
      return value ? `${path}?${params}` : path;
    }
    function filter() {
      const raw = input.value.trim();
      const query = normalize(raw);
      const pieces = query.split(' ').filter(Boolean);
      let count = 0;
      rows.forEach(({element, terms}) => {
        const match = pieces.every(piece => terms.includes(piece));
        element.hidden = !match;
        if (match) count += 1;
      });
      groups.forEach(({element, label}) => {
        const visible = element.querySelectorAll('tbody tr:not([hidden]), .code-row:not([hidden])').length;
        element.hidden = visible === 0;
        if (label) label.textContent = `(${visible})`;
      });
      status.textContent = query ? countText(count) : '';
      if (next) {
        next.href = withQuery(form.getAttribute('action'), raw);
        next.textContent = query ? 'تابع البحث في دليل المتاجر الكامل' : originalNext;
      }
      if (localeLink) localeLink.href = withQuery(localePath, raw);
    }
    document.querySelectorAll('.tag[data-tag]').forEach(tag => tag.addEventListener('click', () => {
      input.value = tag.dataset.tag;
      filter();
    }));
    input.addEventListener('input', filter);
    if (!form) input.value = new URLSearchParams(location.search).get('q') ?? '';
    filter();
  }

  const live = document.createElement('p');
  live.className = 'sr-only';
  live.setAttribute('role', 'status');
  document.body.append(live);
  let latest = 0;
  let feedback;
  let timer;

  async function writeClipboard(text, control) {
    if (navigator.clipboard?.writeText && window.isSecureContext) {
      try {
        await navigator.clipboard.writeText(text);
        return true;
      } catch {
        // Older in-app browsers may still support the fallback.
      }
    }
    const field = document.createElement('textarea');
    field.value = text;
    field.readOnly = true;
    field.style.cssText = 'position:fixed;inset:0 auto auto 0;opacity:0;pointer-events:none';
    document.body.append(field);
    field.select();
    let copied = false;
    try { copied = document.execCommand('copy'); } catch { /* offer manual copy */ }
    field.remove();
    if (document.activeElement === document.body) control.focus({preventScroll: true});
    return copied;
  }

  async function copy(control) {
    const attempt = ++latest;
    const link = control.getAttribute('data-catalog-copy-link');
    const text = link ?? control.getAttribute('data-catalog-copy-code');
    const ok = await writeClipboard(text, control);
    if (attempt !== latest) return;
    clearTimeout(timer);
    feedback?.remove();
    feedback = document.createElement('span');
    feedback.className = 'catalog-copy-feedback';
    const message = ok
      ? arabic ? (link ? 'تم نسخ الرابط' : 'تم نسخ الرمز') : (link ? 'Link copied' : 'Code copied')
      : arabic ? 'تعذّر النسخ. انسخ يدويًا:' : 'Could not copy. Copy manually:';
    feedback.textContent = message;
    if (!ok) {
      feedback.setAttribute('data-copy-failed', '');
      const manual = document.createElement('input');
      manual.value = text;
      manual.dir = 'ltr';
      manual.readOnly = true;
      manual.setAttribute('aria-label', arabic ? 'القيمة للنسخ اليدوي' : 'Value to copy manually');
      manual.addEventListener('focus', () => manual.select());
      feedback.append(manual);
    }
    control.after(feedback);
    live.textContent = message;
    if (ok) timer = setTimeout(() => { feedback.remove(); live.textContent = ''; }, 2400);
  }

  document.querySelectorAll(copySelector).forEach(control => {
    control.addEventListener('click', () => copy(control));
    if (control.tagName !== 'BUTTON') control.addEventListener('keydown', event => {
      if (event.key === 'Enter' || event.key === ' ') {
        event.preventDefault();
        if (!event.repeat) copy(control);
      }
    });
  });
})();
