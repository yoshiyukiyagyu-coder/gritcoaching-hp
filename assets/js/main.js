document.addEventListener('DOMContentLoaded', () => {
  initHeader();
  initCarousel();
  initScrollFade();
});

function initHeader() {
  const header = document.getElementById('site-header');
  const menuBtn = header.querySelector('.header-menu-btn');
  const nav = header.querySelector('.header-nav');

  // スクロールのたびにクラスを付け外しせず、状態が変わったときだけ切り替える
  let isScrolled = null;
  let headerTicking = false;
  const updateHeader = () => {
    const next = window.scrollY > 50;
    if (next !== isScrolled) {
      isScrolled = next;
      header.classList.toggle('scrolled', next);
    }
    headerTicking = false;
  };
  updateHeader();
  window.addEventListener('scroll', () => {
    if (!headerTicking) {
      headerTicking = true;
      requestAnimationFrame(updateHeader);
    }
  }, { passive: true });

  // スマホのメニュー：開閉・ボタンの表示（≡ / ×）・後ろのページのスクロール止めをまとめて切り替える
  const setMenu = (open) => {
    nav.classList.toggle('open', open);
    menuBtn.setAttribute('aria-expanded', String(open));
    menuBtn.setAttribute('aria-label', open ? 'メニューを閉じる' : 'メニューを開く');
    document.body.classList.toggle('menu-open', open);
  };

  menuBtn.addEventListener('click', () => {
    setMenu(!nav.classList.contains('open'));
  });

  nav.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', () => setMenu(false));
  });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && nav.classList.contains('open')) {
      setMenu(false);
      menuBtn.focus();
    }
  });

  // 画面を回転・拡大してパソコン幅になったら閉じておく
  window.matchMedia('(min-width: 769px)').addEventListener('change', (e) => {
    if (e.matches) setMenu(false);
  });
}
function initCarousel() {
  const carousel = document.getElementById('voiceCarousel');
  const track = document.getElementById('voiceTrack');
  const dots = document.querySelectorAll('.voice-dot');

  if (!carousel || !track || dots.length === 0) return;

  let currentIndex = 0;
  let startX = 0;

  function goTo(index) {
    currentIndex = Math.max(0, Math.min(index, dots.length - 1));
    if (window.innerWidth <= 768) {
      const cardWidth = carousel.offsetWidth;
      track.style.transform = `translateX(-${currentIndex * cardWidth}px)`;
    }
    dots.forEach((dot, i) => dot.classList.toggle('active', i === currentIndex));
  }

  dots.forEach(dot => {
    dot.addEventListener('click', () => goTo(parseInt(dot.dataset.index)));
  });

  track.addEventListener('touchstart', e => {
    startX = e.touches[0].clientX;
  }, { passive: true });

  track.addEventListener('touchend', e => {
    const diff = startX - e.changedTouches[0].clientX;
    if (Math.abs(diff) > 50) goTo(currentIndex + (diff > 0 ? 1 : -1));
  });

  window.addEventListener('resize', () => {
    if (window.innerWidth > 768) {
      track.style.transform = '';
      currentIndex = 0;
      dots.forEach((dot, i) => dot.classList.toggle('active', i === 0));
    }
  });
}
function initScrollFade() {
  const hero = document.querySelector('.hero');
  const heroBg = document.querySelector('.hero-bg');
  const heroContent = document.querySelector('.hero-content');

  if (!hero || !heroBg || !heroContent) return;
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  // スマホ（LINEなどのアプリ内ブラウザを含む）では、スクロールに合わせて
  // 背景を動かすとカクつくので、演出を止めて普通にスクロールさせる
  if (window.matchMedia('(hover: none), (pointer: coarse), (max-width: 768px)').matches) {
    heroBg.style.willChange = 'auto';
    return;
  }

  let heroHeight = hero.offsetHeight;
  let ticking = false;

  // スクロールごとに計算せず、描画のタイミングに合わせて1回だけ動かす
  function update() {
    const scrollY = window.scrollY;
    if (scrollY < heroHeight) {
      heroBg.style.transform = `translate3d(0, ${scrollY * 0.3}px, 0) scale(1.05)`;
      heroContent.style.opacity = Math.max(0, 1 - (scrollY / heroHeight) * 1.5);
    }
    ticking = false;
  }

  window.addEventListener('scroll', () => {
    if (!ticking) {
      ticking = true;
      requestAnimationFrame(update);
    }
  }, { passive: true });

  window.addEventListener('resize', () => {
    heroHeight = hero.offsetHeight;
  });
}
