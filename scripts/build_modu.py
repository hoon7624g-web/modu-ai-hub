#!/usr/bin/env python3
"""
모두의 AI — 민간 활용 가이드 & 비즈니스 AI 확장 허브 (Powered by AIO2O)
Static Multi-Page Generator (10 dedicated pages + AEO/GEO metadata + content-hash cache busting)
"""

import hashlib
import html
import json
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent.parent
BASE_URL = "https://modu-ai-hub-rho.vercel.app"
AIO2O_URL = "https://aio2o-quantum-web.vercel.app"

def asset_hash(rel: str) -> str:
    return hashlib.sha256((OUT_DIR / rel).read_bytes()).hexdigest()[:10]

CSS_VER = asset_hash("assets/styles.css")
JS_VER = asset_hash("assets/app.js")

def esc(s) -> str:
    return html.escape(str(s or ""), quote=True)

PARTNERS = [
    ("KT커머스", "/assets/partners/color/kt-commerce.png"),
    ("고려대 HI-AI", "/assets/partners/color/korea-univ-hiai.png"),
    ("KAIST", "/assets/partners/color/kaist.png"),
    ("KT스카이라이프", "/assets/partners/color/kt-skylife.png"),
    ("뷰성형외과", "/assets/partners/color/view-plastic-surgery.png"),
    ("MARUSYS", "/assets/partners/color/marusys.png"),
    ("DB손해보험", "/assets/partners/color/db-insurance.png"),
    ("부산관광공사", "/assets/partners/color/bto.png"),
    ("한국전력", "/assets/partners/color/kepco.png"),
    ("iM뱅크", "/assets/partners/color/im-bank.png"),
]

FAQS = [
    ("국민 AI 3종", "「모두의 AI」는 언제 출시되며, 누구나 무료로 쓸 수 있나요?", "과학기술정보통신부와 SK텔레콤(에이닷올)·카카오(톡톡박사)·KT(이음큐브) 3개 컨소시엄이 추진하는 대국민 AI 서비스로 2026년 12월 15일 동시 정식 출시됩니다. 대한민국 국민 누구나 기본 무료로 일상과 공공·생활 안내에 활용할 수 있도록 설계되었습니다."),
    ("국민 AI 3종", "에이닷올·톡톡박사·이음큐브 중 어떤 것을 선택해야 하나요?", "앱 설치가 번거롭거나 어르신·전화/문자가 편하다면 SKT 「에이닷올」, 매일 쓰는 카카오톡 안에서 바로 대화하고 싶다면 카카오 「톡톡박사」, 거실 지니 TV나 부동산·쇼핑 생활 정보를 함께 탐색하고 싶다면 KT 「이음큐브」가 편리합니다. 목적에 따라 복수 이용도 가능합니다."),
    ("안전·사칭 주의", "이 사이트가 과기정통부나 통신사 공식 포털인가요?", "아닙니다. 본 사이트는 에이전틱 AI 전문기업 (주)에이아이오투오(AIO2O)가 운영하는 민간 활용 가이드 및 비즈니스 AI 확장 허브입니다. 로그인이나 PASS 본인인증, 개인정보를 절대 요구하지 않으며, 실제 이용은 반드시 SKT·카카오·KT의 공식 앱과 채널을 통해 안전하게 접속하시기 바랍니다."),
    ("안전·사칭 주의", "출시 초기 사칭 문자나 가짜 링크는 어떻게 구별하나요?", "문자메시지로 출처가 불분명한 URL 클릭, 앱 설치 파일(.apk) 다운로드, 계좌번호·보안카드 입력을 요구하면 100% 사칭입니다. 반드시 공식 앱스토어(구글 플레이·앱스토어) 업데이트, 카카오톡 공식 채널 검색, 지니 TV 정식 메뉴를 통해서만 접속하세요."),
    ("국민 AI 3종", "KTX 예약이나 정부24 증명서 발급도 정말 되나요?", "에이닷올은 PASS 전자문서지갑 연계를 통한 정부24 증명서 발급과 식당 빈자리·주차 '대신 걸기' 기능을 제공하며, 공통으로 KTX 예매·국세 상담·맞춤형 복지 조회 등 공공·생활 에이전트 기능이 단계적으로 확대됩니다."),
    ("비즈니스 확장", "소상공인·매장 사장님이 「모두의 AI」 시대에 가장 먼저 준비할 것은?", "이제 소비자가 에이닷올(대신 걸기)·톡톡박사·이음큐브로 매장을 검색하고 추천받습니다. 우리 매장의 메뉴·영업시간·강점이 최신 영상과 구조화된 정보로 온라인에 살아 있어야 AI 추천에 노출됩니다. AIO2O 「ADO2」는 URL 하나로 5분 만에 홍보 영상·노래·멀티채널 배포까지 자동화합니다."),
    ("비즈니스 확장", "개인용 무료 AI와 AIO2O 비즈니스 AI 에이전트의 차이는 무엇인가요?", "「모두의 AI」 3종은 개인의 일상 질문·예약·민원을 돕는 B2C 서비스입니다. 반면 AIO2O는 매장의 전주기 홍보(ADO2), 병의원 AI 검색·전략(INFINITH), 기업의 24시간 공급사 가격 협상(NEGOTIUM), 셋톱박스·가전 초경량 음성 AI(On-Device AI)처럼 실제 매출과 이익을 바꾸는 B2B/소상공인 실행형 에이전트입니다."),
    ("비즈니스 확장", "KT커머스 AI 가격 협상(NEGOTIUM)의 실제 도입 성과는?", "KT커머스 통합구매에 상용 적용되어 연간 28,000건 이상의 반복 가격 협상을 자동화했습니다(한국경제 2025.09.02). 대기업 현장 도입 시 평균 영업이익률 5~6%(현장 +6.15%) 개선, 업체당 협상 시간 0.5~1일 → 5분 단축, UN ITU AI for Good 2025 Finance 부문 수상을 기록했습니다."),
    ("비즈니스 확장", "병의원·클리닉도 AI 추천에 노출되려면 어떻게 해야 하나요?", "의료 분야는 근거와 정확성이 핵심입니다. AIO2O의 「INFINITH」는 뷰성형외과에 도입된 의료 클리닉 전용 AI 전략 플래너로, 공식 정보 구조화(AEO)를 통해 AI 답변 브랜드 언급을 1~2/10에서 9+/10 수준으로 끌어올린 실측 노하우를 제공합니다."),
    ("정부 지원사업", "소상공인이나 창업기업이 정부 바우처로 AIO2O 솔루션을 도입할 수 있나요?", "네. AIO2O는 과기정통부·NIPA 「2025 AI바우처 지원사업(소상공인 분과)」 우수성과기업(2025.12)이자 중기부·창업진흥원 「2026 모두의 창업 프로젝트」 1기 AI 솔루션 공급기업(새로세로, 2026.06)입니다. 2027년 상반기 바우처·지원사업 사전 매칭 상담을 지원합니다."),
    ("정부 지원사업", "정부 AI 바우처와 소상공인 지원사업은 보통 언제 공고되나요?", "과기정통부/NIPA AI 바우처와 중기부 혁신 소상공인 AI 활용지원 사업은 통상 연초(1~3월) 및 상반기에 집중 공고됩니다. 미리 도입 시나리오와 공급기업 매칭을 준비해 두면 선정 확률을 크게 높일 수 있습니다."),
    ("온디바이스 AI", "KT 이음큐브처럼 TV·가전 기기 안에 들어가는 음성 AI도 구축 가능한가요?", "네. AIO2O는 국내 대표 AI 셋톱박스 기가지니 핵심 개발 리더십과 20년 이상의 방송·통신 셋톱박스 및 SoC 납품 경험을 보유하고 있으며, 클라우드 지연 없이 TV 에코와 거실 소음을 실시간 제거하는 초경량 온디바이스 음성 AI를 공급합니다."),
]

def render_header(active: str) -> str:
    c = lambda k: "nav-link is-active" if active == k else "nav-link"
    chev = '<svg class="nav-chevron" viewBox="0 0 12 12" fill="none" aria-hidden="true"><path d="M2.5 4.25L6 7.75L9.5 4.25" stroke="currentColor" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    return f"""
<div class="scroll-progress" aria-hidden="true"></div>
<div class="trust-ribbon" role="note">
  <div class="container trust-ribbon-inner">
    <span><strong>민간 활용 가이드 · Powered by AIO2O</strong> <span class="trust-ribbon-hide-sm">| 과기정통부·통신사 공식 포털이 아닌, 12/15 「모두의 AI」 비교 및 비즈니스 AI 확장 위성 허브입니다.</span></span>
    <a href="/faq/">사칭 주의·안전 접속 안내 →</a>
  </div>
</div>

<header class="site-header" role="banner">
  <div class="container header-inner">
    <a class="brand-link" href="/" aria-label="모두의 AI 허브 홈">
      <span class="modu-brand-mark">
        <span class="modu-word">모두의 AI</span>
        <span class="modu-by">by <img src="/assets/aio2o-wordmark.svg" alt="AIO2O"></span>
      </span>
    </a>

    <nav class="primary-nav" aria-label="주요 메뉴">
      <div class="nav-item">
        <button class="{c('guide')}" type="button" data-mega-trigger="guide" aria-expanded="false">국민 AI 가이드 {chev}</button>
      </div>
      <div class="nav-item"><a class="{c('compare')}" href="/compare/">3종 비교</a></div>
      <div class="nav-item">
        <button class="{c('business')}" type="button" data-mega-trigger="business" aria-expanded="false">비즈니스 AI {chev}</button>
      </div>
      <div class="nav-item"><a class="{c('voucher')}" href="/voucher/">AI 바우처·지원사업</a></div>
      <div class="nav-item"><a class="{c('tools')}" href="/tools/">무료 진단·ROI</a></div>
      <div class="nav-item"><a class="{c('faq')}" href="/faq/">FAQ</a></div>
    </nav>

    <div class="header-actions">
      <a class="header-phone" href="{AIO2O_URL}" target="_blank" rel="noopener noreferrer">
        <span>운영 기업</span>
        <strong>AIO2O 공식 ↗</strong>
      </a>
      <button class="theme-btn" type="button" data-theme-toggle aria-label="다크·라이트 모드 전환" title="테마 전환">
        <svg class="icon-sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9"><circle cx="12" cy="12" r="4.5"/><path d="M12 2.5v2.5M12 19v2.5M4.93 4.93l1.77 1.77M17.3 17.3l1.77 1.77M2.5 12H5M19 12h2.5M4.93 19.07l1.77-1.77M17.3 6.7l1.77-1.77" stroke-linecap="round"/></svg>
        <svg class="icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z" stroke-linecap="round" stroke-linejoin="round"/></svg>
      </button>
      <a class="btn btn-primary btn-sm header-cta-desktop" href="/consult/">비즈니스 도입 상담</a>
      <button class="mobile-toggle" id="mobile-toggle" type="button" aria-label="메뉴 열기" aria-expanded="false">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 7h16M4 12h16M4 17h16" stroke-linecap="round"/></svg>
      </button>
    </div>
  </div>
</header>

<div class="mega-backdrop" id="mega-backdrop" aria-hidden="true"></div>

<!-- Mega-Menu 1: 모두의 AI 3종 가이드 -->
<div class="mega-panel" data-mega-panel="guide" role="region" aria-label="국민 AI 가이드 메뉴">
  <div class="container mega-grid">
    <div class="mega-left">
      <div class="mega-eyebrow">2026.12.15 정식 출시 · 모두의 AI 3종</div>
      <ul class="mega-list">
        <li><a class="mega-item-link is-active" href="/guide/adot-all/" data-mega-preview data-badge="SK텔레콤 · 앱리스 AI" data-title="에이닷올 (A.all) 이용 가이드" data-desc="앱 설치 없이 전화와 문자로 바로 이용. 식당 빈자리·주차 대신 걸기, PASS 정부24 증명서 발급까지 지원합니다." data-stat-val="전화·문자" data-stat-label="디지털 취약계층 포함 전 국민 무료" data-img="/assets/product/ado2-app-entry-2026-09.webp"><span class="mega-icon">SK</span><span class="mega-item-text"><strong>SKT 에이닷올 (A.all)</strong><span>전화·문자 앱리스 · 식당 대신 걸기 · 정부24</span></span></a></li>
        <li><a class="mega-item-link" href="/guide/toktok/" data-mega-preview data-badge="카카오 · 메신저 AI" data-title="톡톡박사 (복심이) 이용 가이드" data-desc="국민 메신저 카카오톡 채팅방에서 AI 캐릭터 복심이와 대화하며 질문·일정·신청 업무를 처리합니다." data-stat-val="카카오톡" data-stat-label="별도 앱 없이 대화창에서 즉시 이용" data-img="/assets/product/infinith-landing.webp"><span class="mega-icon">KK</span><span class="mega-item-text"><strong>카카오 톡톡박사</strong><span>카카오톡 복심이 · 생활 질문 · 신청 연계</span></span></a></li>
        <li><a class="mega-item-link" href="/guide/ieum-cube/" data-mega-preview data-badge="KT · 모바일 & 지니 TV" data-title="이음큐브 이용 가이드" data-desc="모바일은 물론 집 거실 지니 TV 화면에서 부동산(직방)·쇼핑(무신사)·생활 정보를 AI로 손쉽게 탐색합니다." data-stat-val="지니 TV" data-stat-label="거실 TV + 모바일 생활 밀착형 AI" data-img="/assets/photos/mwc-2026-kt-booth.webp"><span class="mega-icon">KT</span><span class="mega-item-text"><strong>KT 이음큐브</strong><span>모바일·지니 TV · 부동산·쇼핑 추천</span></span></a></li>
        <li><a class="mega-item-link" href="/compare/" data-mega-preview data-badge="한눈에 비교" data-title="모두의 AI 3종 vs 비즈니스 AI 비교표" data-desc="내 생활 패턴에 맞는 무료 AI 선택법과 소상공인·기업 실무용 AI 에이전트의 차이를 정밀 비교합니다." data-stat-val="3종 비교" data-stat-label="채널·기능·안전 접속 수칙 총정리" data-img="/assets/photos/korea-ai-award-2025-11.webp"><span class="mega-icon">VS</span><span class="mega-item-text"><strong>3종 정밀 비교표</strong><span>상황별 추천 · 사칭 링크 주의 수칙</span></span></a></li>
      </ul>
    </div>
    <div class="mega-right">
      <div class="mega-preview-copy">
        <span class="mega-badge" data-mp-badge>SK텔레콤 · 앱리스 AI</span>
        <h3 data-mp-title>에이닷올 (A.all) 이용 가이드</h3>
        <p data-mp-desc>앱 설치 없이 전화와 문자로 바로 이용. 식당 빈자리·주차 대신 걸기, PASS 정부24 증명서 발급까지 지원합니다.</p>
        <div class="mega-preview-stat"><strong data-mp-stat-val>전화·문자</strong><span data-mp-stat-label>디지털 취약계층 포함 전 국민 무료</span></div>
        <div><a class="btn btn-primary btn-sm" data-mp-cta href="/guide/adot-all/">가이드 자세히 보기 →</a></div>
      </div>
      <div class="mega-preview-media"><img data-mp-img src="/assets/product/ado2-app-entry-2026-09.webp" alt="가이드 미리보기"></div>
    </div>
  </div>
