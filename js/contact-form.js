/*
 * contact-form.js — validates the contact form and opens the visitor's e-mail app.
 * Nothing is sent to the server (see docs/03-design.md, decision D-03).
 */
(function () {
  'use strict';

  // Public contact address, split so that it is not written in the HTML for bots.
  // TODO: set a separate public e-mail (not a personal one). Empty = e-mail disabled.
  var MAIL_USER = '';
  var MAIL_DOMAIN = '';

  var form = document.getElementById('contact-form');
  if (!form) return;

  var statusEl = form.querySelector('.form-status');
  var EMAIL_PATTERN = /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;

  function t(key) {
    return window.i18n ? window.i18n.t(key) : key;
  }

  // Each validator returns a translation key of the error, or null when the value is valid.
  var fields = {
    name: function (v) {
      if (!v) return 'form.err.nameRequired';
      if (v.length < 2 || v.length > 80) return 'form.err.nameLength';
      return null;
    },
    email: function (v) {
      if (!v) return 'form.err.emailRequired';
      if (v.length > 120 || !EMAIL_PATTERN.test(v)) return 'form.err.emailInvalid';
      return null;
    },
    message: function (v) {
      if (!v) return 'form.err.messageRequired';
      // 1000 chars keeps the mailto: link short enough for common e-mail clients
      // (Cyrillic text grows about 6x when URL-encoded).
      if (v.length < 10 || v.length > 1000) return 'form.err.messageLength';
      return null;
    }
  };

  function input(name) { return form.elements[name]; }
  function errorEl(name) { return document.getElementById(input(name).id + '-error'); }

  function showError(name, key) {
    var el = errorEl(name);
    if (key) {
      el.setAttribute('data-key', key);
      el.textContent = t(key);
      input(name).setAttribute('aria-invalid', 'true');
    } else {
      el.removeAttribute('data-key');
      el.textContent = '';
      input(name).removeAttribute('aria-invalid');
    }
  }

  function setStatus(key) {
    if (key) statusEl.setAttribute('data-key', key); else statusEl.removeAttribute('data-key');
    statusEl.textContent = key ? t(key) : '';
  }

  function validate(name) {
    var key = fields[name](input(name).value.trim());
    showError(name, key);
    return !key;
  }

  // Check a field when the visitor leaves it, but only after something was typed.
  Object.keys(fields).forEach(function (name) {
    input(name).addEventListener('blur', function () {
      if (input(name).value) validate(name);
    });
  });

  form.addEventListener('submit', function (event) {
    event.preventDefault();
    var firstInvalid = null;
    Object.keys(fields).forEach(function (name) {
      if (!validate(name) && !firstInvalid) firstInvalid = input(name);
    });
    if (firstInvalid) {
      setStatus('form.status.fix');
      firstInvalid.focus();
      return;
    }
    if (!MAIL_USER || !MAIL_DOMAIN) {
      setStatus('form.status.noEmail');
      return;
    }

    // Line breaks are removed from the name so it cannot break the subject line.
    var name = input('name').value.trim().replace(/[\r\n]+/g, ' ');
    var email = input('email').value.trim();
    var message = input('message').value.trim();
    var subject = t('form.subject') + ': ' + name;
    var body = message + '\n\n— ' + name + ' <' + email + '>';

    window.location.href = 'mailto:' + MAIL_USER + '@' + MAIL_DOMAIN +
      '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(body);
    setStatus('form.status.opening');
  });

  // Re-translate visible messages when the language changes.
  document.addEventListener('langchange', function () {
    form.querySelectorAll('[data-key]').forEach(function (el) {
      el.textContent = t(el.getAttribute('data-key'));
    });
  });
})();
