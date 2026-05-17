/* ── Hamburger ───────────────────────────────────────────────────────────── */
const hamburger = document.getElementById('hamburger');
const navLinks  = document.getElementById('navLinks');
hamburger?.addEventListener('click', () => navLinks.classList.toggle('open'));

/* ── Char counter ────────────────────────────────────────────────────────── */
const textarea  = document.getElementById('mensaje');
const charCount = document.getElementById('charCount');
if (textarea && charCount) {
  const update = () => {
    const n = textarea.value.length;
    charCount.textContent = `${n} / 10 mín.`;
    charCount.style.color = n >= 10 ? 'var(--success)' : 'var(--muted)';
  };
  textarea.addEventListener('input', update);
  update();
}

/* ── Form validation ─────────────────────────────────────────────────────── */
const form = document.getElementById('contactForm');

if (form) {
  const setError = (field, msg) => {
    const g = field.closest('.form-group');
    const s = g.querySelector('.field-error');
    g.classList.add('has-error');
    field.classList.add('invalid');
    if (msg) s.textContent = msg;
  };

  const clearError = (field) => {
    field.closest('.form-group').classList.remove('has-error');
    field.classList.remove('invalid');
  };

  const validate = (field) => {
    const val = field.value.trim();
    if (field.id === 'nombre') {
      if (!val)           { setError(field, 'El nombre es obligatorio.');    return false; }
      if (val.length < 3) { setError(field, 'Mínimo 3 caracteres.');        return false; }
    }
    if (field.id === 'email') {
      if (!val)                                  { setError(field, 'El correo es obligatorio.');    return false; }
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(val)) { setError(field, 'Correo no válido.');        return false; }
    }
    if (field.id === 'modelo') {
      if (!val) { setError(field, 'Selecciona un modelo.');  return false; }
    }
    if (field.id === 'mensaje') {
      if (!val)            { setError(field, 'El mensaje es obligatorio.'); return false; }
      if (val.length < 10) { setError(field, 'Mínimo 10 caracteres.');     return false; }
    }
    clearError(field);
    return true;
  };

  form.querySelectorAll('input, textarea, select').forEach(f => {
    f.addEventListener('blur',  () => validate(f));
    f.addEventListener('input', () => { if (f.classList.contains('invalid')) validate(f); });
  });

  form.addEventListener('submit', e => {
    const fields = [...form.querySelectorAll('input, textarea, select')];
    const ok = fields.map(validate).every(Boolean);
    if (!ok) {
      e.preventDefault();
      form.querySelector('.has-error input, .has-error textarea, .has-error select')?.focus();
    } else {
      const btn = document.getElementById('submitBtn');
      if (btn) { btn.disabled = true; btn.querySelector('span').textContent = 'Enviando…'; }
    }
  });
}