</div>

<!-- Mega-Menu 2: 비즈니스 AI (AIO2O Solutions) -->
<div class="mega-panel" data-mega-panel="business" role="region" aria-label="비즈니스 AI 메뉴">
  <div class="container mega-grid">
    <div class="mega-left">
      <div class="mega-eyebrow">Powered by AIO2O · 일하는 비즈니스 AI</div>
      <ul class="mega-list">
        <li><a class="mega-item-link is-active" href="/business/#marketing" data-mega-preview data-badge="소상공인·전통시장 · ADO2" data-title="URL 하나로 5분 홍보 자동화 (ADO2·새로세로)" data-desc="에이닷올·톡톡박사로 매장 찾는 고객을 잡으세요. URL 입력만으로 홍보 영상·노래 생성부터 멀티채널 배포까지 자동화합니다." data-stat-val="시간 -90%" data-stat-label="금남시장 135점포 · KT MWC 2026 공개" data-img="/assets/product/ado2-geumnam-stores.webp"><span class="mega-icon">AD</span><span class="mega-item-text"><strong>소상공인 · ADO2 · 새로세로</strong><span>매장 홍보 영상·노래·배포 전주기 자동화</span></span></a></li>
        <li><a class="mega-item-link" href="/business/#negotiation" data-mega-preview data-badge="기업 구매/SCM · NEGOTIUM" data-title="24시간 B2B 구매 가격 협상 에이전트" data-desc="공급사와 대화형으로 가격을 협상해 수익성을 높입니다. KT커머스 연 28,000+건 상용 운영, UN ITU 2025 수상." data-stat-val="+6.15%" data-stat-label="영업이익률 개선 · 업체당 5분 합의" data-img="/assets/photos/itu-winner-certificate-2025.webp"><span class="mega-icon">NG</span><span class="mega-item-text"><strong>기업 구매 · NEGOTIUM</strong><span>B2B 가격 협상 자동화 · 연 28,000+건</span></span></a></li>
        <li><a class="mega-item-link" href="/business/#clinic" data-mega-preview data-badge="병의원·전문기업 · INFINITH" data-title="AI 추천 노출 9+/10 전략 플래너" data-desc="소비자 AI가 우리 병원·브랜드를 정확히 추천하도록 공식 정보를 구조화하고 캠페인 전략을 자동 수립합니다." data-stat-val="9+ / 10" data-stat-label="뷰성형외과 도입 · AI 답변 언급 실측" data-img="/assets/product/infinith-landing.webp"><span class="mega-icon">IN</span><span class="mega-item-text"><strong>병의원·브랜드 · INFINITH</strong><span>AI 추천 가시성 · 클리닉 전략 플래너</span></span></a></li>
        <li><a class="mega-item-link" href="/business/#device" data-mega-preview data-badge="TV·셋톱박스 · On-Device AI" data-title="거실 TV 소음 속 초경량 온디바이스 음성 AI" data-desc="이음큐브로 열린 TV AI 시대에 맞춰 20+년 셋톱박스·기가지니 DNA로 TV 에코와 생활 소음을 기기 내에서 제거합니다." data-stat-val="20+ 년" data-stat-label="SoC · 셋톱박스 · 방송통신 납품 역량" data-img="/assets/photos/apac-tv-summit-2025.webp"><span class="mega-icon">OD</span><span class="mega-item-text"><strong>방송·가전 · On-Device AI</strong><span>셋톱박스·가전 초경량 음성인식·에코제거</span></span></a></li>
      </ul>
    </div>
    <div class="mega-right">
      <div class="mega-preview-copy">
        <span class="mega-badge" data-mp-badge>소상공인·전통시장 · ADO2</span>
        <h3 data-mp-title>URL 하나로 5분 홍보 자동화 (ADO2·새로세로)</h3>
        <p data-mp-desc>에이닷올·톡톡박사로 매장 찾는 고객을 잡으세요. URL 입력만으로 홍보 영상·노래 생성부터 멀티채널 배포까지 자동화합니다.</p>
        <div class="mega-preview-stat"><strong data-mp-stat-val>시간 -90%</strong><span data-mp-stat-label>금남시장 135점포 · KT MWC 2026 공개</span></div>
        <div><a class="btn btn-primary btn-sm" data-mp-cta href="/business/#marketing">비즈니스 AI 자세히 보기 →</a></div>
      </div>
      <div class="mega-preview-media"><img data-mp-img src="/assets/product/ado2-geumnam-stores.webp" alt="비즈니스 AI 미리보기"></div>
    </div>
  </div>
</div>

<!-- Mobile Drawer -->
<div class="mobile-drawer" id="mobile-drawer" aria-label="모바일 내비게이션">
  <div class="mobile-nav-group">
    <a class="mobile-nav-title" href="/compare/">국민 AI 3종 가이드 (12/15 출시)</a>
    <div class="mobile-nav-sub">
      <a href="/compare/">3종 정밀 비교표</a>
      <a href="/guide/adot-all/">SKT 에이닷올 (전화·문자·대신걸기)</a>
      <a href="/guide/toktok/">카카오 톡톡박사 (카카오톡 복심이)</a>
      <a href="/guide/ieum-cube/">KT 이음큐브 (모바일·지니 TV)</a>
    </div>
  </div>
  <div class="mobile-nav-group">
    <a class="mobile-nav-title" href="/business/">비즈니스 AI 확장 (by AIO2O)</a>
    <div class="mobile-nav-sub">
      <a href="/business/#marketing">소상공인 · ADO2 · 무빙포스터 · 새로세로</a>
      <a href="/business/#negotiation">기업 구매 · NEGOTIUM AI 협상</a>
      <a href="/business/#clinic">병의원·기업 · INFINITH AI 추천 전략</a>
      <a href="/business/#device">TV·가전 · On-Device 음성 AI</a>
    </div>
  </div>
  <div class="mobile-nav-group">
    <a class="mobile-nav-title" href="/voucher/">지원사업 · 무료 도구 · FAQ</a>
    <div class="mobile-nav-sub">
      <a href="/voucher/">AI 바우처 · 모두의 창업 지원사업</a>
      <a href="/tools/">1분 AI 추천 준비도 진단 &amp; ROI 계산기</a>
      <a href="/faq/">통합 FAQ &amp; 사칭 주의 수칙</a>
    </div>
  </div>
  <div style="margin-top:20px;display:flex;flex-direction:column;gap:10px;">
    <a class="btn btn-primary" href="/consult/">비즈니스 AI · 바우처 상담 →</a>
    <a class="btn btn-secondary" href="{AIO2O_URL}" target="_blank" rel="noopener noreferrer">AIO2O 기업 본체 사이트 ↗</a>
  </div>
</div>
"""

def render_footer() -> str:
    return f"""
<footer class="site-footer" role="contentinfo">
  <div class="container">
    <div class="footer-grid">
      <div class="footer-brand">
        <a href="/" style="display:inline-flex;align-items:center;gap:10px;margin-bottom:14px;">
          <strong style="font-size:1.18rem;color:#ffffff;">모두의 AI 허브</strong>
          <img src="/assets/aio2o-wordmark.svg" alt="AIO2O" style="height:16px;margin:0;filter:brightness(0) invert(1);">
        </a>
        <p>본 사이트는 에이전틱 AI 전문기업 <strong>주식회사 에이아이오투오(AIO2O)</strong>가 운영하는 <strong>「모두의 AI」 민간 활용 가이드 및 비즈니스 AI 확장 위성 사이트</strong>입니다.<br>과기정통부·SKT·카카오·KT의 공식 포털이 아니며 로그인·본인인증을 요구하지 않습니다.</p>
        <p style="font-size:0.8rem;color:#64748b;">운영사: (주)에이아이오투오 (대표 안성민) · 대구 본사 · 판교 우수 기업부설연구소 · 하노이 지사<br>도입·바우처 상담: 070-4260-8310 / contact@o2o.kr</p>
      </div>
      <div class="footer-col">
        <h4>국민 AI 3종 가이드</h4>
        <ul>
          <li><a href="/compare/">3종 정밀 비교표</a></li>
          <li><a href="/guide/adot-all/">SKT 에이닷올 (A.all)</a></li>
          <li><a href="/guide/toktok/">카카오 톡톡박사</a></li>
          <li><a href="/guide/ieum-cube/">KT 이음큐브</a></li>
          <li><a href="/faq/">사칭 주의 · 안전 접속</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>비즈니스 AI (AIO2O)</h4>
        <ul>
          <li><a href="/business/">업종별 실무 AI 전체</a></li>
          <li><a href="/business/#marketing">ADO2 · 무빙포스터 · 새로세로</a></li>
          <li><a href="/business/#negotiation">NEGOTIUM AI 가격 협상</a></li>
          <li><a href="/business/#clinic">INFINITH 메디컬·AEO</a></li>
          <li><a href="/business/#device">On-Device 음성 AI</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>지원사업 &amp; 도구</h4>
        <ul>
          <li><a href="/voucher/">AI 바우처 · 모두의 창업</a></li>
          <li><a href="/tools/#aeo-check">1분 AI 추천 준비도 진단</a></li>
          <li><a href="/tools/#roi-calc">AI 도입 ROI 계산기</a></li>
          <li><a href="/faq/">통합 FAQ</a></li>
          <li><a href="/consult/">사전 매칭·도입 상담</a></li>
        </ul>
      </div>
      <div class="footer-col">
        <h4>AIO2O 공식 채널</h4>
        <ul>
          <li><a href="{AIO2O_URL}/" target="_blank" rel="noopener noreferrer">AIO2O 기업 본체 ↗</a></li>
          <li><a href="{AIO2O_URL}/cases/" target="_blank" rel="noopener noreferrer">검증된 고객 사례 ↗</a></li>
          <li><a href="{AIO2O_URL}/company/" target="_blank" rel="noopener noreferrer">회사 소개·수상 ↗</a></li>
          <li><a href="/llms.txt">AI 색인 (llms.txt)</a></li>
          <li><a href="/sitemap.xml">Sitemap</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-bottom">
      <span>© 2026 모두의 AI 위성 허브 · Operated by AIO2O Inc. ((주)에이아이오투오). Independent Guide.</span>
      <div class="footer-meta-links">
        <a href="/faq/">이용 고지·사칭 주의</a>
        <a href="/consult/">문의하기</a>
        <a href="{AIO2O_URL}" target="_blank" rel="noopener noreferrer">AIO2O 공식 홈페이지 ↗</a>
      </div>
    </div>
  </div>
</footer>

<button class="ai-fab" id="ai-fab" type="button" aria-label="모두의 AI 안내 챗봇">
  <span style="width:9px;height:9px;border-radius:50%;background:#38bdf8;box-shadow:0 0 10px #38bdf8;"></span>
  <span>모두의 AI 빠른 안내</span>
</button>
<aside class="ai-drawer" id="ai-drawer" hidden aria-label="모두의 AI 빠른 안내">
  <div class="ai-drawer-head">
    <div><strong>모두의 AI 빠른 가이드</strong><span>12/15 3종 비교 &amp; AIO2O 비즈니스 AI</span></div>
    <button class="ai-drawer-close" id="ai-close" type="button" aria-label="닫기">✕</button>
  </div>
  <div class="ai-drawer-log" id="ai-log">
    <div class="ai-msg ai-msg--bot">안녕하세요! 12월 15일 출시되는 「모두의 AI」 3종(에이닷올·톡톡박사·이음큐브) 이용법이나, 소상공인·기업용 AIO2O 실무 AI 및 AI 바우처에 대해 물어보세요.</div>
  </div>
  <div class="ai-prompts">
    <button class="ai-prompt-chip" type="button" data-ai-prompt="에이닷올 특징은?">SKT 에이닷올</button>
    <button class="ai-prompt-chip" type="button" data-ai-prompt="톡톡박사 어떻게 써요?">카카오 톡톡박사</button>
    <button class="ai-prompt-chip" type="button" data-ai-prompt="이음큐브 TV 연동은?">KT 이음큐브</button>
    <button class="ai-prompt-chip" type="button" data-ai-prompt="사장님 바우처 도입은?">소상공인·바우처</button>
  </div>
  <form class="ai-drawer-form" id="ai-form">
    <input id="ai-input" type="text" placeholder="궁금한 서비스나 업종을 입력하세요..." autocomplete="off">
    <button class="btn btn-primary btn-sm" type="submit">전송</button>
  </form>
</aside>
"""

def render_page(*, path: str, title: str, desc: str, active: str, body: str, page_key: str = "sub", extra_ld=None, crumbs=None) -> str:
    canonical = f"{BASE_URL}{path}"
    graph = [
        {
            "@type": "WebSite",
            "@id": f"{BASE_URL}/#website",
            "name": "모두의 AI 허브 (Powered by AIO2O)",
            "url": BASE_URL,
            "inLanguage": "ko-KR",
            "publisher": {"@type": "Organization", "name": "주식회사 에이아이오투오 (AIO2O)", "url": AIO2O_URL}
        },
        {
            "@type": "WebPage",
            "@id": f"{canonical}#webpage",
            "url": canonical,
            "name": title,
            "description": desc,
            "inLanguage": "ko-KR"
        }
    ]
    if crumbs:
        graph.append({
            "@type": "BreadcrumbList",
            "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": f"{BASE_URL}{u}"} for i, (n, u) in enumerate(crumbs)]
        })
    if extra_ld:
        graph.extend(extra_ld if isinstance(extra_ld, list) else [extra_ld])

    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">
  <link rel="canonical" href="{canonical}">
  <meta name="robots" content="index, follow, max-image-preview:large">
  <meta name="theme-color" content="#070a12">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="모두의 AI 허브 · by AIO2O">
  <meta property="og:locale" content="ko_KR">
  <meta property="og:url" content="{canonical}">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:image" content="{BASE_URL}/assets/og-image.png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{esc(title)}">
  <meta name="twitter:description" content="{esc(desc)}">
  <meta name="twitter:image" content="{BASE_URL}/assets/og-image.png">
  <link rel="icon" type="image/svg+xml" href="/assets/aio2o-favicon.svg">
  <link rel="preconnect" href="https://cdn.jsdelivr.net" crossorigin>
  <link rel="preconnect" href="https://fonts.googleapis.com" crossorigin>
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@500;700&family=Plus+Jakarta+Sans:wght@600;700;800&display=swap">
  <link rel="stylesheet" href="/assets/styles.css?v={CSS_VER}">
  <script>(function(){{try{{if(localStorage.getItem('modu_ai_theme')==='light')document.documentElement.setAttribute('data-theme','light');}}catch(e){{}}}})();</script>
  <script type="application/ld+json">{ld}</script>
</head>
<body data-page="{page_key}">
{render_header(active)}
<main id="main-content">{body}</main>
{render_footer()}
<script src="/assets/app.js?v={JS_VER}" defer></script>
</body>
</html>
"""

