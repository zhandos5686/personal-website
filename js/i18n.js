/*
 * i18n.js — switches the site between Kazakh, Russian and English.
 *
 * How it works (see docs/03-design.md, decision D-01):
 *  - English text is written directly in the HTML, so the site works without JavaScript.
 *  - Every translatable element has data-i18n="key" (text) or
 *    data-i18n-attr="attr:key;attr2:key2" (attributes such as alt or aria-label).
 *  - Kazakh and Russian texts are in i18n/kk.js and i18n/ru.js (window.I18N.kk / .ru).
 *  - Texts are always inserted with textContent / setAttribute, never as HTML.
 */
(function () {
  'use strict';

  var SUPPORTED = ['kk', 'ru', 'en'];
  var STORAGE_KEY = 'lang';
  var dictionaries = window.I18N || {};
  var current = 'en';

  function isSupported(lang) {
    return SUPPORTED.indexOf(lang) !== -1;
  }

  // localStorage can throw in private mode or when storage is blocked.
  function readStoredLang() {
    try { return localStorage.getItem(STORAGE_KEY); } catch (e) { return null; }
  }
  function storeLang(lang) {
    try { localStorage.setItem(STORAGE_KEY, lang); } catch (e) { /* ignore */ }
  }

  // Order: ?lang= in the URL, saved choice, browser language, English.
  function detectLang() {
    var fromUrl = new URLSearchParams(window.location.search).get('lang');
    if (isSupported(fromUrl)) return fromUrl;

    var stored = readStoredLang();
    if (isSupported(stored)) return stored;

    var browserLangs = navigator.languages || [navigator.language || ''];
    for (var i = 0; i < browserLangs.length; i++) {
      var code = String(browserLangs[i]).toLowerCase().slice(0, 2);
      if (code === 'kk' || code === 'ru') return code;
    }
    return 'en';
  }

  function parseAttrList(el) {
    return el.getAttribute('data-i18n-attr').split(';').map(function (pair) {
      var i = pair.indexOf(':');
      return { attr: pair.slice(0, i).trim(), key: pair.slice(i + 1).trim() };
    }).filter(function (p) { return p.attr && p.key; });
  }

  // Builds the English dictionary from the page, so English is written only once.
  function collectEnglish() {
    var en = {};
    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      var key = el.getAttribute('data-i18n');
      if (!(key in en)) en[key] = el.textContent.replace(/\s+/g, ' ').trim();
    });
    document.querySelectorAll('[data-i18n-attr]').forEach(function (el) {
      parseAttrList(el).forEach(function (p) {
        if (!(p.key in en)) en[p.key] = el.getAttribute(p.attr) || '';
      });
    });
    return en;
  }

  function translate(key) {
    var dict = dictionaries[current] || {};
    if (Object.prototype.hasOwnProperty.call(dict, key)) return dict[key];
    var en = dictionaries.en || {};
    return Object.prototype.hasOwnProperty.call(en, key) ? en[key] : key;
  }

  // Keeps the chosen language when the visitor follows an internal link.
  function updateInternalLinks(lang) {
    document.querySelectorAll('a[href]').forEach(function (a) {
      var href = a.getAttribute('href');
      if (!href || /^(mailto:|tel:|#)/i.test(href)) return;
      var url;
      try { url = new URL(href, window.location.href); } catch (e) { return; }
      if (url.origin !== window.location.origin || !/(\.html|\/)$/.test(url.pathname)) return;
      url.searchParams.set('lang', lang);
      a.setAttribute('href', url.href);
    });
  }

  function updateAddressBar(lang) {
    try {
      var url = new URL(window.location.href);
      url.searchParams.set('lang', lang);
      window.history.replaceState(null, '', url.href);
    } catch (e) { /* file:// in some browsers — not critical */ }
  }

  function applyLang(lang) {
    if (!isSupported(lang) || !dictionaries[lang]) lang = 'en';
    current = lang;
    var missing = [];

    document.querySelectorAll('[data-i18n]').forEach(function (el) {
      var key = el.getAttribute('data-i18n');
      if (!Object.prototype.hasOwnProperty.call(dictionaries[lang], key)) missing.push(key);
      el.textContent = translate(key);
    });
    document.querySelectorAll('[data-i18n-attr]').forEach(function (el) {
      parseAttrList(el).forEach(function (p) {
        if (!Object.prototype.hasOwnProperty.call(dictionaries[lang], p.key)) missing.push(p.key);
        el.setAttribute(p.attr, translate(p.key));
      });
    });

    document.documentElement.lang = lang;
    document.querySelectorAll('.lang-switch [data-lang]').forEach(function (btn) {
      btn.setAttribute('aria-pressed', String(btn.getAttribute('data-lang') === lang));
    });
    updateInternalLinks(lang);

    if (missing.length) console.warn('[i18n] missing "' + lang + '" translations:', missing);
    document.dispatchEvent(new CustomEvent('langchange', { detail: { lang: lang } }));
  }

  function init() {
    dictionaries.en = collectEnglish();
    applyLang(detectLang());

    document.querySelectorAll('.lang-switch [data-lang]').forEach(function (btn) {
      btn.addEventListener('click', function () {
        var lang = btn.getAttribute('data-lang');
        storeLang(lang);
        applyLang(lang);
        updateAddressBar(lang);
      });
    });
  }

  // Small public API used by contact-form.js.
  window.i18n = {
    t: translate,
    lang: function () { return current; }
  };

  init();
})();
