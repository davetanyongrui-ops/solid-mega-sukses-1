/* ============================================
   Solid Mega Sukses — Shared JavaScript (v2)
   ============================================ */

// Initialize Lucide icons
lucide.createIcons();

// Mobile menu toggle
const menuBtn = document.getElementById('menuBtn');
const mobMenu = document.getElementById('mobMenu');
if (menuBtn && mobMenu) {
  menuBtn.addEventListener('click', () => {
    mobMenu.classList.toggle('open');
    menuBtn.classList.toggle('active');
  });
  mobMenu.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
    mobMenu.classList.remove('open');
    menuBtn.classList.remove('active');
  }));
}

// Scroll-reveal with stagger support
const reveals = document.querySelectorAll('.reveal');
if (reveals.length > 0) {
  const io = new IntersectionObserver((entries) => {
    entries.forEach(e => { if (e.isIntersecting) { e.target.classList.add('visible'); io.unobserve(e.target); } });
  }, { threshold: 0.12, rootMargin: '0px 0px -40px 0px' });
  reveals.forEach(el => io.observe(el));
}

// Navbar box-shadow on scroll
const navbar = document.getElementById('navbar');
if (navbar) {
  window.addEventListener('scroll', () => {
    navbar.style.boxShadow = window.scrollY > 40 ? '0 4px 30px rgba(0,0,0,.25)' : 'none';
  });
}

// Hero parallax effect (works on all pages)
const heroSections = document.querySelectorAll('.hero-bg');
if (heroSections.length > 0) {
  heroSections.forEach(heroBg => {
    window.addEventListener('scroll', () => {
      const parent = heroBg.parentElement;
      const scrollY = window.scrollY;
      const rect = parent.getBoundingClientRect();
      if (rect.bottom > 0) {
        const offset = scrollY * 0.35;
        heroBg.style.backgroundPositionY = -offset + 'px';
      }
    });
  });
}

// Smooth counter animation for stats
function animateCounter(el, target, duration) {
  let start = null;
  function step(timestamp) {
    if (!start) start = timestamp;
    const progress = Math.min((timestamp - start) / duration, 1);
    const eased = 1 - Math.pow(1 - progress, 3);
    el.textContent = Math.floor(eased * target) + (el.dataset.suffix || '');
    if (progress < 1) requestAnimationFrame(step);
  }
  requestAnimationFrame(step);
}

// Contact form submission
const contactForm = document.getElementById('contactForm');
if (contactForm) {
  contactForm.addEventListener('submit', (e) => {
    e.preventDefault();
    document.getElementById('formFields').classList.add('hidden');
    document.getElementById('formSuccess').classList.remove('hidden');
    lucide.createIcons();
  });
}

const statNumbers = document.querySelectorAll('.gold-text.font-heading');
if (statNumbers.length > 0) {
  const statsIO = new IntersectionObserver((entries) => {
    entries.forEach(e => {
      if (e.isIntersecting) {
        const el = e.target;
        const val = parseInt(el.dataset.value);
        if (!isNaN(val) && !el.dataset.animated) {
          el.dataset.suffix = el.textContent.replace(/[0-9]/g, '');
          animateCounter(el, val, 1500);
          el.dataset.animated = 'true';
        }
        statsIO.unobserve(el);
      }
    });
  }, { threshold: 0.5 });
  statNumbers.forEach(el => statsIO.observe(el));
}

// FAQ accordion
const faqToggles = document.querySelectorAll('.faq-toggle');
faqToggles.forEach(btn => {
  btn.addEventListener('click', () => {
    const item = btn.closest('.faq-item');
    const answer = item.querySelector('.faq-answer');
    const icon = btn.querySelector('svg');
    const isOpen = btn.getAttribute('aria-expanded') === 'true';

    faqToggles.forEach(b => {
      b.closest('.faq-item').querySelector('.faq-answer').style.maxHeight = '0';
      b.setAttribute('aria-expanded', 'false');
      b.querySelector('svg')?.classList.remove('rotate-180');
    });

    if (!isOpen) {
      answer.style.maxHeight = answer.scrollHeight + 'px';
      btn.setAttribute('aria-expanded', 'true');
      icon?.classList.add('rotate-180');
    }
  });
});

/* ============================================
   Language Switcher
   ============================================ */
(function() {
  let currentLang = 'en';
  try {
    currentLang = localStorage.getItem('lang') || 'en';
  } catch (err) {
    console.warn('localStorage not accessible', err);
  }

  function translatePage(lang) {
    const dict = translations[lang] || translations.en;
    document.documentElement.lang = lang === 'id' ? 'id' : 'en';

    document.querySelectorAll('[data-i18n]').forEach(el => {
      const key = el.dataset.i18n;
      const text = dict[key];
      if (text == null) return;

      if (el.tagName === 'INPUT' || el.tagName === 'TEXTAREA') {
        el.placeholder = text;
      } else if (el.tagName === 'OPTION') {
        el.textContent = text;
      } else if (text.includes('<')) {
        el.innerHTML = text;
      } else {
        el.textContent = text;
      }
    });

    if (window.lucide && window.lucide.createIcons) {
      lucide.createIcons();
    }

    // Update button visual text
    document.querySelectorAll('.lang-btn .lang-text').forEach(el => {
      el.textContent = lang === 'en' ? 'ID' : 'EN';
    });
  }

  translatePage(currentLang);

  document.addEventListener('click', e => {
    const btn = e.target.closest('.lang-btn');
    if (btn) {
      e.preventDefault();
      
      // Determine what language to switch to
      const nextLang = currentLang === 'en' ? 'id' : 'en';
      currentLang = nextLang;
      
      try { localStorage.setItem('lang', nextLang); } catch(err){}
      translatePage(nextLang);
    }
  });
})();