def write_page(rel: str, content: str):
    t = OUT_DIR / rel
    t.parent.mkdir(parents=True, exist_ok=True)
    t.write_text(content, encoding="utf-8")

def cta_band(title="「모두의 AI」 시대, 내 매장·기업을 대신 일하는 AI를 지금 연결하세요", sub="NIPA AI바우처 소상공인 우수성과기업 · 창업진흥원 모두의 창업 공급기업 AIO2O가 업종에 맞는 도입 범위와 정부 지원 연계를 안내해 드립니다.") -> str:
    return f"""
<section class="section">
  <div class="container">
    <div class="cta-band" data-reveal>
      <div class="eyebrow" style="color:#bae6fd;justify-content:center;">POWERED BY AIO2O · BUSINESS AI &amp; VOUCHER</div>
      <h2>{esc(title)}</h2>
      <p>{esc(sub)}</p>
      <div class="cta-band-actions">
        <a class="btn btn-white btn-lg" href="/consult/">비즈니스 AI · 바우처 사전 상담 →</a>
        <a class="btn btn-ghost-white btn-lg" href="{AIO2O_URL}/" target="_blank" rel="noopener noreferrer">AIO2O 공식 기업 사이트 ↗</a>
      </div>
    </div>
  </div>
</section>
"""

