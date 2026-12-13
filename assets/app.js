/* ==========================================================================
   MODU AI HUB (by AIO2O) — WebGL PBR 3D Matrix + Salesforce Motion + Finder/ROI Engine
   ========================================================================== */
(() => {
  'use strict';

  const THEME_KEY = 'modu_ai_theme';
  const root = document.documentElement;

  function applyTheme(t) {
    if (t === 'light') root.setAttribute('data-theme', 'light');
    else root.removeAttribute('data-theme');
    try { localStorage.setItem(THEME_KEY, t); } catch (_) {}
  }
  try { if (localStorage.getItem(THEME_KEY) === 'light') root.setAttribute('data-theme', 'light'); } catch (_) {}

  document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('[data-theme-toggle]').forEach((btn) => {
      btn.addEventListener('click', () => {
        applyTheme(root.getAttribute('data-theme') === 'light' ? 'dark' : 'light');
      });
    });

    initScrollUI();
    initMegaMenu();
    initMobileDrawer();
    initReveal();
    initCountUps();
    initModuMatrix();
    initModuFinder();
    initWorkbench();
    initSalesforceStack();
    initNegoCanvas();
    initAcousticCanvas();
    initModuTools();
    initStoriesCarousel();
    initFilterSearch();
    initConsultForm();
    initConcierge();
  });

  /* ---------- 1. Scroll Progress & Fold-Safe FAB ---------- */
  function initScrollUI() {
    const bar = document.querySelector('.scroll-progress');
    const header = document.querySelector('.site-header');
    const fab = document.getElementById('ai-fab');
    const isHome = document.body.dataset.page === 'home';
    let ticking = false;
    function update() {
      ticking = false;
      const y = window.scrollY || 0;
      const h = Math.max(1, document.documentElement.scrollHeight - window.innerHeight);
      if (bar) bar.style.width = Math.min(100, (y / h) * 100) + '%';
      if (header) header.classList.toggle('is-scrolled', y > 16);
      if (fab && isHome) fab.classList.toggle('is-hidden-fold', y < window.innerHeight * 0.65);
    }
    window.addEventListener('scroll', () => { if (!ticking) { ticking = true; requestAnimationFrame(update); } }, { passive: true });
    update();
  }

  /* ---------- 2. 2-Column Enterprise Mega-Menu ---------- */
  function initMegaMenu() {
    const triggers = document.querySelectorAll('[data-mega-trigger]');
    const panels = document.querySelectorAll('[data-mega-panel]');
    const backdrop = document.getElementById('mega-backdrop');
    if (!triggers.length || !panels.length) return;
    let active = null;

    function closeAll() {
      active = null;
      triggers.forEach((t) => { t.setAttribute('aria-expanded', 'false'); t.closest('.nav-item')?.classList.remove('is-open'); });
      panels.forEach((p) => p.classList.remove('is-open'));
      backdrop?.classList.remove('is-open');
    }
    function open(id) {
      if (active === id) { closeAll(); return; }
      closeAll();
      const p = document.querySelector(`[data-mega-panel="${id}"]`);
      const t = document.querySelector(`[data-mega-trigger="${id}"]`);
      if (!p || !t) return;
      active = id;
      t.setAttribute('aria-expanded', 'true');
      t.closest('.nav-item')?.classList.add('is-open');
      p.classList.add('is-open');
      backdrop?.classList.add('is-open');
    }
    triggers.forEach((btn) => btn.addEventListener('click', (e) => { e.preventDefault(); open(btn.dataset.megaTrigger); }));
    backdrop?.addEventListener('click', closeAll);
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') closeAll(); });

    panels.forEach((panel) => {
      const items = panel.querySelectorAll('[data-mega-preview]');
      const badge = panel.querySelector('[data-mp-badge]');
      const title = panel.querySelector('[data-mp-title]');
      const desc = panel.querySelector('[data-mp-desc]');
      const statVal = panel.querySelector('[data-mp-stat-val]');
      const statLabel = panel.querySelector('[data-mp-stat-label]');
      const img = panel.querySelector('[data-mp-img]');
      const cta = panel.querySelector('[data-mp-cta]');
      items.forEach((item) => {
        item.addEventListener('mouseenter', () => {
          items.forEach((x) => x.classList.remove('is-active'));
          item.classList.add('is-active');
          if (badge && item.dataset.badge) badge.textContent = item.dataset.badge;
          if (title && item.dataset.title) title.textContent = item.dataset.title;
          if (desc && item.dataset.desc) desc.textContent = item.dataset.desc;
          if (statVal && item.dataset.statVal) statVal.textContent = item.dataset.statVal;
          if (statLabel && item.dataset.statLabel) statLabel.textContent = item.dataset.statLabel;
          if (img && item.dataset.img) { img.src = item.dataset.img; img.alt = item.dataset.title || ''; }
          if (cta && item.getAttribute('href')) cta.setAttribute('href', item.getAttribute('href'));
        });
      });
    });
  }

  /* ---------- 3. Mobile Drawer ---------- */
  function initMobileDrawer() {
    const toggle = document.getElementById('mobile-toggle');
    const drawer = document.getElementById('mobile-drawer');
    if (!toggle || !drawer) return;
    toggle.addEventListener('click', () => {
      const open = drawer.classList.toggle('is-open');
      toggle.setAttribute('aria-expanded', String(open));
      document.body.style.overflow = open ? 'hidden' : '';
    });
    drawer.querySelectorAll('a').forEach((a) => a.addEventListener('click', () => {
      drawer.classList.remove('is-open');
      toggle.setAttribute('aria-expanded', 'false');
      document.body.style.overflow = '';
    }));
  }

  /* ---------- 4. Scroll Reveals & Count-Ups ---------- */
  function initReveal() {
    const els = document.querySelectorAll('[data-reveal]');
    if (!els.length) return;
    if (!('IntersectionObserver' in window)) { els.forEach((e) => e.classList.add('is-visible')); return; }
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add('is-visible'); io.unobserve(en.target); } });
    }, { threshold: 0.1, rootMargin: '0px 0px -30px 0px' });
    els.forEach((e) => io.observe(e));
  }

  function initCountUps() {
    const els = document.querySelectorAll('[data-count]');
    if (!els.length || !('IntersectionObserver' in window)) return;
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (!en.isIntersecting) return;
        const el = en.target; io.unobserve(el);
        const target = parseFloat(el.dataset.count);
        const dec = parseInt(el.dataset.decimals || '0', 10);
        const pre = el.dataset.prefix || '', suf = el.dataset.suffix || '';
        const t0 = performance.now();
        function step(now) {
          const p = Math.min(1, (now - t0) / 1000);
          const v = target * (1 - Math.pow(1 - p, 3));
          el.textContent = pre + (dec > 0 ? v.toFixed(dec) : Math.round(v).toLocaleString('ko-KR')) + suf;
          if (p < 1) requestAnimationFrame(step);
        }
        requestAnimationFrame(step);
      });
    }, { threshold: 0.35 });
    els.forEach((e) => io.observe(e));
  }

  /* ---------- 5. WebGL PBR Core + 24-Link Interactive 3D 「모두의 AI」 Ecosystem Matrix ---------- */
  function initModuMatrix() {
    const hero = document.getElementById('hero-matrix');
    const glCanvas = document.getElementById('core-webgl');
    const edgeCanvas = document.getElementById('matrix-edges');
    const nodeLayer = document.getElementById('matrix-nodes');
    if (!hero || !glCanvas || !edgeCanvas || !nodeLayer) return;

    const ectx = edgeCanvas.getContext('2d');

    const NODES = [
      // RING 1 (r=0.38): 「모두의 AI」 3대 국민 서비스 (2026.12.15 정식 출시)
      { id: 'nat-adot', ring: 1, ang: -1.15, type: 'national', group: 'national', parent: 'SK텔레콤 · 모두의 AI', label: '에이닷올', subTag: 'SKT', title: 'SKT 에이닷올 (A.all) — 전화·문자 앱리스 AI', meta: '앱 설치 없이 전화·문자 이용 · 식당 대신 걸기 · 정부24 증명서 발급', href: '/guide/adot-all/', img: '/assets/product/ado2-app-entry-2026-09.webp', links: ['biz-ado2', 'use-call', 'use-gov24', 'use-safety', 'use-geumnam'] },
      { id: 'nat-toktok', ring: 1, ang: 0.95, type: 'national', group: 'national', parent: '카카오 · 모두의 AI', label: '톡톡박사', subTag: '카카오', title: '카카오 톡톡박사 — 카카오톡 복심이 생활 AI', meta: '국민 메신저 카카오톡 내 대화형 검색·할 일 정리·각종 신청 업무 연계', href: '/guide/toktok/', img: '/assets/product/infinith-landing.webp', links: ['biz-infinith', 'biz-ado2', 'use-ktx', 'use-clinic', 'use-tools-aeo'] },
      { id: 'nat-ieum', ring: 1, ang: -2.95, type: 'national', group: 'national', parent: 'KT · 모두의 AI', label: '이음큐브', subTag: 'KT', title: 'KT 이음큐브 — 모바일 + 지니 TV 거실 AI', meta: '스마트폰·IPTV 거실 화면 연동 · 부동산(직방)·쇼핑(무신사) 생활 탐색', href: '/guide/ieum-cube/', img: '/assets/photos/mwc-2026-kt-booth.webp', links: ['biz-ondevice', 'biz-ado2', 'use-tv', 'use-shop', 'use-kt-mwc'] },

      // RING 2 (r=0.64): AIO2O 4대 비즈니스 실행 AI (Real Official SVGs)
      { id: 'biz-negotium', ring: 2, ang: -0.58, type: 'solution', group: 'business', parent: 'AIO2O 비즈니스 AI', label: 'NEGOTIUM', svg: '/assets/products/negotium.svg', title: 'NEGOTIUM · 24시간 B2B 구매 가격 협상', meta: 'KT커머스 연 28,000+건 상용 · 영업이익률 +6.15% · UN ITU 2025 수상', href: '/business/#negotiation', img: '/assets/photos/itu-winner-certificate-2025.webp', links: ['use-ktc', 'use-tools-roi', 'use-voucher'] },
      { id: 'biz-ado2', ring: 2, ang: 1.65, type: 'solution', group: 'business', parent: 'AIO2O 비즈니스 AI', label: 'ADO2.AI', svg: '/assets/products/ado2.svg', title: 'ADO2 · 소상공인 전주기 AI 마케팅 자동화', meta: 'URL 하나로 5분 만에 홍보 영상·노래·멀티채널 배포 · KT 공동개발', href: '/business/#marketing', img: '/assets/product/ado2-content-complete.webp', links: ['nat-adot', 'nat-ieum', 'use-geumnam', 'use-kt-mwc', 'use-voucher', 'use-modoo'] },
      { id: 'biz-infinith', ring: 2, ang: 0.42, type: 'solution', group: 'business', parent: 'AIO2O 비즈니스 AI', label: 'INFINITH', svg: '/assets/products/infinith.svg', title: 'INFINITH · 병의원·기업 AI 검색 전략 플래너', meta: '뷰성형외과 도입 · AI 답변 브랜드 언급 1~2/10 → 9+/10 실측 개선', href: '/business/#clinic', img: '/assets/product/infinith-landing.webp', links: ['nat-toktok', 'use-clinic', 'use-tools-aeo'] },
      { id: 'biz-ondevice', ring: 2, ang: -2.25, type: 'solution', group: 'business', parent: 'AIO2O 비즈니스 AI', label: 'On-Device AI', title: '온디바이스 AI · TV·셋톱박스 초경량 음성 AI', meta: '기가지니 개발 리더십 · 20+년 셋톱박스·SoC 납품 · TV 에코 실시간 제거', href: '/business/#device', img: '/assets/photos/apac-tv-summit-2025.webp', links: ['nat-ieum', 'use-tv', 'use-marusys'] },

      // RING 3 (r=0.95): 17개 실제 활용·지원사업·진단도구·검증사례 실링크
      { id: 'use-call', ring: 3, ang: -1.35, type: 'case', group: 'national', parent: '에이닷올 활용', label: '식당 대신 걸기', title: 'AI가 식당 빈자리·주차를 대신 전화 확인', meta: '에이닷올 앱리스 기능 → 사장님 매장 정보 최신화·홍보 자동화 필수', href: '/guide/adot-all/', img: '/assets/product/ado2-geumnam-stores.webp', links: ['nat-adot', 'biz-ado2'] },
      { id: 'use-gov24', ring: 3, ang: -0.98, type: 'proof', group: 'national', parent: '공공 에이전트', label: '정부24 증명서', title: 'PASS 전자문서지갑 연계 정부24 증명서 발급', meta: '국세 상담·복지 지원금·민원 서류 단계적 확대 (2027 1인 1 AI)', href: '/compare/', img: '/assets/photos/korea-ai-award-2025-11.webp', links: ['nat-adot', 'use-faq'] },
      { id: 'use-ktc', ring: 3, ang: -0.62, type: 'case', group: 'business', parent: 'NEGOTIUM 실증', label: 'KT커머스 연 2.8만건', title: 'KT커머스 통합구매 AI 가격 협상 상용 운영', meta: '연간 28,000+건 자동화 · 대기업 현장 영업이익률 +6.15% 개선', href: '/business/#negotiation', img: '/assets/photos/itu-winner-certificate-2025.webp', links: ['biz-negotium', 'use-tools-roi'] },
      { id: 'use-tools-roi', ring: 3, ang: -0.24, type: 'note', group: 'support', parent: '무료 진단 도구', label: 'AI 도입 ROI 계산기', title: '업종별 AI 도입 절감 효과·이익률 시뮬레이터', meta: '콘텐츠 제작 시간 -90%·비용 -70% / 구매 협상 +5~6% 즉시 시산', href: '/tools/#roi-calc', img: '/assets/photos/photonics-korea-2025-11.webp', links: ['biz-negotium', 'biz-ado2'] },
      { id: 'use-tools-aeo', ring: 3, ang: 0.14, type: 'note', group: 'support', parent: '무료 진단 도구', label: 'AI 추천 준비도 진단', title: '우리 매장·병원이 모두의 AI에 추천될까? 1분 진단', meta: '6개 핵심 항목 체크로 AI 답변 노출 준비도 즉시 채점', href: '/tools/#aeo-check', img: '/assets/product/infinith-landing.webp', links: ['biz-infinith', 'nat-toktok'] },
      { id: 'use-clinic', ring: 3, ang: 0.50, type: 'case', group: 'business', parent: 'INFINITH 실증', label: '뷰성형외과 · 클리닉', title: '의료 클리닉 전용 AI 마케팅 전략 플래너 도입', meta: '뷰성형외과 상용 도입 · AI 검색 가시성 & 다국어 상담 연계', href: '/business/#clinic', img: '/assets/product/infinith-landing.webp', links: ['biz-infinith', 'nat-toktok'] },
      { id: 'use-ktx', ring: 3, ang: 0.86, type: 'proof', group: 'national', parent: '생활 예약', label: 'KTX · 대화형 예약', title: '자연어 대화로 KTX 열차 예매·생활 업무 처리', meta: '모두의 AI 공통 생활 에이전트 핵심 시나리오', href: '/guide/toktok/', img: '/assets/photos/ms-ignite-2025.webp', links: ['nat-toktok', 'use-faq'] },
      { id: 'use-geumnam', ring: 3, ang: 1.22, type: 'case', group: 'business', parent: 'ADO2 실증', label: '금남시장 135점포', title: '서울 성동구 금남시장 135개 점포 ADO2 상생 MOU', meta: '전통시장 소상공인 점포별 홍보 영상 제작·멀티채널 운영 자동화', href: '/business/#marketing', img: '/assets/product/ado2-geumnam-stores.webp', links: ['biz-ado2', 'use-voucher'] },
      { id: 'use-voucher', ring: 3, ang: 1.58, type: 'note', group: 'support', parent: '정부 지원사업', label: 'AI 바우처 우수기업', title: 'NIPA AI바우처 소상공인 분과 우수성과기업', meta: '2027 상반기 AI 바우처 · 혁신 소상공인 AI 활용지원 사전 매칭', href: '/voucher/', img: '/assets/photos/daegu-growth-2025-08.webp', links: ['biz-ado2', 'use-geumnam', 'use-modoo'] },
      { id: 'use-modoo', ring: 3, ang: 1.94, type: 'note', group: 'support', parent: '정부 지원사업', label: '모두의 창업 공급기업', title: '창업진흥원 「모두의 창업 프로젝트」 1기 AI 공급기업', meta: '멀티모달 콘텐츠 자동화 새로세로 · 초기 창업기업 AI 도입 지원', href: '/voucher/', img: '/assets/product/serosero-landing.webp', links: ['biz-ado2', 'use-voucher'] },
      { id: 'use-kt-mwc', ring: 3, ang: 2.30, type: 'case', group: 'business', parent: 'KT 상생 R&D', label: 'KT · MWC 2026', title: 'KT 공동개발 ADO2 · MWC 2026 KT 상생협력관 공개', meta: '중소기업기술혁신개발사업 상생협력형 R&D 성과 글로벌 공개', href: '/business/#marketing', img: '/assets/photos/mwc-2026-kt-booth.webp', links: ['biz-ado2', 'nat-ieum'] },
      { id: 'use-shop', ring: 3, ang: 2.66, type: 'proof', group: 'national', parent: '이음큐브 활용', label: '부동산 · 쇼핑 추천', title: '직방·무신사 등 생활 플랫폼 밀착 AI 추천', meta: 'KT 이음큐브 핵심 연동 분야 · 브랜드 정보 구조화 중요성 확대', href: '/guide/ieum-cube/', img: '/assets/photos/mou-podium-2026-05.webp', links: ['nat-ieum', 'biz-infinith'] },
      { id: 'use-tv', ring: 3, ang: 3.02, type: 'case', group: 'national', parent: '이음큐브 × 온디바이스', label: '지니 TV 거실 AI', title: '스마트폰을 넘어 TV 화면으로 확장되는 거실 AI', meta: 'KT 이음큐브 TV 접근성 × AIO2O 셋톱박스 초경량 음성 AI 기술', href: '/guide/ieum-cube/', img: '/assets/photos/apac-tv-summit-2025.webp', links: ['nat-ieum', 'biz-ondevice'] },
      { id: 'use-marusys', ring: 3, ang: -2.72, type: 'case', group: 'business', parent: '글로벌 미디어 AI', label: '마르시스 · APAC TV', title: '글로벌 방송·Pay-TV 멀티모달 & 온디바이스 AI', meta: '하노이 마르시스 계약 · KT스카이라이프 음성 리모컨·VOD 추천', href: '/business/#device', img: '/assets/photos/marusys-signing-2025-07.webp', links: ['biz-ondevice'] },
      { id: 'use-festival', ring: 3, ang: -2.30, type: 'case', group: 'business', parent: '지자체·축제 AI', label: '무빙포스터 · 축제', title: '정적 행사 포스터를 움직이는 AI 숏폼·음원으로 전환', meta: '해남 공룡대축제 디노사운드 적용 · 지자체·문화재단 홍보 자동화', href: '/business/#public', img: '/assets/photos/dinosound-festival-2025-05.webp', links: ['biz-ado2', 'use-voucher'] },
      { id: 'use-safety', ring: 3, ang: -1.92, type: 'proof', group: 'support', parent: '안전 이용 수칙', label: '사칭 링크 주의 안내', title: '12/15 출시 초기 사칭 문자·가짜 링크 주의 가이드', meta: '공식 통신사·카톡 채널 확인법 및 안전한 무료 이용 체크리스트', href: '/faq/', img: '/assets/photos/quality-contest-2025-08.webp', links: ['nat-adot', 'nat-toktok', 'nat-ieum'] },
      { id: 'use-faq', ring: 3, ang: -1.62, type: 'proof', group: 'support', parent: '통합 지식 베이스', label: '통합 FAQ 20선', title: '국민 이용자 & 사장님·기업 담당자 통합 FAQ', meta: '무료 여부·중복 이용·2027 공공 에이전트·바우처 신청 총정리', href: '/faq/', img: '/assets/photos/korea-ai-award-2025-11.webp', links: ['use-safety', 'use-voucher'] }
    ];

    const RING_RADII = { 1: 0.35, 2: 0.62, 3: 0.99 };
    const RING_RADII_MOB = { 1: 0.44, 2: 0.88, 3: 1.15 };
    const RING_SPEEDS = { 1: 0.042, 2: -0.028, 3: 0.017 };
    const TYPE_META = {
      national: { label: '모두의 AI (12/15 출시)', color: '#38bdf8' },
      solution: { label: '비즈니스 AI · AIO2O', color: '#2563eb' },
      case: { label: '현장 실증', color: '#10b981' },
      note: { label: '지원사업 · 진단', color: '#60a5fa' },
      proof: { label: '이용 가이드', color: '#94a3b8' }
    };

    const byId = new Map(NODES.map((n) => [n.id, n]));
    const spotOrder = ['nat-adot', 'nat-toktok', 'nat-ieum', 'biz-ado2', 'biz-negotium', 'biz-infinith', 'biz-ondevice', 'use-voucher', 'use-tools-aeo'];

    nodeLayer.innerHTML = '';
    NODES.forEach((n) => {
      const a = document.createElement('a');
      a.className = `mnode mnode--${n.type}`;
      a.href = n.href;
      a.dataset.nodeId = n.id;
      if (n.type === 'national') {
        a.innerHTML = `<span class="mnode-nat-pill">${n.label}<small>${n.subTag}</small></span><span class="mnode-dot"></span>`;
      } else if (n.svg) {
        a.innerHTML = `<img class="mnode-brand-svg" src="${n.svg}" alt="${n.label}"><span class="mnode-dot"></span>`;
      } else if (n.type === 'solution') {
        a.innerHTML = `<span class="mnode-brand-text">${n.label}</span><span class="mnode-dot"></span>`;
      } else {
        a.innerHTML = `<span class="mnode-dot"></span><span class="mnode-label">${n.label}</span>`;
      }
      nodeLayer.appendChild(a);
      n.el = a;
    });

    const EDGES = [];
    const seen = new Set();
    NODES.forEach((n) => {
      (n.links || []).forEach((tid) => {
        if (!byId.has(tid)) return;
        const k = n.id < tid ? `${n.id}|${tid}` : `${tid}|${n.id}`;
        if (!seen.has(k)) { seen.add(k); EDGES.push({ a: n, b: byId.get(tid) }); }
      });
    });

    const pulses = Array.from({ length: 14 }, (_, i) => ({ edgeIdx: i % Math.max(1, EDGES.length), t: Math.random(), speed: 0.008 + Math.random() * 0.008 }));

    // WebGL PBR Liquid-Obsidian & Sapphire Core
    let gl = null, glProg = null, uRes, uTime, uCenter, uRadius, uMouse;
    try {
      gl = glCanvas.getContext('webgl', { alpha: true, antialias: true, premultipliedAlpha: false });
      if (gl) {
        const vs = `attribute vec2 aPos; void main(){ gl_Position = vec4(aPos,0.0,1.0); }`;
        const fs = `
          precision highp float;
          uniform vec2 uRes; uniform float uTime; uniform vec2 uCenter; uniform float uRadius; uniform vec2 uMouse;
          void main(){
            vec2 px = vec2(gl_FragCoord.x, uRes.y - gl_FragCoord.y);
            vec2 d = (px - uCenter) / uRadius;
            float r2 = dot(d, d);
            float dist = sqrt(r2);
            if (r2 > 1.0) {
              float halo = exp(-(dist - 1.0) * 3.0) * 0.36;
              float rim = exp(-(dist - 1.0) * 14.0) * 0.48;
              vec3 hc = mix(vec3(0.06, 0.25, 0.62), vec3(0.22, 0.72, 0.98), rim);
              gl_FragColor = vec4(hc, clamp(halo + rim, 0.0, 0.7));
              return;
            }
            float z = sqrt(max(0.0, 1.0 - r2));
            vec3 n = normalize(vec3(d.x, -d.y, z));
            float w1 = sin(n.x * 5.0 + uTime * 0.95) * cos(n.y * 4.6 - uTime * 0.72);
            float w2 = sin((n.x + n.y) * 8.2 + uTime * 1.1) * 0.5;
            n = normalize(n + vec3(w1 * 0.024, w2 * 0.024, 0.0));
            vec3 v = vec3(0.0, 0.0, 1.0);
            float fresnel = pow(1.0 - max(dot(n, v), 0.0), 3.2);
            vec3 l1 = normalize(vec3(-0.52 + uMouse.x * 0.35, 0.68 - uMouse.y * 0.25, 0.76));
            vec3 h1 = normalize(l1 + v);
            float spec1 = pow(max(dot(n, h1), 0.0), 72.0);
            float soft1 = pow(max(dot(n, h1), 0.0), 10.0) * 0.28;
            vec3 l2 = normalize(vec3(0.76, -0.50, 0.36));
            vec3 h2 = normalize(l2 + v);
            float spec2 = pow(max(dot(n, h2), 0.0), 26.0) * 0.56;
            vec3 base = mix(vec3(0.014, 0.028, 0.068), vec3(0.06, 0.18, 0.42), pow(z, 1.5) * 0.58 + soft1);
            vec3 rimC = vec3(0.32, 0.76, 1.0) * fresnel * 1.02;
            vec3 kH = vec3(0.96, 0.99, 1.0) * spec1 * 1.15;
            vec3 fH = vec3(0.14, 0.72, 0.88) * spec2;
            float aa = smoothstep(1.0, 0.972, dist);
            gl_FragColor = vec4(base + rimC + kH + fH, aa);
          }
        `;
        const comp = (t, s) => { const sh = gl.createShader(t); gl.shaderSource(sh, s); gl.compileShader(sh); return sh; };
        glProg = gl.createProgram();
        gl.attachShader(glProg, comp(gl.VERTEX_SHADER, vs));
        gl.attachShader(glProg, comp(gl.FRAGMENT_SHADER, fs));
        gl.linkProgram(glProg);
        const b = gl.createBuffer(); gl.bindBuffer(gl.ARRAY_BUFFER, b);
        gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 1, -1, -1, 1, 1, 1]), gl.STATIC_DRAW);
        const ap = gl.getAttribLocation(glProg, 'aPos'); gl.enableVertexAttribArray(ap); gl.vertexAttribPointer(ap, 2, gl.FLOAT, false, 0, 0);
        uRes = gl.getUniformLocation(glProg, 'uRes');
        uTime = gl.getUniformLocation(glProg, 'uTime');
        uCenter = gl.getUniformLocation(glProg, 'uCenter');
        uRadius = gl.getUniformLocation(glProg, 'uRadius');
        uMouse = gl.getUniformLocation(glProg, 'uMouse');
      }
    } catch (_) { gl = null; }

    const msDot = document.getElementById('ms-dot');
    const msCat = document.getElementById('ms-cat-label');
    const msParent = document.getElementById('ms-parent');
    const msThumb = document.getElementById('ms-thumb');
    const msTitle = document.getElementById('ms-title');
    const msMeta = document.getElementById('ms-meta');
    const msRel = document.getElementById('ms-related');
    const msLink = document.getElementById('ms-link');
    const spotCard = document.getElementById('matrix-spotlight');

    let activeFilter = 'all', hoveredId = null, spotIdx = 0, activeSpotId = spotOrder[0], paused = false;

    function showSpot(n) {
      if (!n) return;
      activeSpotId = n.id;
      const m = TYPE_META[n.type] || TYPE_META.case;
      if (msDot) msDot.style.background = m.color;
      if (msCat) msCat.textContent = m.label;
      if (msParent) msParent.textContent = n.parent || '모두의 AI';
      if (msThumb && n.img) { msThumb.src = n.img; msThumb.alt = n.title; }
      if (msTitle) msTitle.textContent = n.title;
      if (msMeta) msMeta.textContent = n.meta;
      if (msLink) msLink.href = n.href;
      if (msRel) {
        msRel.innerHTML = '';
        (n.links || []).slice(0, 3).forEach((lid) => {
          const t = byId.get(lid); if (!t) return;
          const a = document.createElement('a'); a.className = 'ms-rel-chip'; a.href = t.href; a.textContent = t.label;
          msRel.appendChild(a);
        });
      }
      updateClasses();
    }

    function updateClasses() {
      const fid = hoveredId || activeSpotId;
      const fn = byId.get(fid);
      const nb = new Set(fn ? [fid, ...(fn.links || [])] : []);
      NODES.forEach((n) => {
        if (!n.el) return;
        const okF = activeFilter === 'all' || n.group === activeFilter;
        const isF = n.id === fid;
        const isN = nb.has(n.id);
        n.el.classList.toggle('is-active', isF);
        n.el.classList.toggle('is-neighbor', !isF && isN);
        n.el.classList.toggle('is-dimmed', Boolean((activeFilter !== 'all' && !okF) || (hoveredId && !isN)));
      });
    }

    NODES.forEach((n) => {
      n.el.addEventListener('mouseenter', () => { hoveredId = n.id; showSpot(n); });
      n.el.addEventListener('mouseleave', () => { hoveredId = null; updateClasses(); });
      n.el.addEventListener('focus', () => { hoveredId = n.id; showSpot(n); });
      n.el.addEventListener('blur', () => { hoveredId = null; updateClasses(); });
    });

    document.getElementById('ms-prev')?.addEventListener('click', () => { spotIdx = (spotIdx - 1 + spotOrder.length) % spotOrder.length; showSpot(byId.get(spotOrder[spotIdx])); });
    document.getElementById('ms-next')?.addEventListener('click', () => { spotIdx = (spotIdx + 1) % spotOrder.length; showSpot(byId.get(spotOrder[spotIdx])); });
    document.getElementById('ms-pause')?.addEventListener('click', (e) => { paused = !paused; e.currentTarget.textContent = paused ? '▶' : '❚❚'; });
    setInterval(() => {
      if (paused || hoveredId || document.hidden) return;
      spotIdx = (spotIdx + 1) % spotOrder.length;
      showSpot(byId.get(spotOrder[spotIdx]));
    }, 4800);

    document.querySelectorAll('[data-mfilter]').forEach((btn) => {
      btn.addEventListener('click', () => {
        activeFilter = btn.dataset.mfilter;
        document.querySelectorAll('[data-mfilter]').forEach((b) => b.classList.toggle('is-active', b === btn));
        if (activeFilter !== 'all') {
          const first = NODES.find((n) => n.group === activeFilter);
          if (first) showSpot(first);
        } else updateClasses();
      });
    });

    const modal = document.getElementById('km-modal');
    const setModal = (open) => { if (modal) { modal.hidden = !open; document.body.style.overflow = open ? 'hidden' : ''; } };
    document.getElementById('open-matrix-modal')?.addEventListener('click', () => setModal(true));
    document.getElementById('km-close')?.addEventListener('click', () => setModal(false));
    document.getElementById('km-modal-backdrop')?.addEventListener('click', () => setModal(false));
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape' && modal && !modal.hidden) setModal(false); });

    let W = 1440, H = 900, dpr = 1, mNX = 0, mNY = 0, dragA = 0, dragging = false, lastX = 0;
    function resize() {
      const r = hero.getBoundingClientRect();
      W = Math.max(320, r.width); H = Math.max(460, r.height);
      dpr = Math.min(window.devicePixelRatio || 1, 2);
      glCanvas.width = W * dpr; glCanvas.height = H * dpr;
      edgeCanvas.width = W * dpr; edgeCanvas.height = H * dpr;
      ectx.setTransform(dpr, 0, 0, dpr, 0, 0);
      if (gl) gl.viewport(0, 0, W * dpr, H * dpr);
    }
    resize();
    window.addEventListener('resize', resize);

    hero.addEventListener('pointermove', (e) => {
      const r = hero.getBoundingClientRect();
      mNX = ((e.clientX - r.left) / W - 0.5) * 2;
      mNY = ((e.clientY - r.top) / H - 0.5) * 2;
      if (dragging) { dragA += (e.clientX - lastX) * 0.0045; lastX = e.clientX; }
    });
    edgeCanvas.addEventListener('pointerdown', (e) => { dragging = true; lastX = e.clientX; edgeCanvas.setPointerCapture(e.pointerId); });
    edgeCanvas.addEventListener('pointerup', () => { dragging = false; });

    showSpot(byId.get(spotOrder[0]));

    let clock = 0, oClock = 0;
    function frame() {
      clock += 0.016;
      oClock += 0.016 * (hoveredId || dragging ? 0.05 : 1.0);

      const isMobile = W < 680;
      const isTablet = W < 1120;
      const radiiMap = isMobile ? RING_RADII_MOB : RING_RADII;
      const cx = (isTablet ? W * 0.5 : W * 0.625) + mNX * 8;
      const cy = (isMobile ? H * 0.518 : H * 0.465) + mNY * 6;
      const maxR = isMobile ? Math.min(W * 0.37, H * 0.16) : Math.min(W * 0.305, H * 0.405);
      const tiltY = isMobile ? 0.72 : 0.77;
      const coreR = isMobile ? 31 : Math.max(46, Math.min(58, maxR * 0.165));

      if (gl && glProg) {
        gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT);
        gl.useProgram(glProg);
        gl.uniform2f(uRes, W * dpr, H * dpr);
        gl.uniform1f(uTime, clock);
        gl.uniform2f(uCenter, cx * dpr, cy * dpr);
        gl.uniform1f(uRadius, coreR * dpr);
        gl.uniform2f(uMouse, mNX, mNY);
        gl.drawArrays(gl.TRIANGLE_STRIP, 0, 4);
      }

      ectx.clearRect(0, 0, W, H);
      ectx.save();
      ectx.strokeStyle = 'rgba(148, 178, 224, 0.055)';
      ectx.lineWidth = 1;
      ectx.beginPath(); ectx.ellipse(cx, cy, maxR * 1.44, maxR * 1.44 * tiltY, 0, 0, Math.PI * 2); ectx.stroke();
      (isMobile ? [1, 2] : [1, 2, 3]).forEach((ri) => {
        const rx = maxR * radiiMap[ri], ry = rx * tiltY;
        ectx.strokeStyle = ri === 1 ? 'rgba(125, 211, 252, 0.26)' : ri === 2 ? 'rgba(96, 165, 250, 0.18)' : 'rgba(148, 178, 224, 0.11)';
        ectx.setLineDash(ri === 3 ? [2, 6] : []);
        ectx.beginPath(); ectx.ellipse(cx, cy, rx, ry, 0, 0, Math.PI * 2); ectx.stroke();
      });
      ectx.setLineDash([]); ectx.restore();

      if (!gl) {
        const g = ectx.createRadialGradient(cx - coreR * 0.35, cy - coreR * 0.35, 4, cx, cy, coreR);
        g.addColorStop(0, '#60a5fa'); g.addColorStop(0.3, '#0f2759'); g.addColorStop(1, '#04091a');
        ectx.fillStyle = g; ectx.beginPath(); ectx.arc(cx, cy, coreR, 0, Math.PI * 2); ectx.fill();
      }

      // Measure Spotlight Card safe box with generous padding so outer pills never half-clip behind it!
      let sr = null;
      if (!isMobile && spotCard) {
        const hr = hero.getBoundingClientRect();
        const br = spotCard.getBoundingClientRect();
        sr = { l: br.left - hr.left - 108, t: br.top - hr.top - 50, r: br.right - hr.left + 72, b: br.bottom - hr.top + 36 };
      }

      NODES.forEach((n) => {
        const a = n.ang + oClock * RING_SPEEDS[n.ring] + dragA;
        const rx = maxR * radiiMap[n.ring], ry = rx * tiltY;
        const px = cx + Math.cos(a) * rx, py = cy + Math.sin(a) * ry;
        const depth = Math.sin(a);
        n.px = px; n.py = py; n.depth = depth;
        if (n.el) {
          const s = 0.88 + (depth + 1) * 0.08;
          let op = n.ring <= 2 ? 0.98 : 0.62 + (depth + 1) * 0.19;
          const occluded = Boolean(sr && px > sr.l && px < sr.r && py > sr.t && py < sr.b);
          if (occluded) op = 0;
          n.el.style.transform = `translate3d(${px.toFixed(1)}px, ${py.toFixed(1)}px, 0) translate(-50%, -50%) scale(${s.toFixed(3)})`;
          n.el.style.pointerEvents = occluded ? 'none' : '';
          if (!n.el.classList.contains('is-dimmed')) n.el.style.opacity = op.toFixed(3);
          n.el.style.zIndex = String(Math.round(20 + depth * 10 + (n.ring === 1 ? 18 : n.ring === 2 ? 12 : 0)));
        }
      });

      const fid = hoveredId || activeSpotId;
      const fn = byId.get(fid);
      NODES.filter((n) => n.ring === 1).forEach((s) => {
        const hot = fid === s.id || (fn && (fn.links || []).includes(s.id));
        ectx.strokeStyle = hot ? 'rgba(56, 189, 248, 0.58)' : 'rgba(148, 178, 224, 0.15)';
        ectx.lineWidth = hot ? 1.5 : 0.9;
        ectx.beginPath(); ectx.moveTo(cx, cy); ectx.lineTo(s.px, s.py); ectx.stroke();
      });

      const hotEdges = [];
      for (const e of EDGES) {
        if (isMobile && (e.a.ring === 3 || e.b.ring === 3)) continue;
        const hot = e.a.id === fid || e.b.id === fid;
        if (hot) hotEdges.push(e);
        const mx = (e.a.px + e.b.px) * 0.5 + (cx - (e.a.px + e.b.px) * 0.5) * 0.14;
        const my = (e.a.py + e.b.py) * 0.5 + (cy - (e.a.py + e.b.py) * 0.5) * 0.14;
        ectx.strokeStyle = hot ? 'rgba(96, 165, 250, 0.6)' : 'rgba(148, 178, 224, 0.07)';
        ectx.lineWidth = hot ? 1.45 : 0.7;
        ectx.beginPath(); ectx.moveTo(e.a.px, e.a.py); ectx.quadraticCurveTo(mx, my, e.b.px, e.b.py); ectx.stroke();
      }

      if (hotEdges.length) {
        for (let i = 0; i < pulses.length; i++) {
          const ph = pulses[i]; ph.t = (ph.t + ph.speed) % 1;
          const e = hotEdges[i % hotEdges.length];
          const mx = (e.a.px + e.b.px) * 0.5 + (cx - (e.a.px + e.b.px) * 0.5) * 0.14;
          const my = (e.a.py + e.b.py) * 0.5 + (cy - (e.a.py + e.b.py) * 0.5) * 0.14;
          const t = ph.t, inv = 1 - t;
          const x = inv * inv * e.a.px + 2 * inv * t * mx + t * t * e.b.px;
          const y = inv * inv * e.a.py + 2 * inv * t * my + t * t * e.b.py;
          ectx.fillStyle = '#7dd3fc';
          ectx.beginPath(); ectx.arc(x, y, 2.3, 0, Math.PI * 2); ectx.fill();
        }
      }

      requestAnimationFrame(frame);
    }
    requestAnimationFrame(frame);
  }

  /* ---------- 6. 30-Second Interactive "나에게 맞는 모두의 AI 찾기" Finder ---------- */
  function initModuFinder() {
    const shell = document.getElementById('modu-finder');
    if (!shell) return;
    let role = 'smallbiz';
    let goal = 'promo';

    const CONS_MAP = {
      senior: { name: 'SK텔레콤 「에이닷올 (A.all)」', badge: '추천 국민 AI · 전화·문자 앱리스', desc: '복잡한 앱 설치나 로그인 없이 평소 쓰던 전화와 문자로 질문하고, 식당 빈자리 확인(대신 걸기)·정부24 증명서 발급까지 이용할 수 있습니다.', href: '/guide/adot-all/', cta: '에이닷올 이용 가이드 →' },
      citizen: { name: '카카오 「톡톡박사」', badge: '추천 국민 AI · 카카오톡 복심이', desc: '매일 쓰는 카카오톡 안에서 AI 캐릭터 복심이와 대화하며 일상 질문, 일정·할 일 정리, KTX 예약·민원 신청까지 바로 연결할 수 있습니다.', href: '/guide/toktok/', cta: '톡톡박사 이용 가이드 →' },
      tv: { name: 'KT 「이음큐브」', badge: '추천 국민 AI · 모바일 + 지니 TV', desc: '스마트폰은 물론 집 거실 지니 TV 화면에서도 부동산(직방)·쇼핑(무신사)·생활 정보를 AI로 손쉽게 조회·추천받을 수 있습니다.', href: '/guide/ieum-cube/', cta: '이음큐브 이용 가이드 →' }
    };

    const BIZ_MAP = {
      smallbiz: { name: 'AIO2O 「ADO2 · 무빙포스터 · 새로세로」', badge: '사장님·소상공인 실무 확장 AI', desc: '에이닷올·톡톡박사로 매장 찾는 고객이 늘수록 온라인 홍보가 필수입니다. URL 하나로 5분 만에 홍보 영상·노래를 만들고 멀티채널 배포까지 자동화합니다. (제작 시간 -90%, 비용 -70%, 금남시장 135개 점포 MOU)', href: '/business/#marketing', cta: 'ADO2 · AI 바우처 알아보기 →' },
      clinic: { name: 'AIO2O 「INFINITH · 공식정보 구조화(AEO)」', badge: '병의원·전문기업 AI 추천 대응', desc: '환자들이 카카오톡·AI에게 병원을 물어볼 때 정확히 추천되도록 진료과목·근거 정보를 구조화하고 클리닉 마케팅 전략을 자동 수립합니다. (뷰성형외과 도입, AI 언급 9+/10 실측)', href: '/business/#clinic', cta: 'INFINITH 전략 플래너 보기 →' },
      enterprise: { name: 'AIO2O 「NEGOTIUM · NEGO WIZ」', badge: '대·중견기업 구매/SCM 자율 협상 AI', desc: '개인용 무료 AI를 넘어, 기업 구매 조직의 반복 가격 협상을 24시간 수행합니다. KT커머스 연 28,000+건 상용 운영, 영업이익률 +6.15%, UN ITU 2025 Finance 부문 수상.', href: '/business/#negotiation', cta: 'NEGOTIUM AI 협상 보기 →' },
      public: { name: 'AIO2O 「새로세로 · 무빙포스터 · AI 바우처」', badge: '지자체·축제·예비창업자 지원사업 연계', desc: '창업진흥원 「모두의 창업 프로젝트」 1기 공급기업(새로세로) 및 NIPA AI바우처 소상공인 우수성과기업으로서, 문서·포스터를 숏폼 홍보 콘텐츠로 즉시 전환합니다.', href: '/voucher/', cta: '정부 지원사업·바우처 가이드 →' },
      device: { name: 'AIO2O 「On-Device AI (초경량 음성 AI)」', badge: '방송·통신·가전 제조사 전용', desc: 'KT 이음큐브가 연 거실 TV AI 시대에 맞춰, 기가지니 개발 DNA와 20+년 셋톱박스 납품 역량으로 TV 에코·생활 소음을 기기 내부에서 즉시 제거합니다.', href: '/business/#device', cta: '온디바이스 AI 자세히 보기 →' }
    };

    const outConsBadge = document.getElementById('fr-cons-badge');
    const outConsTitle = document.getElementById('fr-cons-title');
    const outConsDesc = document.getElementById('fr-cons-desc');
    const outConsCta = document.getElementById('fr-cons-cta');
    const outBizBadge = document.getElementById('fr-biz-badge');
    const outBizTitle = document.getElementById('fr-biz-title');
    const outBizDesc = document.getElementById('fr-biz-desc');
    const outBizCta = document.getElementById('fr-biz-cta');

    function render() {
      const cKey = (role === 'senior' || goal === 'call') ? 'senior' : (goal === 'tv' || role === 'device') ? 'tv' : 'citizen';
      const bKey = goal === 'nego' ? 'enterprise' : goal === 'aeo' ? 'clinic' : goal === 'voucher' ? 'public' : goal === 'tv' ? 'device' : (BIZ_MAP[role] ? role : 'smallbiz');
      const c = CONS_MAP[cKey];
      const b = BIZ_MAP[bKey];
      if (outConsBadge) outConsBadge.textContent = c.badge;
      if (outConsTitle) outConsTitle.textContent = c.name;
      if (outConsDesc) outConsDesc.textContent = c.desc;
      if (outConsCta) { outConsCta.href = c.href; outConsCta.textContent = c.cta; }
      if (outBizBadge) outBizBadge.textContent = b.badge;
      if (outBizTitle) outBizTitle.textContent = b.name;
      if (outBizDesc) outBizDesc.textContent = b.desc;
      if (outBizCta) { outBizCta.href = b.href; outBizCta.textContent = b.cta; }
    }

    shell.querySelectorAll('[data-frole]').forEach((btn) => btn.addEventListener('click', () => {
      role = btn.dataset.frole;
      shell.querySelectorAll('[data-frole]').forEach((x) => x.classList.toggle('is-active', x === btn));
      render();
    }));
    shell.querySelectorAll('[data-fgoal]').forEach((btn) => btn.addEventListener('click', () => {
      goal = btn.dataset.fgoal;
      shell.querySelectorAll('[data-fgoal]').forEach((x) => x.classList.toggle('is-active', x === btn));
      render();
    }));
    render();
  }

  /* ---------- 7. Interactive 4-Tab Workbench ---------- */
  function initWorkbench() {
    const tabs = Array.from(document.querySelectorAll('[data-wb-tab]'));
    const panels = Array.from(document.querySelectorAll('[data-wb-panel]'));
    const fill = document.getElementById('wb-progress');
    if (!tabs.length || !panels.length) return;
    let idx = 0, paused = false, start = performance.now();
    const DUR = 6500;
    function setTab(n) {
      idx = (n + tabs.length) % tabs.length;
      tabs.forEach((t, i) => { t.classList.toggle('is-active', i === idx); t.setAttribute('aria-selected', String(i === idx)); });
      panels.forEach((p, i) => { p.hidden = i !== idx; });
      start = performance.now();
      window.dispatchEvent(new Event('resize'));
    }
    tabs.forEach((t, i) => t.addEventListener('click', () => setTab(i)));
    document.getElementById('wb-prev')?.addEventListener('click', () => setTab(idx - 1));
    document.getElementById('wb-next')?.addEventListener('click', () => setTab(idx + 1));
    document.getElementById('wb-pause')?.addEventListener('click', (e) => { paused = !paused; e.currentTarget.textContent = paused ? '▶' : '❚❚'; start = performance.now(); });
    function tick(now) {
      if (!paused) {
        const pct = Math.min(100, ((now - start) / DUR) * 100);
        if (fill) fill.style.width = pct + '%';
        if (pct >= 100) setTab(idx + 1);
      }
      requestAnimationFrame(tick);
    }
    setTab(0);
    requestAnimationFrame(tick);
  }

  /* ---------- 8. Salesforce Sticky Scroll-Stacking 5-Card Deck ---------- */
  function initSalesforceStack() {
    const cards = Array.from(document.querySelectorAll('.sf-card'));
    const rail = Array.from(document.querySelectorAll('.sf-rail-btn'));
    if (!cards.length) return;

    rail.forEach((btn, i) => btn.addEventListener('click', () => {
      const parentTop = cards[0].parentElement.getBoundingClientRect().top + window.scrollY;
      window.scrollTo({ top: Math.max(0, parentTop + i * 590 - 118), behavior: 'smooth' });
    }));

    let raf = null;
    function update() {
      raf = null;
      const desktop = window.innerWidth >= 1120;
      const vh = window.innerHeight;
      let active = 0;
      cards.forEach((card, i) => {
        const r = card.getBoundingClientRect();
        if (r.top <= vh * 0.5) active = i;
        if (!desktop) { card.style.transform = ''; card.style.filter = ''; return; }
        let sc = 1, br = 1;
        for (let j = i + 1; j < cards.length; j++) {
          const nr = cards[j].getBoundingClientRect();
          const pin = 120 + j * 44;
          const dist = nr.top - pin;
          if (dist < 420) {
            const p = Math.max(0, Math.min(1, 1 - dist / 420));
            sc -= p * 0.034; br -= p * 0.04;
          }
        }
        card.style.transform = `scale(${Math.max(0.85, sc).toFixed(4)})`;
        card.style.filter = `brightness(${Math.max(0.76, br).toFixed(3)})`;
      });
      rail.forEach((b, i) => b.classList.toggle('is-active', i === active));
    }
    const sched = () => { if (!raf) raf = requestAnimationFrame(update); };
    window.addEventListener('scroll', sched, { passive: true });
    window.addEventListener('resize', sched, { passive: true });
    update();
  }

  /* ---------- 9. 60fps Canvases (#nego-canvas & #acoustic-canvas) ---------- */
  function initNegoCanvas() {
    document.querySelectorAll('[data-canvas="nego"]').forEach((c) => {
      const ctx = c.getContext('2d'); let W = 440, H = 220;
      const resize = () => { const r = c.getBoundingClientRect(); if (r.width < 10) return; W = r.width; H = r.height || 220; const d = Math.min(devicePixelRatio || 1, 2); c.width = W * d; c.height = H * d; ctx.setTransform(d, 0, 0, d, 0, 0); };
      resize(); window.addEventListener('resize', resize);
      const sup = [0.85, 0.77, 0.66, 0.55, 0.49, 0.45], ai = [0.28, 0.34, 0.39, 0.42, 0.44, 0.45];
      let t = 0;
      function draw() {
        if (c.offsetParent === null) { requestAnimationFrame(draw); return; }
        t = (t + 0.008) % 1.35; const pr = Math.min(1, t);
        ctx.clearRect(0, 0, W, H);
        const pL = 32, pR = 20, pT = 24, pB = 30, gw = W - pL - pR, gh = H - pT - pB;
        ctx.strokeStyle = 'rgba(147,197,253,0.12)'; ctx.lineWidth = 1;
        for (let i = 0; i <= 4; i++) { const y = pT + (gh / 4) * i; ctx.beginPath(); ctx.moveTo(pL, y); ctx.lineTo(W - pR, y); ctx.stroke(); }
        const eqY = pT + gh * 0.55;
        ctx.fillStyle = 'rgba(20,184,166,0.14)'; ctx.fillRect(pL, eqY - 10, gw, 20);
        const curve = (arr, col, lbl, off) => {
          const ms = (arr.length - 1) * pr; ctx.strokeStyle = col; ctx.lineWidth = 2.4; ctx.beginPath();
          for (let i = 0; i < arr.length; i++) {
            const x = pL + (gw / (arr.length - 1)) * i, y = pT + gh * (1 - arr[i]);
            if (i === 0) ctx.moveTo(x, y); else if (i <= ms) ctx.lineTo(x, y);
            else { const px = pL + (gw / (arr.length - 1)) * (i - 1), py = pT + gh * (1 - arr[i - 1]); const f = Math.max(0, ms - (i - 1)); ctx.lineTo(px + (x - px) * f, py + (y - py) * f); break; }
          }
          ctx.stroke();
          ctx.fillStyle = col; ctx.font = '700 11px Pretendard, sans-serif';
          ctx.fillText(lbl, pL + 6, pT + gh * (1 - arr[0]) + off);
        };
        curve(sup, '#94a3b8', '공급사 최초 견적', -9);
        curve(ai, '#38bdf8', 'NEGOTIUM AI 목표가 전략', 18);
        requestAnimationFrame(draw);
      }
      requestAnimationFrame(draw);
    });
  }

  function initAcousticCanvas() {
    document.querySelectorAll('[data-canvas="acoustic"]').forEach((c) => {
      const ctx = c.getContext('2d'); let W = 440, H = 220;
      const resize = () => { const r = c.getBoundingClientRect(); if (r.width < 10) return; W = r.width; H = r.height || 220; const d = Math.min(devicePixelRatio || 1, 2); c.width = W * d; c.height = H * d; ctx.setTransform(d, 0, 0, d, 0, 0); };
      resize(); window.addEventListener('resize', resize);
      let ph = 0;
      function draw() {
        if (c.offsetParent === null) { requestAnimationFrame(draw); return; }
        ph += 0.055; ctx.clearRect(0, 0, W, H);
        const mid = H * 0.54, sx = W * 0.46;
        ctx.fillStyle = 'rgba(37,99,235,0.12)'; ctx.fillRect(sx, 0, W - sx, H);
        ctx.strokeStyle = 'rgba(148,163,184,0.72)'; ctx.lineWidth = 1.5; ctx.beginPath();
        for (let x = 12; x <= sx; x += 2) { const y = mid + Math.sin(x * 0.06 + ph) * 24 + Math.sin(x * 0.22 - ph * 1.8) * 16; if (x === 12) ctx.moveTo(x, y); else ctx.lineTo(x, y); }
        ctx.stroke();
        ctx.strokeStyle = '#38bdf8'; ctx.lineWidth = 2.4; ctx.beginPath();
        for (let x = sx; x <= W - 12; x += 2) { const y = mid + Math.sin(x * 0.055 + ph) * 28; if (x === sx) ctx.moveTo(x, y); else ctx.lineTo(x, y); }
        ctx.stroke();
        ctx.fillStyle = '#94a3b8'; ctx.font = '700 10.5px Pretendard, sans-serif'; ctx.fillText('TV 에코 + 거실 소음', 14, 24);
        ctx.fillStyle = '#38bdf8'; ctx.fillText('On-Device DSP 순수 음성', sx + 10, 24);
        requestAnimationFrame(draw);
      }
      requestAnimationFrame(draw);
    });
  }

  /* ---------- 10. Live 1-Minute AI Readiness Checker + ROI Simulator ---------- */
  function initModuTools() {
    // AEO Readiness Checker
    const checks = document.querySelectorAll('[data-aeo-chk]');
    const scoreNum = document.getElementById('aeo-score-num');
    const scoreFill = document.getElementById('aeo-score-fill');
    const scoreMsg = document.getElementById('aeo-score-msg');
    if (checks.length && scoreNum) {
      const recalc = () => {
        let pts = 0;
        checks.forEach((c) => { if (c.checked) pts += parseInt(c.value || '16', 10); });
        pts = Math.min(100, pts);
        scoreNum.textContent = pts + '점';
        if (scoreFill) scoreFill.style.width = Math.max(8, pts) + '%';
        if (scoreMsg) {
          scoreMsg.textContent = pts >= 80
            ? '우수! AI 추천 준비도가 높습니다. ADO2·INFINITH로 콘텐츠 자동화와 AI 언급 지속 관리를 확장해 보세요.'
            : pts >= 45
              ? '보통 — 기본 정보는 있으나 구조화 데이터·멀티채널 콘텐츠가 부족합니다. AIO2O 공식정보 구조화(AEO)로 AI 언급률을 9+/10까지 높일 수 있습니다.'
              : '주의 — 에이닷올·톡톡박사·이음큐브가 매장을 추천하기 어려운 상태입니다. 지금 ADO2와 공식정보 구조화를 점검하세요.';
        }
      };
      checks.forEach((c) => c.addEventListener('change', recalc));
      recalc();
    }

    // ROI Calculator
    const slPosts = document.getElementById('roi-posts');
    const slBudget = document.getElementById('roi-budget');
    if (slPosts && slBudget) {
      const vPosts = document.getElementById('val-posts');
      const vBudget = document.getElementById('val-budget');
      const oTime = document.getElementById('out-time');
      const oCost = document.getElementById('out-cost');
      const calcRoi = () => {
        const posts = parseInt(slPosts.value, 10);
        const budget = parseInt(slBudget.value, 10); // 만원/월
        if (vPosts) vPosts.textContent = `월 ${posts}건`;
        if (vBudget) vBudget.textContent = `월 ${budget.toLocaleString('ko-KR')}만 원`;
        // Verified AIO2O benchmarks: time -90% (est 6h/piece -> 0.6h), cost -70%
        const savedHoursYear = Math.round(posts * 6 * 0.9 * 12);
        const savedCostYear = Math.round(budget * 0.7 * 12);
        if (oTime) oTime.textContent = `연 ${savedHoursYear.toLocaleString('ko-KR')}시간`;
        if (oCost) oCost.textContent = `연 ${savedCostYear.toLocaleString('ko-KR')}만 원`;
      };
      slPosts.addEventListener('input', calcRoi);
      slBudget.addEventListener('input', calcRoi);
      calcRoi();
    }
  }

  /* ---------- 11. Stories Carousel ---------- */
  function initStoriesCarousel() {
    const track = document.getElementById('stories-track');
    if (!track) return;
    let paused = false;
    const step = () => (window.innerWidth < 680 ? 320 : 400);
    document.getElementById('stories-prev')?.addEventListener('click', () => track.scrollBy({ left: -step(), behavior: 'smooth' }));
    document.getElementById('stories-next')?.addEventListener('click', () => {
      if (track.scrollLeft + track.clientWidth >= track.scrollWidth - 20) track.scrollTo({ left: 0, behavior: 'smooth' });
      else track.scrollBy({ left: step(), behavior: 'smooth' });
    });
    document.getElementById('stories-pause')?.addEventListener('click', (e) => { paused = !paused; e.currentTarget.textContent = paused ? '▶' : '❚❚'; });
  }

  /* ---------- 12. Filter & Search ---------- */
  function initFilterSearch() {
    document.querySelectorAll('[data-filter-root]').forEach((el) => {
      const pills = el.querySelectorAll('[data-filter-cat]');
      const search = el.querySelector('[data-filter-search]');
      const items = el.querySelectorAll('[data-filter-item]');
      let cat = 'all';
      const apply = () => {
        const q = (search?.value || '').trim().toLowerCase();
        items.forEach((it) => {
          const ic = it.dataset.category || '';
          const txt = (it.dataset.searchText || it.textContent || '').toLowerCase();
          it.hidden = !((cat === 'all' || ic === cat) && (!q || txt.includes(q)));
        });
      };
      pills.forEach((p) => p.addEventListener('click', () => {
        cat = p.dataset.filterCat;
        pills.forEach((x) => x.classList.toggle('is-active', x === p));
        apply();
      }));
      search?.addEventListener('input', apply);
      apply();
    });
  }

  /* ---------- 13. Consultation Brief Form ---------- */
  function initConsultForm() {
    const form = document.getElementById('contact-form');
    const out = document.getElementById('contact-result');
    if (!form || !out) return;
    form.addEventListener('submit', (e) => {
      e.preventDefault();
      const fd = new FormData(form);
      const track = fd.get('solution') || '모두의 AI 비즈니스 확장 상담';
      const body = [
        `[모두의 AI 위성 허브 상담 요청]`,
        `관심 분야: ${track}`,
        `회사/매장명: ${fd.get('company') || ''}`,
        `담당자: ${fd.get('name') || ''}`,
        `이메일: ${fd.get('email') || ''}`,
        `연락처: ${fd.get('phone') || ''}`,
        '',
        '문의 내용:',
        fd.get('detail') || ''
      ].join('\n');
      const mailto = `mailto:contact@o2o.kr?cc=sales@o2o.kr&subject=${encodeURIComponent('[모두의 AI 허브] ' + track)}&body=${encodeURIComponent(body)}`;
      out.hidden = false;
      out.innerHTML = `<div style="padding:18px;border-radius:16px;background:rgba(20,184,166,0.14);border:1px solid rgba(45,212,191,0.45);">
        <strong style="display:block;margin-bottom:6px;">상담 브리프가 생성되었습니다.</strong>
        <p style="font-size:0.88rem;color:var(--text-2);margin-bottom:12px;">AIO2O 담당자(<code>contact@o2o.kr</code>)에게 바로 전송하거나 내용을 복사해 문의하세요.</p>
        <div style="display:flex;gap:10px;flex-wrap:wrap;">
          <a class="btn btn-primary btn-sm" href="${mailto}">메일 앱으로 바로 보내기 →</a>
          <button type="button" class="btn btn-secondary btn-sm" id="copy-brief">내용 복사</button>
        </div>
      </div>`;
      document.getElementById('copy-brief')?.addEventListener('click', (ev) => {
        navigator.clipboard?.writeText(body).then(() => { ev.currentTarget.textContent = '복사 완료 ✓'; });
      });
    });
  }

  /* ---------- 14. Contextual 「모두의 AI」 Concierge ---------- */
  function initConcierge() {
    const fab = document.getElementById('ai-fab');
    const drawer = document.getElementById('ai-drawer');
    const log = document.getElementById('ai-log');
    if (!fab || !drawer || !log) return;

    const KB = [
      { keys: ['에이닷', 'skt', '전화', '문자', '대신'], a: 'SK텔레콤 에이닷올(A.all)은 2026년 12월 15일 출시되는 무료 국민 AI로, 앱 설치 없이 전화·문자로 이용하며 식당 빈자리 대신 걸기와 PASS 정부24 증명서 발급을 지원합니다.', l: '/guide/adot-all/', lt: '에이닷올 가이드 →' },
      { keys: ['톡톡', '카카오', '복심', '카톡'], a: '카카오 톡톡박사는 카카오톡 안에서 AI 캐릭터 복심이와 대화하며 질문·할 일 정리·신청 업무를 처리하는 무료 국민 AI입니다.', l: '/guide/toktok/', lt: '톡톡박사 가이드 →' },
      { keys: ['이음', 'kt', 'tv', '지니', '쇼핑', '부동산'], a: 'KT 이음큐브는 모바일과 지니 TV 거실 화면에서 부동산·쇼핑·생활 정보를 AI로 탐색하는 서비스입니다. TV 음성 AI·소상공인 자동화는 KT 상생 파트너 AIO2O 솔루션과도 맞닿아 있습니다.', l: '/guide/ieum-cube/', lt: '이음큐브 가이드 →' },
      { keys: ['바우처', '창업', '지원', '정부'], a: 'AIO2O는 NIPA AI바우처 소상공인 분과 우수성과기업(2025.12)이자 창업진흥원 「모두의 창업 프로젝트」 1기 AI 공급기업(2026.06)입니다. 2027 상반기 지원사업 사전 매칭이 가능합니다.', l: '/voucher/', lt: '지원사업·바우처 안내 →' },
      { keys: ['사장님', '소상공인', 'ado2', '홍보', '협상', 'negotium', '병원', '인피니스'], a: '소비자용 무료 AI와 달리 실제 매장 홍보(ADO2), 병의원 AI 추천(INFINITH), B2B 가격 협상(NEGOTIUM), 기기 음성 AI(On-Device AI)는 AIO2O 비즈니스 에이전트로 바로 도입할 수 있습니다.', l: '/business/', lt: '비즈니스 AI 전체 보기 →' }
    ];

    const add = (txt, user, link, lt) => {
      const d = document.createElement('div'); d.className = `ai-msg ${user ? 'ai-msg--user' : 'ai-msg--bot'}`; d.textContent = txt;
      if (!user && link) { const a = document.createElement('a'); a.href = link; a.textContent = lt; a.style.cssText = 'display:inline-block;margin-top:6px;color:var(--blue-soft);font-weight:700;'; d.appendChild(document.createElement('br')); d.appendChild(a); }
      log.appendChild(d); log.scrollTop = log.scrollHeight;
    };
    const ask = (q) => {
      add(q, true);
      const low = q.toLowerCase();
      const hit = KB.find((x) => x.keys.some((k) => low.includes(k)));
      setTimeout(() => {
        if (hit) add(hit.a, false, hit.l, hit.lt);
        else add('12월 15일 출시되는 모두의 AI 3종(에이닷올·톡톡박사·이음큐브) 비교, 사칭 주의 수칙, AI 바우처, 또는 소상공인·기업용 AIO2O 솔루션에 대해 물어보세요.', false, '/faq/', '통합 FAQ 보기 →');
      }, 200);
    };
    fab.addEventListener('click', () => { drawer.hidden = !drawer.hidden; });
    document.getElementById('ai-close')?.addEventListener('click', () => { drawer.hidden = true; });
    document.querySelectorAll('[data-ai-prompt]').forEach((b) => b.addEventListener('click', () => ask(b.dataset.aiPrompt)));
    document.getElementById('ai-form')?.addEventListener('submit', (e) => { e.preventDefault(); const inp = document.getElementById('ai-input'); const q = (inp?.value || '').trim(); if (!q) return; inp.value = ''; ask(q); });
  }
})();