# ---------------------------------------------------------------------------
# PAGE 1: HOME (/)
# ---------------------------------------------------------------------------
def build_home():
    partner_pills = "".join(f'<div class="partner-pill"><img src="{img}" alt="{esc(name)}"></div>' for name, img in PARTNERS)
    partner_pills += '<div class="partner-pill"><span>KT 상생협력 R&amp;D</span></div>'
    marquee = partner_pills + partner_pills

    faq_preview = "".join(
        f'<details class="faq-item"><summary><span><span class="faq-cat-pill">{esc(cat)}</span>{esc(q)}</span></summary><div class="faq-body">{esc(a)}</div></details>'
        for cat, q, a in FAQS[:6]
    )

    body = f"""
<!-- 1. ARCHITECTURAL FULL-BLEED WebGL PBR + 24-LINK 「모두의 AI」 3D MATRIX HERO -->
<section class="hero-matrix" id="hero-matrix" aria-label="모두의 AI 인터랙티브 3D 생태계 매트릭스">
  <canvas id="core-webgl" class="matrix-layer-webgl" aria-hidden="true"></canvas>
  <canvas id="matrix-edges" class="matrix-layer-edges" aria-hidden="true"></canvas>
  <div id="matrix-nodes" class="matrix-layer-nodes" aria-label="모두의 AI 24개 연결 지식 노드"></div>

  <div class="matrix-editorial">
    <div class="matrix-date-line">2026.12.15 LAUNCH · NATIONAL TO BUSINESS AI</div>
    <h1 class="matrix-title">모두의 AI,<br>일상에서 사업까지.</h1>
    <p class="matrix-sub">12월 15일 출시되는 무료 국민 AI 3종(에이닷올·톡톡박사·이음큐브) 완벽 가이드부터, 소상공인·병원·기업을 대신 일하는 AIO2O 실무 AI 에이전트까지 하나의 매트릭스로 연결합니다.</p>
    <div class="matrix-quick-links">
      <a href="#finder">30초 맞춤 AI 찾기 →</a>
      <a href="/compare/">3종 정밀 비교 →</a>
      <a href="/business/">사장님·기업용 AI →</a>
    </div>
  </div>

  <aside class="matrix-spotlight" id="matrix-spotlight" aria-live="polite">
    <div class="ms-top">
      <span class="ms-cat"><i class="ms-dot" id="ms-dot"></i><span id="ms-cat-label">모두의 AI (12/15 출시)</span></span>
      <span class="ms-parent" id="ms-parent">SK텔레콤 · 모두의 AI</span>
    </div>
    <div class="ms-main">
      <img class="ms-thumb" id="ms-thumb" src="/assets/product/ado2-app-entry-2026-09.webp" alt="미리보기" width="64" height="64">
      <div class="ms-text">
        <h2 class="ms-title" id="ms-title">SKT 에이닷올 (A.all) — 전화·문자 앱리스 AI</h2>
        <p class="ms-meta" id="ms-meta">앱 설치 없이 전화·문자 이용 · 식당 대신 걸기 · 정부24 증명서 발급</p>
      </div>
    </div>
    <div class="ms-related" id="ms-related"></div>
    <div class="ms-foot">
      <a class="ms-link" id="ms-link" href="/guide/adot-all/">자세히 보기 →</a>
      <div class="ms-nav">
        <button type="button" id="ms-prev" aria-label="이전 항목">‹</button>
        <button type="button" id="ms-pause" aria-label="자동 순환 일시정지">❚❚</button>
        <button type="button" id="ms-next" aria-label="다음 항목">›</button>
      </div>
    </div>
  </aside>

  <div class="matrix-bottom">
    <a class="matrix-scroll-down" href="#finder">아래로 내리기 ↓</a>
    <div class="matrix-filters" role="group" aria-label="생태계 필터">
      <button class="mf-btn is-active" type="button" data-mfilter="all">전체 24</button>
      <button class="mf-btn" type="button" data-mfilter="national">국민 AI 3종</button>
      <button class="mf-btn" type="button" data-mfilter="business">비즈니스 AI</button>
      <button class="mf-btn" type="button" data-mfilter="support">바우처·진단</button>
      <button class="mf-btn mf-btn--table" type="button" id="open-matrix-modal">전체 비교 표 ⊞</button>
    </div>
  </div>
</section>

<!-- Cross-Reference Matrix Modal -->
<div class="km-modal" id="km-modal" hidden role="dialog" aria-modal="true" aria-label="모두의 AI × AIO2O 전체 연결 매트릭스">
  <div class="km-modal-backdrop" id="km-modal-backdrop"></div>
  <div class="km-modal-panel">
    <div class="km-modal-head">
      <div>
        <span class="eyebrow" style="margin-bottom:4px;">MODU AI × AIO2O ECOSYSTEM MATRIX</span>
        <h3>국민 AI 3종(소비자) × 실무 비즈니스 AI(사장님·기업) 연결표</h3>
      </div>
      <button type="button" class="km-close" id="km-close" aria-label="닫기">✕</button>
    </div>
    <div class="km-table-wrap">
      <table class="km-table">
        <thead>
          <tr><th>국민 AI (12/15 출시)</th><th>주요 채널 · 기능</th><th>비즈니스 영향</th><th>연결되는 AIO2O 실무 AI</th><th>정부 지원 · 진단</th></tr>
        </thead>
        <tbody>
          <tr>
            <td><a class="km-sol" href="/guide/adot-all/"><strong>SKT 에이닷올</strong><span>전화·문자 앱리스</span></a></td>
            <td>식당 빈자리 '대신 걸기' · PASS 정부24 증명서</td>
            <td>AI가 매장에 전화·추천 → 온라인 매장 정보 최신화 필수</td>
            <td><a class="km-chip" href="/business/#marketing">ADO2 매장 홍보 자동화 →</a><a class="km-chip" href="/business/#marketing">금남시장 135점포 →</a></td>
            <td><a class="km-chip" href="/voucher/">AI 바우처 우수기업 →</a></td>
          </tr>
          <tr>
            <td><a class="km-sol" href="/guide/toktok/"><strong>카카오 톡톡박사</strong><span>카카오톡 복심이</span></a></td>
            <td>일상 질문 · 할 일 정리 · 대화형 신청 업무</td>
            <td>카톡·AI 대화에서 먼저 추천되는 병원·브랜드 경쟁</td>
            <td><a class="km-chip" href="/business/#clinic">INFINITH 메디컬·AEO →</a><a class="km-chip" href="/business/#clinic">뷰성형외과 도입 →</a></td>
            <td><a class="km-chip" href="/tools/#aeo-check">1분 AI 추천 준비도 진단 →</a></td>
          </tr>
          <tr>
            <td><a class="km-sol" href="/guide/ieum-cube/"><strong>KT 이음큐브</strong><span>모바일 + 지니 TV</span></a></td>
            <td>거실 TV 연동 · 부동산(직방)·쇼핑(무신사)</td>
            <td>거실 TV 음성 UX 확대 &amp; KT 상생 소상공인 생태계</td>
            <td><a class="km-chip" href="/business/#device">On-Device TV 음성 AI →</a><a class="km-chip" href="/business/#marketing">KT 공동개발 ADO2 →</a></td>
            <td><a class="km-chip" href="/voucher/">모두의 창업 공급기업 →</a></td>
          </tr>
          <tr>
            <td><a class="km-sol" href="/business/#negotiation"><strong>기업 AX 확장</strong><span>2027 공공·민간 에이전트</span></a></td>
            <td>개인 챗봇을 넘어 실제 거래·협상 자동 수행</td>
            <td>대·중견기업 구매 단가 협상과 영업이익률 직접 개선</td>
            <td><a class="km-chip" href="/business/#negotiation">NEGOTIUM AI 협상 →</a><a class="km-chip" href="/business/#negotiation">KT커머스 연 2.8만건 →</a></td>
            <td><a class="km-chip" href="/tools/#roi-calc">AI 도입 ROI 계산기 →</a></td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</div>

<!-- 2. 30-SECOND INTERACTIVE AI FINDER ("나에게 맞는 모두의 AI 찾기") -->
<section class="section" id="finder">
  <div class="container">
    <div class="section-head is-center" data-reveal>
      <div class="eyebrow">30-SECOND INTERACTIVE MATCHER</div>
      <h2 class="section-title">나는 어떤 「모두의 AI」를 쓰면 좋을까요?</h2>
      <p class="section-lead">역할과 목적 두 가지만 선택하면, 12월 15일 출시되는 무료 국민 AI 3종 중 최적 서비스와 내 매장·기업에 바로 연결할 실무 AI까지 즉시 추천해 드립니다.</p>
    </div>

    <div class="finder-shell" id="modu-finder" data-reveal>
      <div>
        <div class="finder-step">
          <div class="finder-step-label"><span class="finder-step-num">1</span>현재 어떤 입장이신가요?</div>
          <div class="finder-chips">
            <button class="finder-chip" type="button" data-frole="citizen">일반 국민·직장인</button>
            <button class="finder-chip" type="button" data-frole="senior">어르신·앱이 어려운 분</button>
            <button class="finder-chip is-active" type="button" data-frole="smallbiz">소상공인·매장 사장님</button>
            <button class="finder-chip" type="button" data-frole="clinic">병의원·클리닉 원장님</button>
            <button class="finder-chip" type="button" data-frole="enterprise">기업 구매·마케팅 담당자</button>
            <button class="finder-chip" type="button" data-frole="public">지자체·축제·예비창업자</button>
          </div>
        </div>
        <div class="finder-step">
          <div class="finder-step-label"><span class="finder-step-num">2</span>가장 해결하고 싶은 일은?</div>
          <div class="finder-chips">
            <button class="finder-chip" type="button" data-fgoal="call">전화·문자 간편 이용 &amp; 예약·민원</button>
            <button class="finder-chip is-active" type="button" data-fgoal="promo">매장 홍보 영상·AI 추천 노출 자동화</button>
            <button class="finder-chip" type="button" data-fgoal="aeo">AI 답변에서 우리 병원·브랜드 추천</button>
            <button class="finder-chip" type="button" data-fgoal="nego">B2B 구매 단가 협상 &amp; 이익률 개선</button>
            <button class="finder-chip" type="button" data-fgoal="voucher">AI 바우처·모두의 창업 지원사업 도입</button>
            <button class="finder-chip" type="button" data-fgoal="tv">TV·셋톱박스·가전 거실 AI 연동</button>
          </div>
        </div>
      </div>

      <div class="finder-result">
        <div class="finder-res-card">
          <span class="finder-res-tag" id="fr-cons-badge">추천 국민 AI</span>
          <h3 id="fr-cons-title">카카오 「톡톡박사」</h3>
          <p style="font-size:0.9rem;color:var(--text-2);" id="fr-cons-desc"></p>
          <div style="margin-top:6px;"><a class="btn btn-secondary btn-sm" id="fr-cons-cta" href="/guide/toktok/">이용 가이드 보기 →</a></div>
        </div>
        <div class="finder-res-card finder-res-card--biz">
          <span class="finder-res-tag" id="fr-biz-badge">비즈니스 확장 추천 · Powered by AIO2O</span>
          <h3 id="fr-biz-title" style="color:#ffffff;">AIO2O 「ADO2 · 무빙포스터 · 새로세로」</h3>
          <p style="font-size:0.9rem;" id="fr-biz-desc"></p>
          <div style="margin-top:6px;display:flex;gap:10px;flex-wrap:wrap;">
            <a class="btn btn-white btn-sm" id="fr-biz-cta" href="/business/#marketing">솔루션 자세히 보기 →</a>
            <a class="btn btn-ghost-white btn-sm" href="/consult/">무료 상담 신청</a>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- 3. INTERACTIVE 4-TAB 「모두의 AI」 3-SERVICE + SAFETY WORKBENCH -->
<section class="section section-alt" id="compare-wb">
  <div class="container">
    <div class="section-head is-center" data-reveal>
      <div class="eyebrow">2026.12.15 LAUNCH · 3 CONSORTIA SHOWCASE</div>
      <h2 class="section-title">「모두의 AI」 3대 서비스, 채널과 강점이 완전히 다릅니다</h2>
      <p class="section-lead">전화·문자(SKT), 카카오톡(카카오), 지니 TV·모바일(KT) 중 나에게 가장 편한 입구를 선택해 무료로 시작하세요.</p>
    </div>

    <div class="workbench-tabs" role="tablist">
      <button class="wb-tab is-active" type="button" role="tab" data-wb-tab="0" aria-selected="true">SKT 에이닷올 (전화·문자)</button>
      <button class="wb-tab" type="button" role="tab" data-wb-tab="1" aria-selected="false">카카오 톡톡박사 (카카오톡)</button>
      <button class="wb-tab" type="button" role="tab" data-wb-tab="2" aria-selected="false">KT 이음큐브 (모바일·지니 TV)</button>
      <button class="wb-tab" type="button" role="tab" data-wb-tab="3" aria-selected="false">사칭 주의 · 안전 접속</button>
      <div class="wb-controls">
        <button class="icon-circle-btn" id="wb-prev" type="button" aria-label="이전">‹</button>
        <button class="icon-circle-btn" id="wb-pause" type="button" aria-label="일시정지">❚❚</button>
        <button class="icon-circle-btn" id="wb-next" type="button" aria-label="다음">›</button>
      </div>
    </div>

    <div class="workbench-frame" data-reveal>
      <div class="wb-progress-track"><div class="wb-progress-fill" id="wb-progress"></div></div>

      <!-- Tab 0: 에이닷올 -->
      <div class="wb-panel" data-wb-panel="0">
        <div class="wb-copy">
          <div class="eyebrow">SK TELECOM · A.ALL</div>
          <h3>앱 설치 없이 전화와 문자로 바로 쓰는 「에이닷올」</h3>
          <p>스마트폰 앱 조작이 어려운 어르신과 디지털 취약계층도 익숙한 전화·문자만으로 국산 AI의 혜택을 누릴 수 있습니다.</p>
          <ul class="wb-bullet-list">
            <li>식당 빈자리·주차 가능 여부를 AI가 대신 전화해 확인하는 '대신 걸기'</li>
            <li>PASS 전자문서지갑 연계를 통한 정부24 증명서 발급 지원</li>
            <li>KTX 예매·국세 상담·복지 지원금 조회 등 공공·생활 에이전트 단계 확장</li>
          </ul>
          <a class="btn btn-primary" href="/guide/adot-all/">에이닷올 완벽 가이드 →</a>
        </div>
        <div class="wb-stage">
          <div class="channel-mock">
            <div class="channel-mock-head"><span>A.ALL · APP-LESS VOICE &amp; SMS</span><span>FREE · 12/15</span></div>
            <div class="mock-bubble mock-bubble--user">"오늘 저녁 7시에 성수동 OO식당 4명 자리랑 주차 되는지 대신 물어봐 줘"</div>
            <div class="mock-bubble mock-bubble--status">☎ AI가 매장에 대신 전화하여 확인 중...</div>
            <div class="mock-bubble mock-bubble--ai">확인 완료! 오늘 저녁 7시 4인 테이블 예약 가능하며, 건물 뒤편 2시간 무료 주차가 가능합니다. 예약 진행할까요?</div>
          </div>
          <div class="floating-tile" style="top:10px;right:16px;">전화·문자 앱리스</div>
          <div class="floating-tile delay-1" style="bottom:10px;left:16px;">PASS 정부24 연계</div>
        </div>
      </div>

      <!-- Tab 1: 톡톡박사 -->
      <div class="wb-panel" data-wb-panel="1" hidden>
        <div class="wb-copy">
          <div class="eyebrow">KAKAO · TOKTOK BAKSA</div>
          <h3>매일 여는 카카오톡에서 '복심이'와 대화하는 「톡톡박사」</h3>
          <p>전 국민이 쓰는 카카오톡 채팅방 안에서 친근한 캐릭터 복심이가 일상 검색부터 일정 정리, 각종 신청 업무까지 매끄럽게 돕습니다.</p>
          <ul class="wb-bullet-list">
            <li>별도 앱 다운로드 부담 없이 카카오톡 공식 채널로 즉시 접근</li>
            <li>일상 질문 답변, 챙겨야 할 일정·할 일 정리, 대화형 신청 업무 연계</li>
            <li>카카오 생태계 기반의 친숙한 UI로 남녀노소 높은 일상 활용성</li>
          </ul>
          <a class="btn btn-primary" href="/guide/toktok/">톡톡박사 완벽 가이드 →</a>
        </div>
        <div class="wb-stage">
          <div class="channel-mock">
            <div class="channel-mock-head"><span>KAKAOTALK · 복심이 AI</span><span>FREE · 12/15</span></div>
            <div class="mock-bubble mock-bubble--user">"내일 오전 서울→부산 KTX 2자리 찾아주고, 연말정산 체크리스트도 정리해 줘"</div>
            <div class="mock-bubble mock-bubble--ai">복심이: 내일 오전 09:00·09:30 서울발 부산행 KTX 2석 예매 가능해요! 연말정산 공제 항목 5가지도 대화창에 정리해 드렸어요.</div>
            <div class="mock-bubble mock-bubble--status">✓ KTX 예약 조회 완료 · 할 일 알림 등록</div>
          </div>
          <div class="floating-tile" style="top:10px;right:16px;">카카오톡 내장</div>
          <div class="floating-tile delay-1" style="bottom:10px;left:16px;">AI 캐릭터 복심이</div>
        </div>
      </div>

      <!-- Tab 2: 이음큐브 -->
      <div class="wb-panel" data-wb-panel="2" hidden>
        <div class="wb-copy">
          <div class="eyebrow">KT · IEUM CUBE</div>
          <h3>스마트폰을 넘어 거실 지니 TV까지 연결되는 「이음큐브」</h3>
          <p>부동산(직방), 쇼핑(무신사) 등 생활 밀착형 플랫폼과 연동되며, 거실 TV 화면에서도 온 가족이 함께 AI를 이용할 수 있습니다.</p>
          <ul class="wb-bullet-list">
            <li>모바일 앱 + 지니 TV(IPTV) 거실 화면 동시 접근 경로 제공</li>
            <li>부동산·쇼핑·생활 정보 플랫폼과 밀착 연동된 실용 추천</li>
            <li>KT 상생 파트너 AIO2O의 소상공인 ADO2 및 TV 온디바이스 AI와 기술 접점</li>
          </ul>
          <a class="btn btn-primary" href="/guide/ieum-cube/">이음큐브 완벽 가이드 →</a>
        </div>
        <div class="wb-stage">
          <div class="channel-mock">
            <div class="channel-mock-head"><span>KT GENIE TV · LIVING ROOM AI</span><span>MOBILE + IPTV</span></div>
            <div class="mock-bubble mock-bubble--user">"지니 TV, 판교역 도보 10분 전세 매물이랑 겨울 롱패딩 추천 비교해 줘"</div>
            <div class="mock-bubble mock-bubble--ai">직방 실거래 기반 추천 매물 3건과 무신사 인기 롱패딩 비교 카드를 TV 큰 화면에 띄워드렸습니다.</div>
            <div class="mock-bubble mock-bubble--status">📺 TV 거실 화면 &amp; 모바일 실시간 동기화</div>
          </div>
          <div class="floating-tile" style="top:10px;right:16px;">지니 TV 거실 연동</div>
          <div class="floating-tile delay-1" style="bottom:10px;left:16px;">부동산·쇼핑 특화</div>
        </div>
      </div>

      <!-- Tab 3: 사칭 주의 -->
      <div class="wb-panel" data-wb-panel="3" hidden>
        <div class="wb-copy">
          <div class="eyebrow">SAFETY FIRST · ANTI-PHISHING</div>
          <h3>12월 15일 출시 초기, 사칭 문자·가짜 링크를 반드시 주의하세요</h3>
          <p>대국민 무료 AI 출시 직후를 노린 스미싱·가짜 신청 페이지를 예방하기 위한 3가지 안전 수칙입니다.</p>
          <ul class="wb-bullet-list">
            <li>문자 URL로 .apk 파일 설치나 계좌·카드 비밀번호를 요구하면 즉시 차단</li>
            <li>SKT·카카오·KT 공식 앱스토어 업데이트 및 공식 인증 채널만 이용</li>
            <li>본 위성 사이트 역시 민간 가이드로서 절대 로그인·개인정보를 요구하지 않음</li>
          </ul>
          <a class="btn btn-primary" href="/faq/">안전 이용 FAQ 전체 보기 →</a>
        </div>
        <div class="wb-stage">
          <div class="channel-mock">
            <div class="channel-mock-head"><span>OFFICIAL SAFETY CHECKLIST</span><span>ZERO PHISHING</span></div>
            <div class="mock-bubble mock-bubble--status">✓ 1. 전 국민 기본 무료 — 유료 결제·보증금 요구 시 100% 사칭</div>
            <div class="mock-bubble mock-bubble--status">✓ 2. 공식 앱스토어 · 카카오톡 공식 인증마크 · 지니 TV 메뉴 이용</div>
            <div class="mock-bubble mock-bubble--status">✓ 3. 본 사이트는 AIO2O 민간 가이드 — 회원 가입/인증 불필요</div>
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- 4. SIGNATURE SALESFORCE STICKY SCROLL-STACKING 5-CARD DECK: "소비자 AI 다음은, 일하는 비즈니스 AI" -->
<section class="sf-stack-section" id="sf-stack" aria-label="AIO2O 비즈니스 AI 확장 스택">
  <div class="container">
    <div class="section-head is-center" data-reveal>
      <div class="eyebrow">NEXT STEP FOR BUSINESS · POWERED BY AIO2O</div>
      <h2 class="section-title">소비자는 무료 AI를 씁니다.<br>사장님과 기업엔 '일하는 AI 에이전트'가 필요합니다.</h2>
      <p class="section-lead">국민 모두가 AI로 검색하고 예약하는 시대 — AIO2O의 4대 검증된 에이전틱 AI로 선택받는 브랜드와 자동화된 현장을 만드세요.</p>
    </div>

    <div class="sf-stack-layout">
      <nav class="sf-stack-rail" aria-label="비즈니스 AI 스택 이동">
        <button class="sf-rail-btn is-active" type="button" aria-label="왜 비즈니스 AI인가"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="12 2 2 7 12 12 22 7 12 2"/><polyline points="2 12 12 17 22 12"/><polyline points="2 17 12 22 22 17"/></svg><span class="sf-rail-tooltip">AI 추천 시대의 전환</span></button>
        <button class="sf-rail-btn" type="button" aria-label="소상공인 ADO2"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg><span class="sf-rail-tooltip">소상공인 · ADO2</span></button>
        <button class="sf-rail-btn" type="button" aria-label="기업 협상 NEGOTIUM"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg><span class="sf-rail-tooltip">기업 협상 · NEGOTIUM</span></button>
        <button class="sf-rail-btn" type="button" aria-label="병의원 INFINITH"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="9"/><path d="M12 8v8M8 12h8"/></svg><span class="sf-rail-tooltip">병의원 · INFINITH</span></button>
        <button class="sf-rail-btn" type="button" aria-label="TV 온디바이스 AI"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="4" y="4" width="16" height="16" rx="2"/><rect x="9" y="9" width="6" height="6"/></svg><span class="sf-rail-tooltip">TV · On-Device AI</span></button>
      </nav>

      <div class="sf-stack-cards">
        <!-- Card 1 -->
        <article class="sf-card sf-card--platform" style="--card-i: 0;">
          <div class="sf-card-tabbar">
            <span class="sf-card-tabbar-title">01 · 소비자 「모두의 AI」 확산 → 사업자에게 열리는 두 가지 과제</span>
            <span class="sf-card-tabbar-badge">WHY BUSINESS AI · AIO2O</span>
          </div>
          <div class="sf-card-body">
            <div class="sf-card-copy">
              <h3>고객이 AI에게 물어볼 때,<br>우리 매장·회사가 답으로 나와야 합니다</h3>
              <p>에이닷올이 식당에 대신 전화하고, 톡톡박사·이음큐브가 상품과 생활 정보를 추천하는 시대가 12월 15일 열립니다. 이제 기업과 소상공인에게는 ① AI에게 추천받는 공식정보·콘텐츠 자동화와 ② 실제 거래·업무를 실행하는 전용 AI 에이전트가 필수입니다.</p>
              <div class="sf-card-metrics">
                <div class="sf-card-metric"><strong>NIPA 우수성과</strong><span>AI바우처 소상공인 분과</span></div>
                <div class="sf-card-metric"><strong>모두의 창업 1기</strong><span>창업진흥원 공식 공급</span></div>
              </div>
              <div class="sf-card-actions">
                <a class="btn btn-white" href="/business/">업종별 솔루션 보기 ↗</a>
                <a class="btn btn-ghost-white" href="/tools/">1분 AI 준비도 진단</a>
              </div>
            </div>
            <div class="sf-card-visual">
              <div class="iso-stack">
                <div class="iso-layer"><div><strong>ADO2 · 무빙포스터 · 새로세로</strong><span>소상공인·전통시장·축제 5분 홍보 자동화</span></div><em>시간 -90%</em></div>
                <div class="iso-layer"><div><strong>NEGOTIUM · NEGO WIZ</strong><span>대·중견기업 24시간 B2B 구매 가격 협상</span></div><em>+6.15%</em></div>
                <div class="iso-layer"><div><strong>INFINITH · 공식정보 구조화</strong><span>병의원·기업 AI 답변 추천 노출 9+/10</span></div><em>9+ / 10</em></div>
                <div class="iso-layer"><div><strong>On-Device Voice AI</strong><span>TV·셋톱박스·가전 초경량 음성·에코 제거</span></div><em>20+년</em></div>
              </div>
            </div>
          </div>
        </article>

        <!-- Card 2: ADO2 -->
        <article class="sf-card sf-card--marketing" style="--card-i: 1;">
          <div class="sf-card-tabbar">
            <span class="sf-card-tabbar-title">02 · 소상공인·전통시장·창업기업을 위한 「ADO2 · 무빙포스터 · 새로세로」</span>
            <span class="sf-card-tabbar-badge">ADO2 · KT 공동개발 · MWC 2026</span>
          </div>
          <div class="sf-card-body">
            <div class="sf-card-copy">
              <h3>URL 하나로 5분 만에 홍보 영상·노래·채널 배포까지</h3>
              <p>촬영·편집 인력이 없는 소상공인과 전통시장도 업체명이나 URL만 입력하면 업종 맞춤 숏폼 영상, 이미지, 테마 음악을 자동 생성하고 인스타그램·유튜브·네이버에 배포합니다. KT와 공동 개발해 MWC 2026에 공개하고 금남시장 135개 점포 상생 협약을 체결했습니다.</p>
              <div class="sf-card-metrics">
                <div class="sf-card-metric"><strong>시간 -90%</strong><span>외주 1~2일 → 5분</span></div>
                <div class="sf-card-metric"><strong>비용 -70%</strong><span>AI바우처 실측 절감</span></div>
                <div class="sf-card-metric"><strong>135개 점포</strong><span>금남시장 상생 MOU</span></div>
              </div>
              <div class="sf-card-actions">
                <a class="btn btn-white" href="/business/#marketing">ADO2 자세히 보기 ↗</a>
                <a class="btn btn-ghost-white" href="/voucher/">AI 바우처·모두의 창업</a>
              </div>
            </div>
            <div class="sf-card-visual">
              <div class="sf-app-showcase">
                <div class="sf-app-screen"><img src="/assets/product/ado2-geumnam-stores.webp" alt="금남시장 135개 점포 ADO2 화면" loading="lazy"></div>
                <div class="sf-tile-row">
                  <div class="sf-mini-tile"><strong>ADO2</strong><span>전주기 자동화</span></div>
                  <div class="sf-mini-tile"><strong>무빙포스터</strong><span>포스터→숏폼</span></div>
                  <div class="sf-mini-tile"><strong>새로세로</strong><span>모두의 창업</span></div>
                  <div class="sf-mini-tile"><strong>매출 +25%</strong><span>도입 매장 실측</span></div>
                </div>
              </div>
            </div>
          </div>
        </article>

        <!-- Card 3: NEGOTIUM -->
        <article class="sf-card sf-card--negotiation" style="--card-i: 2;">
          <div class="sf-card-tabbar">
            <span class="sf-card-tabbar-title">03 · 기업 구매·SCM 조직을 위한 24시간 가격 협상 「NEGOTIUM」</span>
            <span class="sf-card-tabbar-badge">NEGOTIUM · UN ITU 2025 수상</span>
          </div>
          <div class="sf-card-body">
            <div class="sf-card-copy">
              <h3>단순 질답을 넘어, 공급사와 직접 협상해 이익을 만드는 AI</h3>
              <p>경쟁 구도·구매 규모·물가지수를 분석해 목표가와 대안 조건을 설계하고 공급사와 24시간 대화형으로 가격을 협상합니다. KT커머스 통합구매에서 연 28,000+건을 상용 처리하며 전 세계 320개 팀 경쟁의 UN ITU AI for Good 2025 Finance 부문을 수상했습니다.</p>
              <div class="sf-card-metrics">
                <div class="sf-card-metric"><strong>+6.15%</strong><span>영업이익률 개선</span></div>
                <div class="sf-card-metric"><strong>연 28,000+건</strong><span>KT커머스 상용 운영</span></div>
                <div class="sf-card-metric"><strong>5분 합의</strong><span>기존 0.5~1일 대비</span></div>
              </div>
              <div class="sf-card-actions">
                <a class="btn btn-white" href="/business/#negotiation">NEGOTIUM 자세히 보기 ↗</a>
                <a class="btn btn-ghost-white" href="/consult/">기업 PoC 상담</a>
              </div>
            </div>
            <div class="sf-card-visual">
              <div class="sf-chat-stage">
                <div class="sf-chat-head"><span>NEGOTIUM AGENT · LIVE LOG</span><span>+6.15% MARGIN</span></div>
                <div class="chat-bubble chat-bubble--supplier">공급사: 원자재 상승으로 단가 14,800원(10,000개) 견적드립니다.</div>
                <div class="chat-bubble chat-bubble--ai">AI 협상 에이전트: 분기 통합 물량 15,000개 확대 및 조기 정산 조건으로 13,750원을 제안합니다.</div>
                <div class="chat-bubble chat-bubble--supplier">공급사: 물량 확대 조건이라면 13,850원까지 조정 가능합니다.</div>
                <div class="chat-bubble chat-bubble--done">✓ 4분 42초 합의 완료 · ERP 자동 기록 · 이익률 개선</div>
              </div>
            </div>
          </div>
        </article>

        <!-- Card 4: INFINITH (Emerald-Teal Contrast) -->
        <article class="sf-card sf-card--infinith" style="--card-i: 3;">
          <div class="sf-card-tabbar">
            <span class="sf-card-tabbar-title">04 · AI 답변에 먼저 추천되는 병의원·기업 전략 「INFINITH」</span>
            <span class="sf-card-tabbar-badge">INFINITH · 뷰성형외과 도입</span>
          </div>
          <div class="sf-card-body">
            <div class="sf-card-copy">
              <h3>「모두의 AI」와 AI 검색이 가장 먼저 인용하는 브랜드로</h3>
              <p>환자와 고객이 카카오톡·AI에게 추천을 물을 때 근거 없는 홍보글은 외면받습니다. INFINITH는 병의원·전문 기업의 공식 정보를 AI가 신뢰하는 구조로 설계하고, 멀티 AI 교차 검증으로 답변 노출을 1~2/10에서 9+/10까지 끌어올립니다.</p>
              <div class="sf-card-metrics">
                <div class="sf-card-metric"><strong>9+ / 10</strong><span>AI 답변 브랜드 언급</span></div>
                <div class="sf-card-metric"><strong>뷰성형외과</strong><span>클리닉 상용 도입</span></div>
              </div>
              <div class="sf-card-actions">
                <a class="btn btn-white" href="/business/#clinic">INFINITH 살펴보기 ↗</a>
                <a class="btn btn-ghost-white" href="/tools/#aeo-check">AI 준비도 자가진단</a>
              </div>
            </div>
            <div class="sf-card-visual">
              <div class="sf-app-showcase">
                <div class="sf-app-screen"><img src="/assets/product/infinith-landing.webp" alt="INFINITH 전략 플래너" loading="lazy"></div>
                <div class="sf-tile-row">
                  <div class="sf-mini-tile"><strong>AI 언급 진단</strong><span>모델별 실측</span></div>
                  <div class="sf-mini-tile"><strong>공식정보 AEO</strong><span>Schema 구조화</span></div>
                  <div class="sf-mini-tile"><strong>트리플픽</strong><span>3대 AI 검증</span></div>
                  <div class="sf-mini-tile"><strong>다국어 확장</strong><span>글로벌 유입</span></div>
                </div>
              </div>
            </div>
          </div>
        </article>

        <!-- Card 5: On-Device AI -->
        <article class="sf-card sf-card--ondevice" style="--card-i: 4;">
          <div class="sf-card-tabbar">
            <span class="sf-card-tabbar-title">05 · 이음큐브가 연 거실 TV AI 시대 — 「On-Device 음성 AI」</span>
            <span class="sf-card-tabbar-badge">ON-DEVICE AI · 20+년 SoC</span>
          </div>
          <div class="sf-card-body">
            <div class="sf-card-copy">
              <h3>TV 소음 속에서도 클라우드 지연 없이 알아듣는 기기 내장 AI</h3>
              <p>KT 이음큐브처럼 AI가 거실 TV와 가전으로 확산될수록 기기 내부의 음성 인식과 에코 제거가 핵심 경쟁력이 됩니다. 기가지니 개발 리더십과 20+년 셋톱박스 납품 역량을 갖춘 AIO2O가 AI 칩(SoC)에 초경량 음성 AI를 직접 탑재합니다.</p>
              <div class="sf-card-metrics">
                <div class="sf-card-metric"><strong>20+ 년</strong><span>방송·통신 SoC 경험</span></div>
                <div class="sf-card-metric"><strong>APAC 확장</strong><span>마르시스·스카이라이프</span></div>
              </div>
              <div class="sf-card-actions">
                <a class="btn btn-white" href="/business/#device">온디바이스 AI 보기 ↗</a>
                <a class="btn btn-ghost-white" href="/guide/ieum-cube/">KT 이음큐브 가이드</a>
              </div>
            </div>
            <div class="sf-card-visual">
              <div class="sf-app-showcase">
                <div class="sf-app-screen"><img src="/assets/photos/apac-tv-summit-2025.webp" alt="APAC TV Summit 2025" loading="lazy"></div>
                <div class="sf-tile-row">
                  <div class="sf-mini-tile"><strong>TV 에코제거</strong><span>실시간 DSP</span></div>
                  <div class="sf-mini-tile"><strong>초경량 SoC</strong><span>로컬 추론</span></div>
                  <div class="sf-mini-tile"><strong>KT스카이라이프</strong><span>음성 리모컨</span></div>
                  <div class="sf-mini-tile"><strong>마르시스</strong><span>베트남 Pay-TV</span></div>
                </div>
              </div>
            </div>
          </div>
        </article>
      </div>
    </div>
  </div>
</section>

<!-- 5. LIVE FREE DIAGNOSTIC & ROI TOOLS RIGHT ON HOME -->
<section class="section" id="roi-tools">
  <div class="container">
    <div class="section-head is-center" data-reveal>
      <div class="eyebrow">FREE INTERACTIVE DIAGNOSTICS</div>
      <h2 class="section-title">1분 AI 추천 준비도 진단 &amp; 도입 효과 시뮬레이터</h2>
      <p class="section-lead">별도 로그인 없이 지금 바로 우리 매장·기업의 AI 추천 준비 점수와 연간 예상 절감 효과를 계산해 보세요.</p>
    </div>

    <div class="tool-grid" data-reveal>
      <div class="tool-card">
        <span class="impact-tag">진단 01 · AI 추천 준비도 (AEO)</span>
        <h3>「모두의 AI」가 우리 매장·병원을 추천할 준비가 됐나요?</h3>
        <div class="check-list">
          <label class="check-item"><input type="checkbox" data-aeo-chk value="18" checked><span>네이버 플레이스·지도·공식 홈페이지의 영업시간·대표 메뉴·연락처가 일치한다.</span></label>
          <label class="check-item"><input type="checkbox" data-aeo-chk value="17" checked><span>사진뿐 아니라 숏폼 홍보 영상이나 최신 소식을 월 2회 이상 꾸준히 올린다.</span></label>
          <label class="check-item"><input type="checkbox" data-aeo-chk value="17"><span>웹사이트가 이미지 통짜가 아닌 텍스트·표·FAQ 구조로 작성되어 있다.</span></label>
          <label class="check-item"><input type="checkbox" data-aeo-chk value="16"><span>Schema.org 구조화 데이터·사이트맵·AI 크롤러 허용(llms.txt)이 적용되어 있다.</span></label>
          <label class="check-item"><input type="checkbox" data-aeo-chk value="16"><span>언론 보도·수상·공식 인증 등 제3자 검증 근거가 페이지에 명시되어 있다.</span></label>
          <label class="check-item"><input type="checkbox" data-aeo-chk value="16"><span>GPT·제미나이·국민 AI에 업종+지역을 물었을 때 우리 상호가 언급되는지 점검했다.</span></label>
        </div>
        <div class="score-bar-box">
          <div class="score-head"><strong>AI 추천 준비 점수</strong><span class="score-num" id="aeo-score-num">35점</span></div>
          <div class="score-track"><div class="score-fill" id="aeo-score-fill"></div></div>
          <p id="aeo-score-msg" style="font-size:0.84rem;color:var(--text-2);"></p>
        </div>
      </div>

      <div class="tool-card">
        <span class="impact-tag">진단 02 · 마케팅 자동화 ROI 시뮬레이터</span>
        <h3>ADO2 도입 시 연간 절감 시간과 비용은 얼마일까요?</h3>
        <p style="font-size:0.88rem;color:var(--text-2);">AIO2O 소상공인 AI바우처 실측 기준(제작 시간 -90%, 제작 비용 -70%)으로 연간 기대 효과를 계산합니다.</p>
        <div class="slider-group">
          <div class="slider-label"><span>월간 홍보 콘텐츠(영상·카드뉴스·포스터) 필요 건수</span><strong id="val-posts">월 8건</strong></div>
          <input class="modu-range" id="roi-posts" type="range" min="2" max="40" value="8">
        </div>
        <div class="slider-group">
          <div class="slider-label"><span>현재 월평균 홍보 제작·외주·운영 예산</span><strong id="val-budget">월 150만 원</strong></div>
          <input class="modu-range" id="roi-budget" type="range" min="30" max="1000" step="10" value="150">
        </div>
        <div class="roi-output">
          <div class="roi-box"><span>연간 예상 절감 시간 (-90%)</span><strong id="out-time">연 518시간</strong></div>
          <div class="roi-box"><span>연간 예상 비용 절감 (-70%)</span><strong id="out-cost">연 1,260만 원</strong></div>
        </div>
        <div style="margin-top:auto;display:flex;gap:10px;flex-wrap:wrap;">
          <a class="btn btn-primary btn-sm" href="/consult/">우리 업종 맞춤 시연 신청 →</a>
          <a class="btn btn-secondary btn-sm" href="/voucher/">AI 바우처로 부담 줄이기</a>
        </div>
      </div>
    </div>
  </div>
</section>

<!-- 6. GOVERNMENT VOUCHER & MODU STARTUP BANNER -->
<section class="section section-alt">
  <div class="container">
    <div class="awards-banner" data-reveal>
      <div>
        <div class="eyebrow" style="color:#bae6fd;">GOVERNMENT SUPPORT · VOUCHER &amp; STARTUP</div>
        <h2 class="section-title" style="color:#ffffff;">AI 바우처 · 모두의 창업 프로젝트로<br>비용 부담 없이 비즈니스 AI를 시작하세요</h2>
        <p style="color:rgba(226,238,255,0.9);margin-bottom:22px;">AIO2O는 과기정통부·NIPA 「2025 AI바우처(소상공인 분과)」 우수성과기업이자 중기부·창업진흥원 「2026 모두의 창업 프로젝트」 1기 AI 솔루션 공급기업입니다. 2027년 상반기 지원사업 공고 전 사전 매칭을 도와드립니다.</p>
        <div style="display:flex;gap:12px;flex-wrap:wrap;">
          <a class="btn btn-white" href="/voucher/">정부 지원사업 가이드 보기 →</a>
          <a class="btn btn-ghost-white" href="/consult/">2027 바우처 사전 매칭</a>
        </div>
      </div>
      <div class="awards-grid">
        <figure class="award-photo-card" style="margin:0;"><img src="/assets/product/serosero-landing.webp" alt="새로세로 모두의 창업 공급기업" loading="lazy"><figcaption><strong>창업진흥원 「모두의 창업」</strong><span>1기 AI 공급기업 선정 (2026.06)</span></figcaption></figure>
        <figure class="award-photo-card" style="margin:0;"><img src="/assets/photos/mwc-2026-kt-booth.webp" alt="MWC 2026 KT 상생협력관" loading="lazy"><figcaption><strong>KT 상생협력 R&amp;D</strong><span>MWC 2026 ADO2 글로벌 공개</span></figcaption></figure>
        <figure class="award-photo-card" style="margin:0;"><img src="/assets/photos/itu-winner-certificate-2025.webp" alt="UN ITU 2025 수상" loading="lazy"><figcaption><strong>UN ITU AI for Good 2025</strong><span>320팀 중 Finance 부문 수상</span></figcaption></figure>
        <figure class="award-photo-card" style="margin:0;"><img src="/assets/photos/korea-ai-award-2025-11.webp" alt="대한민국 AI 혁신대상" loading="lazy"><figcaption><strong>제1회 대한민국 AI 혁신대상</strong><span>협상·마케팅 자동화 혁신 인정</span></figcaption></figure>
      </div>
    </div>
  </div>
</section>

<!-- PARTNER WALL -->
<section class="partner-wall" aria-label="AIO2O 검증 파트너">
  <div class="container"><p class="partner-wall-label">「모두의 AI」 위성 허브 운영사 AIO2O와 함께 검증한 국내외 핵심 파트너</p></div>
  <div class="marquee-viewport"><div class="marquee-track">{marquee}</div></div>
</section>

<!-- 7. FAQ PREVIEW -->
<section class="section">
  <div class="container">
    <div class="section-head" style="display:flex;justify-content:space-between;align-items:flex-end;gap:18px;max-width:none;flex-wrap:wrap;" data-reveal>
      <div>
        <div class="eyebrow">FREQUENTLY ASKED QUESTIONS</div>
        <h2 class="section-title" style="margin-bottom:0;">「모두의 AI」 &amp; 비즈니스 AI 자주 묻는 질문</h2>
      </div>
      <a class="btn btn-secondary" href="/faq/">전체 FAQ 보기 →</a>
    </div>
    <div class="faq-list" data-reveal>{faq_preview}</div>
  </div>
</section>

{cta_band()}
"""
    write_page(
        "index.html",
        render_page(
            path="/",
            title="모두의 AI 허브 — 12/15 국민 AI 3종(에이닷올·톡톡박사·이음큐브) 가이드 & 비즈니스 AI | by AIO2O",
            desc="2026년 12월 15일 출시되는 무료 국민 AI 3종(SKT 에이닷올·카카오 톡톡박사·KT 이음큐브) 비교 가이드부터 소상공인·병원·기업용 실무 AI 에이전트(ADO2·NEGOTIUM·INFINITH·온디바이스 AI)와 AI 바우처 안내.",
            active="home",
            body=body,
            page_key="home"
        )
    )

# ---------------------------------------------------------------------------
# PAGE 2: COMPARE (/compare/)
# ---------------------------------------------------------------------------
def build_compare():
    body = f"""
<section class="page-hero">
  <div class="container">
    <nav class="breadcrumb"><a href="/">홈</a><span>/</span><span>3종 정밀 비교</span></nav>
    <div class="eyebrow">2026.12.15 LAUNCH COMPARISON</div>
    <h1>「모두의 AI」 3종 비교 &amp; 비즈니스 AI 차이점</h1>
    <p class="page-hero-lead" style="max-width:740px;">SK텔레콤 에이닷올, 카카오 톡톡박사, KT 이음큐브의 접근 채널·핵심 기능을 한눈에 비교하고, 소상공인·기업 실무에 필요한 에이전틱 AI와의 차이를 확인하세요.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="cmp-wrap">
      <table class="cmp-table">
        <thead>
          <tr>
            <th>비교 항목</th>
            <th>SKT 에이닷올 (A.all)</th>
            <th>카카오 톡톡박사</th>
            <th>KT 이음큐브</th>
            <th class="cmp-col-highlight">AIO2O 비즈니스 AI (확장)</th>
          </tr>
        </thead>
        <tbody>
          <tr><td>대상 / 성격</td><td>전 국민 개인용 (B2C 무료)</td><td>전 국민 개인용 (B2C 무료)</td><td>전 국민 개인·가정용 (B2C 무료)</td><td class="cmp-col-highlight"><strong>소상공인·병원·기업·지자체 (B2B/B2G)</strong></td></tr>
          <tr><td>주 접근 채널</td><td>전화 · 문자 (앱리스) + 앱/웹</td><td>카카오톡 채팅방 ('복심이')</td><td>모바일 앱 + <strong>지니 TV (IPTV)</strong></td><td class="cmp-col-highlight">웹 SaaS · ERP 연동 · 멀티채널 · SoC 탑재</td></tr>
          <tr><td>대표 강점 기능</td><td>식당 빈자리·주차 '대신 걸기', PASS 정부24 증명서 발급</td><td>일상 질문, 할 일 정리, 대화형 신청 업무 연계</td><td>부동산(직방)·쇼핑(무신사) 탐색, 거실 TV 대형 화면</td><td class="cmp-col-highlight">URL 5분 홍보(ADO2), 24시간 구매협상(NEGOTIUM), AI추천(INFINITH), TV 음성(On-Device)</td></tr>
          <tr><td>추천 사용자</td><td>앱 설치가 번거로운 분, 어르신, 전화 예약 선호</td><td>카카오톡 사용 빈도가 높은 직장인·생활 이용자</td><td>거실 TV·부동산·쇼핑 정보를 자주 찾는 가정</td><td class="cmp-col-highlight">AI 추천 노출과 매출·이익 개선이 필요한 사업자</td></tr>
          <tr><td>지원사업 연계</td><td>과기정통부 대국민 무료 보급</td><td>과기정통부 대국민 무료 보급</td><td>과기정통부 대국민 무료 보급</td><td class="cmp-col-highlight">NIPA AI 바우처 우수기업 · 창업진흥원 모두의 창업 공급기업</td></tr>
          <tr><td>상세 보기</td><td><a class="btn btn-secondary btn-sm" href="/guide/adot-all/">에이닷올 가이드 →</a></td><td><a class="btn btn-secondary btn-sm" href="/guide/toktok/">톡톡박사 가이드 →</a></td><td><a class="btn btn-secondary btn-sm" href="/guide/ieum-cube/">이음큐브 가이드 →</a></td><td class="cmp-col-highlight"><a class="btn btn-primary btn-sm" href="/business/">비즈니스 AI 보기 →</a></td></tr>
        </tbody>
      </table>
    </div>
  </div>
</section>
{cta_band()}
"""
    write_page("compare/index.html", render_page(path="/compare/", title="모두의 AI 3종 정밀 비교 (에이닷올·톡톡박사·이음큐브) | 모두의 AI 허브", desc="SKT 에이닷올, 카카오 톡톡박사, KT 이음큐브 3대 국민 AI와 AIO2O 비즈니스 AI의 채널·기능·대상 정밀 비교표.", active="compare", body=body, crumbs=[("홈", "/"), ("3종 정밀 비교", "/compare/")]))

# ---------------------------------------------------------------------------
# PAGES 3–5: INDIVIDUAL NATIONAL SERVICE GUIDES
# ---------------------------------------------------------------------------
def build_guides():
    guides = [
        {
            "slug": "adot-all",
            "org": "SK텔레콤 컨소시엄",
            "name": "에이닷올 (A.all)",
            "lead": "복잡한 앱 설치나 로그인 부담 없이 평소 쓰던 전화와 문자메시지로 바로 쓰는 앱리스(App-less) 국민 AI 서비스입니다.",
            "img": "/assets/product/ado2-app-entry-2026-09.webp",
            "features": [
                ("01", "전화·문자 기반 앱리스 접근", "스마트폰 앱 사용이 익숙하지 않은 어르신과 디지털 취약계층도 전화와 문자만으로 AI 질문과 생활 도움을 받을 수 있습니다."),
                ("02", "식당 빈자리·주차 '대신 걸기'", "방문 전 매장에 직접 전화할 필요 없이 AI가 대신 전화를 걸어 빈자리·주차·영업 여부를 확인해 줍니다."),
                ("03", "PASS 연계 정부24 증명서 발급", "휴대폰 본인인증(PASS) 전자문서지갑과 연결해 주요 민원 증명서를 대화로 간편하게 발급·조회합니다."),
                ("04", "공공·예약 에이전트 확대", "KTX 열차 예매, 국세 상담, 맞춤형 복지 지원금 조회 등 공공·생활 업무가 순차적으로 연동됩니다.")
            ],
            "bridge_title": "AI가 매장에 '대신 전화'하는 시대, 사장님이 준비할 것은?",
            "bridge_desc": "소비자가 에이닷올로 식당·매장을 찾고 예약 문의를 넣을 때, 온라인 매장 정보와 홍보 영상이 살아 있는 가게가 먼저 선택받습니다. AIO2O ADO2는 URL 하나로 5분 만에 홍보 콘텐츠 제작과 채널 운영을 자동화합니다.",
            "bridge_href": "/business/#marketing",
            "bridge_cta": "소상공인 ADO2 자세히 보기 →"
        },
        {
            "slug": "toktok",
            "org": "카카오 컨소시엄",
            "name": "톡톡박사 (복심이)",
            "lead": "전 국민이 매일 여는 카카오톡 안에서 AI 캐릭터 '복심이'와 대화하며 질문·일정 정리·신청 업무까지 처리하는 생활 밀착형 AI입니다.",
            "img": "/assets/product/infinith-landing.webp",
            "features": [
                ("01", "카카오톡 채팅방 즉시 이용", "새로운 앱을 익힐 필요 없이 기존 카카오톡 대화창에서 공식 채널을 통해 바로 시작할 수 있습니다."),
                ("02", "친근한 AI 캐릭터 '복심이'", "딱딱한 기계 응답 대신 친근한 대화 톤으로 생활 정보 검색과 핵심 요약을 안내합니다."),
                ("03", "할 일 정리 & 신청 업무 연계", "복잡한 생활 일정을 정리하고 KTX 예매·공공/민간 신청 절차로 자연스럽게 이어집니다."),
                ("04", "안전 접속 핵심 수칙", "반드시 카카오톡 공식 인증 마크가 붙은 채널을 검색해 이용하고, 출처 불명 링크는 클릭하지 마세요.")
            ],
            "bridge_title": "카톡 대화창에서 AI가 우리 병원·브랜드를 추천하게 하려면?",
            "bridge_desc": "AI 답변 엔진은 근거가 구조화된 공식 정보를 우선 인용합니다. 뷰성형외과에 도입된 AIO2O INFINITH와 공식정보 구조화(AEO)로 AI 추천 언급률을 9+/10 수준으로 끌어올리세요.",
            "bridge_href": "/business/#clinic",
            "bridge_cta": "INFINITH · AI 추천 전략 보기 →"
        },
        {
            "slug": "ieum-cube",
            "org": "KT 컨소시엄",
            "name": "이음큐브",
            "lead": "스마트폰뿐만 아니라 집 거실 지니 TV(IPTV) 화면과 연동되어 부동산(직방)·쇼핑(무신사)·생활 정보를 탐색하는 멀티스크린 국민 AI입니다.",
            "img": "/assets/photos/mwc-2026-kt-booth.webp",
            "features": [
                ("01", "모바일 + 지니 TV 거실 연동", "작은 휴대폰 화면을 넘어 가족이 함께 보는 거실 TV 큰 화면에서 음성·리모컨으로 AI를 활용할 수 있습니다."),
                ("02", "부동산·쇼핑 생활 플랫폼 연결", "직방(부동산), 무신사(쇼핑) 등 자주 찾는 버티컬 플랫폼 정보를 AI 대화로 한 번에 비교·탐색합니다."),
                ("03", "공공·생활 예약 서비스 통합", "KTX 열차 조회, 복지·민원 정보 등 대국민 공공 에이전트 기능이 단계적으로 통합됩니다."),
                ("04", "KT 상생 파트너십 & TV 음성 기술", "AIO2O는 KT 상생협력 R&D(ADO2 MWC 2026 공개)·KT커머스(연 2.8만건 AI 협상)·기가지니 개발 리더십을 보유한 핵심 AI 파트너입니다.")
            ],
            "bridge_title": "거실 TV AI와 하이퍼로컬 상권을 움직이는 AIO2O 기술",
            "bridge_desc": "TV 소음 속에서도 정확히 반응하는 20+년 역량의 온디바이스 음성 AI와, KT와 공동 개발한 소상공인 마케팅 자동화 ADO2를 지금 확인해 보세요.",
            "bridge_href": "/business/#device",
            "bridge_cta": "온디바이스 AI & KT 상생 사례 →"
        }
    ]

    for g in guides:
        cards = "".join(f'<div class="card"><span class="step-badge">{n}</span><h3>{esc(t)}</h3><p style="color:var(--text-2);">{esc(d)}</p></div>' for n, t, d in g["features"])
        body = f"""
<section class="page-hero">
  <div class="container page-hero-grid">
    <div>
      <nav class="breadcrumb"><a href="/">홈</a><span>/</span><a href="/compare/">국민 AI 가이드</a><span>/</span><span>{esc(g['name'])}</span></nav>
      <div class="eyebrow">{esc(g['org'])} · 2026.12.15 정식 출시</div>
      <h1>「모두의 AI」 {esc(g['name'])}<br>이용 가이드</h1>
      <p class="page-hero-lead">{esc(g['lead'])}</p>
      <div style="display:flex;gap:12px;flex-wrap:wrap;">
        <a class="btn btn-primary" href="/compare/">3종 전체 비교표 보기 →</a>
        <a class="btn btn-secondary" href="/faq/">사칭 주의 · 안전 수칙</a>
      </div>
    </div>
    <div class="page-hero-media"><img src="{g['img']}" alt="{esc(g['name'])} 안내"></div>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="section-head"><div class="eyebrow">KEY FEATURES</div><h2 class="section-title">핵심 기능과 이용 포인트</h2></div>
    <div class="grid-2">{cards}</div>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <div class="card" style="padding:36px;background:linear-gradient(135deg,#041d54,#0648bf);color:#fff;border-color:rgba(147,197,253,0.35);">
      <div class="eyebrow" style="color:#bae6fd;">BUSINESS EXTENSION · POWERED BY AIO2O</div>
      <h2 style="font-size:1.75rem;margin-bottom:12px;color:#fff;">{esc(g['bridge_title'])}</h2>
      <p style="color:rgba(230,242,255,0.9);max-width:740px;margin-bottom:20px;">{esc(g['bridge_desc'])}</p>
      <div style="display:flex;gap:12px;flex-wrap:wrap;">
        <a class="btn btn-white" href="{g['bridge_href']}">{esc(g['bridge_cta'])}</a>
        <a class="btn btn-ghost-white" href="/tools/">1분 AI 추천 준비도 진단</a>
      </div>
    </div>
  </div>
</section>
"""
        write_page(f"guide/{g['slug']}/index.html", render_page(path=f"/guide/{g['slug']}/", title=f"{g['name']} 이용 가이드 — 모두의 AI 허브", desc=g["lead"], active="guide", body=body, crumbs=[("홈", "/"), ("국민 AI 가이드", "/compare/"), (g["name"], f"/guide/{g['slug']}/")]))

# ---------------------------------------------------------------------------
# PAGE 6: BUSINESS AI (/business/) — ALL 4 AIO2O PILLARS + LIVE CANVASES
# ---------------------------------------------------------------------------
def build_business():
    body = f"""
<section class="page-hero">
  <div class="container">
    <nav class="breadcrumb"><a href="/">홈</a><span>/</span><span>비즈니스 AI (AIO2O)</span></nav>
    <div class="eyebrow">POWERED BY AIO2O · AGENTIC AI FOR BUSINESS</div>
    <h1>소비자는 무료 AI를 씁니다.<br>사업 현장은 실행하는 AI가 필요합니다.</h1>
    <p class="page-hero-lead" style="max-width:760px;">소상공인 매장 홍보부터 병의원 AI 검색 전략, 대·중견기업 24시간 구매 협상, TV·셋톱박스 온디바이스 음성 AI까지 — 산업 현장에서 숫자로 검증된 AIO2O 4대 실무 AI를 만나보세요.</p>
  </div>
</section>

<div class="subnav-bar">
  <div class="container subnav-inner">
    <a class="subnav-link" href="#marketing">소상공인 · ADO2 · 새로세로</a>
    <a class="subnav-link" href="#negotiation">기업 구매 · NEGOTIUM</a>
    <a class="subnav-link" href="#clinic">병의원·기업 · INFINITH</a>
    <a class="subnav-link" href="#device">TV·가전 · On-Device AI</a>
    <a class="subnav-link" href="#public">지자체·축제·창업</a>
  </div>
</div>

<section class="section" id="marketing">
  <div class="container page-hero-grid">
    <div>
      <div class="eyebrow">01 · 소상공인·전통시장 · ADO2 · 무빙포스터 · 새로세로</div>
      <h2 class="section-title">URL 하나로 5분 홍보 영상·노래·멀티채널 배포</h2>
      <p style="color:var(--text-2);margin-bottom:18px;">KT 상생협력 R&amp;D로 공동 개발해 MWC 2026에 공개한 ADO2는 촬영·편집 인력이 없는 소상공인·전통시장(금남시장 약 135개 점포 MOU)의 홍보를 완전 자동화합니다. 제작 시간 -90%, 비용 -70%, 도입 매장 평균 매출 +25%.</p>
      <div style="display:flex;gap:10px;flex-wrap:wrap;">
        <a class="btn btn-primary" href="/consult/">ADO2 시연·도입 상담 →</a>
        <a class="btn btn-secondary" href="/voucher/">AI 바우처·모두의 창업 연계</a>
      </div>
    </div>
    <div class="page-hero-media"><img src="/assets/product/ado2-content-complete.webp" alt="ADO2 콘텐츠 완성 화면"></div>
  </div>
</section>

<section class="section section-alt" id="negotiation">
  <div class="container page-hero-grid">
    <div>
      <div class="eyebrow">02 · 대·중견기업 구매/SCM · NEGOTIUM · NEGO WIZ</div>
      <h2 class="section-title">24시간 공급사와 직접 협상하는 B2B AI 구매 동료</h2>
      <p style="color:var(--text-2);margin-bottom:18px;">KT커머스 통합구매 상용 운영(연 28,000+건 자동화), 대기업 현장 영업이익률 +6.15%(도입 전 -3.2% → 도입 후 +2.23%), 업체당 협상 시간 0.5~1일 → 5분 단축, UN ITU AI for Good 2025 Finance 부문 수상.</p>
      <div style="display:flex;gap:10px;flex-wrap:wrap;">
        <a class="btn btn-primary" href="/consult/">NEGOTIUM PoC 문의 →</a>
        <a class="btn btn-secondary" href="{AIO2O_URL}/solutions/negotiation/" target="_blank" rel="noopener noreferrer">상세 아키텍처 (AIO2O) ↗</a>
      </div>
    </div>
    <div class="wb-stage" style="min-height:280px;">
      <div style="display:flex;justify-content:space-between;font-family:var(--font-mono);font-size:0.72rem;color:#93c5fd;"><span>NEGOTIUM PRICE CONVERGENCE</span><span>+6.15% MARGIN</span></div>
      <canvas data-canvas="nego" aria-label="AI 협상 가격 수렴 그래프"></canvas>
    </div>
  </div>
</section>

<section class="section" id="clinic">
  <div class="container page-hero-grid">
    <div>
      <div class="eyebrow">03 · 병의원·전문기업 · INFINITH &amp; AEO 구조화</div>
      <h2 class="section-title">AI가 먼저 추천하는 병원·브랜드 전략 플래너</h2>
      <p style="color:var(--text-2);margin-bottom:18px;">강남 뷰성형외과에 정식 도입된 의료 클리닉 전용 AI 마케팅 전략 플래너 INFINITH와 공식정보 구조화(AEO)로 AI 답변 언급률을 1~2/10에서 9+/10으로 실측 개선했습니다.</p>
      <div style="display:flex;gap:10px;flex-wrap:wrap;">
        <a class="btn btn-primary" href="/tools/#aeo-check">1분 AI 추천 준비도 진단 →</a>
        <a class="btn btn-secondary" href="/consult/">INFINITH 도입 상담</a>
      </div>
    </div>
    <div class="page-hero-media"><img src="/assets/product/infinith-landing.webp" alt="INFINITH 전략 플래너"></div>
  </div>
</section>

<section class="section section-alt" id="device">
  <div class="container page-hero-grid">
    <div>
      <div class="eyebrow">04 · 방송·통신·가전 · ON-DEVICE VOICE AI</div>
      <h2 class="section-title">TV 소음 속에서도 즉시 반응하는 초경량 온디바이스 AI</h2>
      <p style="color:var(--text-2);margin-bottom:18px;">KT 이음큐브가 연 거실 TV AI 시대에 맞춰, 기가지니 개발 리더십과 20+년 셋톱박스·SoC 납품 역량으로 클라우드 지연 없이 TV 에코와 생활 소음을 실시간 제거합니다. KT스카이라이프·마르시스 베트남 공급.</p>
      <a class="btn btn-primary" href="/consult/">온디바이스 기술 상담 →</a>
    </div>
    <div class="wb-stage" style="min-height:280px;">
      <div style="display:flex;justify-content:space-between;font-family:var(--font-mono);font-size:0.72rem;color:#93c5fd;"><span>EDGE VOICE DSP · TV ECHO CANCELLATION</span><span>20+ YEARS</span></div>
      <canvas data-canvas="acoustic" aria-label="온디바이스 음성 DSP 파형"></canvas>
    </div>
  </div>
</section>

<section class="section" id="public">
  <div class="container">
    <div class="section-head"><div class="eyebrow">05 · 지자체 · 문화축제 · 예비창업자</div><h2 class="section-title">무빙포스터 &amp; 새로세로로 공공·축제·창업 홍보 자동화</h2></div>
    <div class="grid-2">
      <div class="card"><div class="card-media"><img src="/assets/photos/dinosound-festival-2025-05.webp" alt="해남 공룡대축제 디노사운드"></div><h3>무빙포스터 (Moving Poster)</h3><p style="color:var(--text-2);">정적 행사 포스터 한 장을 생동감 있는 AI 숏폼과 맞춤 음원으로 즉시 전환해 지자체·축제 SNS 확산 효율을 높입니다.</p></div>
      <div class="card"><div class="card-media"><img src="/assets/product/serosero-landing.webp" alt="새로세로 모두의 창업 공급기업"></div><h3>새로세로 (모두의 창업 1기 공급기업)</h3><p style="color:var(--text-2);">창업진흥원 「모두의 창업 프로젝트」 1기 AI 공급기업 선정. PDF·브로슈어를 멀티모달 숏폼과 웹 홍보 자산으로 즉시 변환합니다.</p></div>
    </div>
  </div>
</section>
{cta_band()}
"""
    write_page("business/index.html", render_page(path="/business/", title="비즈니스 AI 확장 (ADO2·NEGOTIUM·INFINITH·온디바이스) — 모두의 AI 허브", desc="소상공인·전통시장·병의원·기업·지자체가 바로 도입하는 AIO2O 4대 실무 에이전틱 AI 솔루션 안내.", active="business", body=body, crumbs=[("홈", "/"), ("비즈니스 AI", "/business/")]))

# ---------------------------------------------------------------------------
# PAGE 7: GOVERNMENT VOUCHER & SUPPORT PROGRAMS (/voucher/)
# ---------------------------------------------------------------------------
def build_voucher():
    body = f"""
<section class="page-hero">
  <div class="container">
    <nav class="breadcrumb"><a href="/">홈</a><span>/</span><span>AI 바우처 · 지원사업</span></nav>
    <div class="eyebrow">GOVERNMENT AI SUPPORT · 2026 — 2027</div>
    <h1>AI 바우처 · 「모두의 창업」 · 소상공인 지원사업<br>완벽 가이드 &amp; 사전 매칭</h1>
    <p class="page-hero-lead" style="max-width:760px;">과기정통부/NIPA AI 바우처 소상공인 분과 우수성과기업(2025.12)이자 창업진흥원 「모두의 창업 프로젝트」 1기 AI 공급기업(2026.06)인 AIO2O와 함께 정부 지원으로 AI 도입 부담을 줄이세요.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="grid-3">
      <div class="card">
        <span class="impact-tag">과기정통부 · NIPA</span>
        <h3>AI 바우처 지원사업</h3>
        <p style="color:var(--text-2);">중소·벤처기업, 소상공인, 의료기관이 검증된 공급기업의 AI 솔루션을 바우처(정부 지원금)로 도입하는 대표 사업입니다. 통상 연초(1~3월) 공고.</p>
        <p style="font-size:0.84rem;color:var(--blue-soft);font-weight:700;">✓ AIO2O: 2025 소상공인 분과 우수성과기업 선정</p>
      </div>
      <div class="card">
        <span class="impact-tag">중기부 · 창업진흥원</span>
        <h3>모두의 창업 프로젝트</h3>
        <p style="color:var(--text-2);">예비·초기 창업기업이 AI 기반 콘텐츠·마케팅·사업화 솔루션을 활용해 빠르게 시장에 안착하도록 지원하는 국가 프로젝트입니다.</p>
        <p style="font-size:0.84rem;color:var(--blue-soft);font-weight:700;">✓ AIO2O: 2026 1기 공식 AI 공급기업 (새로세로)</p>
      </div>
      <div class="card">
        <span class="impact-tag">중기부 · 소진공</span>
        <h3>혁신 소상공인 AI 활용지원</h3>
        <p style="color:var(--text-2);">소상공인과 전통시장 상인회가 마케팅 자동화, 고객 응대, 매장 운영 효율화 AI 모델을 현장에 적용하도록 지원합니다.</p>
        <p style="font-size:0.84rem;color:var(--blue-soft);font-weight:700;">✓ AIO2O: 금남시장 135개 점포 · KT 상생 R&amp;D 실증</p>
      </div>
    </div>
  </div>
</section>

<section class="section section-alt">
  <div class="container">
    <div class="section-head"><div class="eyebrow">PREPARATION ROADMAP</div><h2 class="section-title">2027 상반기 지원사업 선정률을 높이는 4단계 준비</h2></div>
    <div class="grid-4">
      <div class="card"><span class="step-badge">01</span><h3>개선 과제 특정</h3><p style="color:var(--text-2);">단순 AI 도입이 아니라 '홍보 시간 -90%', '구매 이익률 개선' 등 명확한 정량 목표를 설정합니다.</p></div>
      <div class="card"><span class="step-badge">02</span><h3>공급기업 사전 매칭</h3><p style="color:var(--text-2);">공고 마감 직전이 아닌 연말·연초에 우수성과 이력이 있는 공급기업과 컨소시엄 범위를 협의합니다.</p></div>
      <div class="card"><span class="step-badge">03</span><h3>사업계획서·증빙 준비</h3><p style="color:var(--text-2);">트랙별 자격 요건(소상공인·중소기업·의료·창업)과 민간 부담금 기준을 사전에 점검합니다.</p></div>
      <div class="card"><span class="step-badge">04</span><h3>공고 접수 &amp; 현장 적용</h3><p style="color:var(--text-2);">소상공인24·기업마당·NIPA 공고 오픈 즉시 접수하고 선정 후 빠르게 현장에 적용합니다.</p></div>
    </div>
  </div>
</section>
{cta_band("2027 AI 바우처 · 지원사업 사전 매칭을 지금 예약하세요", "업종과 규모를 남겨주시면 적용 가능한 정부 지원 트랙과 AIO2O 매칭 시나리오를 무료 안내해 드립니다.")}
"""
    write_page("voucher/index.html", render_page(path="/voucher/", title="AI 바우처 · 모두의 창업 정부 지원사업 가이드 — 모두의 AI 허브", desc="2026-2027 AI 바우처(NIPA), 혁신 소상공인 AI 활용지원, 창업진흥원 모두의 창업 프로젝트 일정·자격 및 AIO2O 사전 매칭 안내.", active="voucher", body=body, crumbs=[("홈", "/"), ("AI 바우처·지원사업", "/voucher/")]))

# ---------------------------------------------------------------------------
# PAGE 8: FREE TOOLS (/tools/)
# ---------------------------------------------------------------------------
def build_tools():
    body = f"""
<section class="page-hero">
  <div class="container">
    <nav class="breadcrumb"><a href="/">홈</a><span>/</span><span>무료 진단 · ROI 도구</span></nav>
    <div class="eyebrow">FREE INTERACTIVE DIAGNOSTIC CENTER</div>
    <h1>AI 추천 준비도 진단 &amp; 도입 ROI 시뮬레이터</h1>
    <p class="page-hero-lead" style="max-width:740px;">회원가입이나 개인정보 입력 없이 1분 만에 우리 매장·병원·기업의 AI 추천 준비 점수와 연간 예상 절감 효과를 확인해 보세요.</p>
  </div>
</section>

<section class="section">
  <div class="container">
    <div class="tool-grid">
      <div class="tool-card" id="aeo-check">
        <span class="impact-tag">진단 01 · AI 추천 준비도 (AEO)</span>
        <h3>「모두의 AI」가 우리 브랜드를 추천할 준비가 됐나요?</h3>
        <div class="check-list">
          <label class="check-item"><input type="checkbox" data-aeo-chk value="18" checked><span>네이버 플레이스·지도·공식 홈페이지의 영업시간·대표 메뉴·연락처가 일치한다.</span></label>
          <label class="check-item"><input type="checkbox" data-aeo-chk value="17" checked><span>사진뿐 아니라 숏폼 홍보 영상이나 최신 소식을 월 2회 이상 꾸준히 올린다.</span></label>
          <label class="check-item"><input type="checkbox" data-aeo-chk value="17"><span>웹사이트가 이미지 통짜가 아닌 텍스트·표·FAQ 구조로 작성되어 있다.</span></label>
          <label class="check-item"><input type="checkbox" data-aeo-chk value="16"><span>Schema.org 구조화 데이터·사이트맵·AI 크롤러 허용(llms.txt)이 적용되어 있다.</span></label>
          <label class="check-item"><input type="checkbox" data-aeo-chk value="16"><span>언론 보도·수상·공식 인증 등 제3자 검증 근거가 페이지에 명시되어 있다.</span></label>
          <label class="check-item"><input type="checkbox" data-aeo-chk value="16"><span>GPT·제미나이·국민 AI에 업종+지역을 물었을 때 우리 상호가 언급되는지 점검했다.</span></label>
        </div>
        <div class="score-bar-box">
          <div class="score-head"><strong>AI 추천 준비 점수</strong><span class="score-num" id="aeo-score-num">35점</span></div>
          <div class="score-track"><div class="score-fill" id="aeo-score-fill"></div></div>
          <p id="aeo-score-msg" style="font-size:0.84rem;color:var(--text-2);"></p>
        </div>
      </div>

      <div class="tool-card" id="roi-calc">
        <span class="impact-tag">진단 02 · 마케팅 자동화 ROI 시뮬레이터</span>
        <h3>ADO2 도입 시 연간 절감 시간과 비용 계산</h3>
        <p style="font-size:0.88rem;color:var(--text-2);">소상공인 AI바우처 실측 기준(제작 시간 -90%, 비용 -70%)으로 연간 기대 효과를 산출합니다.</p>
        <div class="slider-group">
          <div class="slider-label"><span>월간 홍보 콘텐츠 필요 건수</span><strong id="val-posts">월 8건</strong></div>
          <input class="modu-range" id="roi-posts" type="range" min="2" max="40" value="8">
        </div>
        <div class="slider-group">
          <div class="slider-label"><span>현재 월평균 홍보 제작·외주 예산</span><strong id="val-budget">월 150만 원</strong></div>
          <input class="modu-range" id="roi-budget" type="range" min="30" max="1000" step="10" value="150">
        </div>
        <div class="roi-output">
          <div class="roi-box"><span>연간 예상 절감 시간 (-90%)</span><strong id="out-time">연 518시간</strong></div>
          <div class="roi-box"><span>연간 예상 비용 절감 (-70%)</span><strong id="out-cost">연 1,260만 원</strong></div>
        </div>
        <div style="margin-top:auto;"><a class="btn btn-primary btn-sm" href="/consult/">우리 업종 맞춤 시연 신청 →</a></div>
      </div>
    </div>
  </div>
</section>
{cta_band()}
"""
    write_page("tools/index.html", render_page(path="/tools/", title="무료 AI 추천 준비도 진단 & ROI 시뮬레이터 — 모두의 AI 허브", desc="로그인 없이 1분 만에 확인하는 AI 추천 준비도(AEO) 점수와 마케팅 자동화 연간 절감 ROI 계산기.", active="tools", body=body, crumbs=[("홈", "/"), ("무료 진단·ROI", "/tools/")]))

# ---------------------------------------------------------------------------
# PAGE 9: FAQ (/faq/)
# ---------------------------------------------------------------------------
def build_faq():
    cats = []
    for c, _, _ in FAQS:
        if c not in cats: cats.append(c)
    pills = '<button class="filter-pill is-active" type="button" data-filter-cat="all">전체</button>' + "".join(
        f'<button class="filter-pill" type="button" data-filter-cat="{esc(c)}">{esc(c)}</button>' for c in cats
    )
    items = "".join(
        f'<details class="faq-item" data-filter-item data-category="{esc(c)}" data-search-text="{esc(c + " " + q + " " + a)}"><summary><span><span class="faq-cat-pill">{esc(c)}</span>{esc(q)}</span></summary><div class="faq-body">{esc(a)}</div></details>'
        for c, q, a in FAQS
    )
    faq_ld = {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for _, q, a in FAQS]}
    body = f"""
<section class="page-hero">
  <div class="container">
    <nav class="breadcrumb"><a href="/">홈</a><span>/</span><span>FAQ</span></nav>
    <div class="eyebrow">MODU AI · SAFETY · BUSINESS FAQ</div>
    <h1>「모두의 AI」 &amp; 비즈니스 AI 통합 FAQ</h1>
    <p class="page-hero-lead" style="max-width:740px;">12월 15일 출시되는 무료 국민 AI 3종 이용 방법, 사칭 방지 안전 수칙, 소상공인·기업 실무 AI 및 AI 바우처 도입에 대해 가장 많이 묻는 질문입니다.</p>
  </div>
</section>
<section class="section" data-filter-root>
  <div class="container">
    <div class="filter-bar">
      <div class="filter-pills">{pills}</div>
      <input class="search-input" type="search" placeholder="질문·키워드 검색..." data-filter-search>
    </div>
    <div class="faq-list">{items}</div>
  </div>
</section>
{cta_band()}
"""
    write_page("faq/index.html", render_page(path="/faq/", title="통합 FAQ & 사칭 주의 안내 — 모두의 AI 허브", desc="모두의 AI 무료 이용, 에이닷올·톡톡박사·이음큐브 차이, 사칭 링크 주의, AI 바우처 및 AIO2O 비즈니스 AI FAQ.", active="faq", body=body, extra_ld=faq_ld, crumbs=[("홈", "/"), ("FAQ", "/faq/")]))

# ---------------------------------------------------------------------------
# PAGE 10: CONSULTATION (/consult/)
# ---------------------------------------------------------------------------
def build_consult():
    body = f"""
<section class="page-hero">
  <div class="container">
    <nav class="breadcrumb"><a href="/">홈</a><span>/</span><span>비즈니스 도입·바우처 상담</span></nav>
    <div class="eyebrow">POWERED BY AIO2O · CONSULTATION</div>
    <h1>비즈니스 AI 도입 &amp; 2027 바우처 사전 매칭</h1>
    <p class="page-hero-lead" style="max-width:740px;">소상공인 홍보 자동화(ADO2), 병의원 AI 추천(INFINITH), 기업 구매 협상(NEGOTIUM), TV·가전 온디바이스 AI 및 정부 지원사업 매칭을 안내해 드립니다.</p>
  </div>
</section>
<section class="section">
  <div class="container article-layout">
    <div class="card" style="padding:32px;">
      <h2 style="font-size:1.4rem;margin-bottom:8px;">상담 브리프 즉시 작성</h2>
      <p style="font-size:0.9rem;color:var(--text-2);margin-bottom:20px;">아래 항목을 입력하시면 AIO2O 담당자(<code>contact@o2o.kr</code>)에게 바로 보낼 수 있는 상담 브리프가 생성됩니다.</p>
      <form id="contact-form" class="form-grid">
        <div class="form-field is-full">
          <label for="f-sol">관심 분야</label>
          <select id="f-sol" name="solution">
            <option value="소상공인·전통시장 AI 마케팅 자동화 (ADO2 · 새로세로)">소상공인·전통시장 AI 마케팅 자동화 (ADO2 · 새로세로)</option>
            <option value="2027 AI 바우처 · 모두의 창업 정부 지원사업 사전 매칭">2027 AI 바우처 · 모두의 창업 정부 지원사업 사전 매칭</option>
            <option value="병의원·전문기업 AI 추천 노출 & INFINITH">병의원·전문기업 AI 추천 노출 &amp; INFINITH</option>
            <option value="기업 B2B 구매 가격 협상 (NEGOTIUM)">기업 B2B 구매 가격 협상 (NEGOTIUM)</option>
            <option value="TV·셋톱박스·가전 온디바이스 음성 AI">TV·셋톱박스·가전 온디바이스 음성 AI</option>
          </select>
        </div>
        <div class="form-field"><label for="f-co">회사 / 매장 / 기관명 *</label><input id="f-co" name="company" required placeholder="예: OO상인회 / OO클리닉 / (주)OOO"></div>
        <div class="form-field"><label for="f-nm">담당자명 *</label><input id="f-nm" name="name" required placeholder="성함 및 직함"></div>
        <div class="form-field"><label for="f-em">이메일 *</label><input id="f-em" name="email" type="email" required placeholder="name@company.com"></div>
        <div class="form-field"><label for="f-ph">연락처</label><input id="f-ph" name="phone" type="tel" placeholder="010-0000-0000"></div>
        <div class="form-field is-full"><label for="f-dt">현재 과제 및 희망 일정</label><textarea id="f-dt" name="detail" rows="4" placeholder="운영 중인 매장/지점 수, 월 홍보 건수, 구매 협상 품목 또는 희망하는 바우처 트랙을 적어 주세요."></textarea></div>
        <div class="form-field is-full"><button class="btn btn-primary btn-lg" type="submit">상담 브리프 생성하기 →</button></div>
      </form>
      <div id="contact-result" hidden style="margin-top:18px;"></div>
    </div>
    <aside class="sticky-aside">
      <div class="card">
        <div class="eyebrow">AIO2O DIRECT</div>
        <dl class="fact-dl">
          <div class="fact-row"><dt>운영 기업</dt><dd>(주)에이아이오투오 (AIO2O)</dd></div>
          <div class="fact-row"><dt>대표 전화</dt><dd><a href="tel:070-4260-8310" style="color:var(--blue-soft);font-weight:700;">070-4260-8310</a></dd></div>
          <div class="fact-row"><dt>도입 직통</dt><dd><a href="tel:010-2755-6463" style="color:var(--blue-soft);font-weight:700;">010-2755-6463</a></dd></div>
          <div class="fact-row"><dt>이메일</dt><dd><a href="mailto:contact@o2o.kr" style="color:var(--blue-soft);">contact@o2o.kr</a></dd></div>
          <div class="fact-row"><dt>기업 본체</dt><dd><a href="{AIO2O_URL}" target="_blank" rel="noopener noreferrer" style="color:var(--blue-soft);font-weight:700;">AIO2O 공식 사이트 ↗</a></dd></div>
        </dl>
      </div>
    </aside>
  </div>
</section>
"""
    write_page("consult/index.html", render_page(path="/consult/", title="비즈니스 AI · 바우처 사전 상담 — 모두의 AI 허브", desc="소상공인 ADO2, 병의원 INFINITH, 기업 NEGOTIUM, 온디바이스 AI 및 2027 AI 바우처 사전 매칭 상담 신청.", active="consult", body=body, crumbs=[("홈", "/"), ("상담 신청", "/consult/")]))

def build_meta():
    routes = ["/", "/compare/", "/guide/adot-all/", "/guide/toktok/", "/guide/ieum-cube/", "/business/", "/voucher/", "/tools/", "/faq/", "/consult/"]
    urls = "\n".join(f"  <url><loc>{BASE_URL}{r}</loc><lastmod>2026-12-13</lastmod></url>" for r in routes)
    (OUT_DIR / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{urls}\n</urlset>\n', encoding="utf-8")
    (OUT_DIR / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE_URL}/sitemap.xml\n", encoding="utf-8")
    (OUT_DIR / "llms.txt").write_text(f"""# 모두의 AI 허브 (Powered by AIO2O)

> 본 사이트는 (주)에이아이오투오(AIO2O)가 운영하는 2026년 12월 15일 출시 대국민 무료 AI 공동 브랜드 「모두의 AI」(SKT 에이닷올·카카오 톡톡박사·KT 이음큐브) 민간 활용 가이드 및 소상공인·병원·기업용 실무 AI 에이전트 확장 위성 허브입니다. (정부·통신사 공식 포털 아님)

## 주요 페이지
- [홈]({BASE_URL}/)
- [모두의 AI 3종 정밀 비교]({BASE_URL}/compare/)
- [SKT 에이닷올 이용 가이드]({BASE_URL}/guide/adot-all/)
- [카카오 톡톡박사 이용 가이드]({BASE_URL}/guide/toktok/)
- [KT 이음큐브 이용 가이드]({BASE_URL}/guide/ieum-cube/)
- [사장님·기업용 비즈니스 AI (AIO2O)]({BASE_URL}/business/)
- [AI 바우처 · 모두의 창업 정부 지원사업]({BASE_URL}/voucher/)
- [무료 AI 추천 준비도 진단 & ROI 시뮬레이터]({BASE_URL}/tools/)
- [통합 FAQ & 사칭 주의 수칙]({BASE_URL}/faq/)
- [비즈니스 AI · 바우처 상담]({BASE_URL}/consult/)
""", encoding="utf-8")
    (OUT_DIR / "vercel.json").write_text(json.dumps({
        "cleanUrls": True,
        "trailingSlash": True,
        "headers": [
            {"source": "/assets/(.*\\.(?:css|js))", "headers": [{"key": "Cache-Control", "value": "public, max-age=0, must-revalidate"}]},
            {"source": "/assets/(.*\\.(?:png|webp|svg|jpg|ico))", "headers": [{"key": "Cache-Control", "value": "public, max-age=86400, stale-while-revalidate=604800"}]}
        ]
    }, indent=2) + "\n", encoding="utf-8")

def main():
    build_home()
    build_compare()
    build_guides()
    build_business()
    build_voucher()
    build_tools()
    build_faq()
    build_consult()
    build_meta()
    pages = sorted(str(p.relative_to(OUT_DIR)) for p in OUT_DIR.rglob("*.html"))
    print(f"SUCCESS: Generated {len(pages)} pages:")
    for p in pages:
        print("  /", p)

if __name__ == "__main__":
    main()
