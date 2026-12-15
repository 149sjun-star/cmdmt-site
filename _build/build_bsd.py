import re, json, os
import pathlib, sys as _s
_s.path.insert(0,str(pathlib.Path(__file__).resolve().parent))
from notes import reads_html
READS=reads_html()
site=str(pathlib.Path(__file__).resolve().parent.parent)
src=open(f'{site}/index.html').read()
style=re.search(r'<style>(.*?)</style>',src,re.S).group(1)
extra = """
/* branded short drama page */
.pg-hero { padding: calc(64px + clamp(56px, 9vw, 130px)) 0 clamp(64px, 8vw, 110px); }
.pg-hero h1 { margin-top: 20px; font-weight: 900; font-size: clamp(44px, 8.4vw, 132px); line-height: 1.02; letter-spacing: -.035em; }
.pg-hero h1 mark { color: var(--accent); }
.pg-hero .lead { margin-top: clamp(22px, 3vw, 36px); max-width: 30em; font-size: clamp(16px, 1.6vw, 21px); color: var(--ink-soft); }
.pg-hero .cta { margin-top: 30px; display: flex; flex-wrap: wrap; gap: 10px; }
.hero-g { display: grid; grid-template-columns: minmax(0, 1.2fr) minmax(0, 1fr); gap: clamp(28px, 4vw, 64px); align-items: end; }
.hero-g h1 { font-size: clamp(44px, 6.8vw, 112px); }
.pg-hero .from { margin-top: 14px; font-size: clamp(15px, 1.4vw, 18px); font-weight: 700; }
.pg-hero .from b { color: var(--accent); }
.hero-reels { display: grid; grid-template-columns: repeat(3, 1fr); gap: clamp(8px, 1vw, 14px); }
.hero-reels img { width: 100%; height: auto; aspect-ratio: 9 / 16; object-fit: cover; background: var(--night); }
.hero-reels p { margin-top: 8px; font-family: var(--mono); font-size: 12px; letter-spacing: .04em; color: var(--ink-soft); }
.hero-reels b { display: block; color: var(--ink); font-family: var(--body); font-size: 14px; }
.hero-reels .cap { grid-column: 1 / -1; margin-top: 0; }
.hero-reels a:hover img { opacity: .85; }
@media (max-width: 900px) { .hero-g { grid-template-columns: 1fr; } .hero-reels { max-width: 440px; } }
.nums .g.two { grid-template-columns: 1fr 1fr; } .nums .g.three { grid-template-columns: repeat(3, 1fr); }
.src { margin-top: 26px; font-family: var(--mono); font-size: 11px; letter-spacing: .04em; color: var(--on-night-soft); line-height: 1.8; }
.src a { text-decoration: underline; text-underline-offset: 3px; }
.own { margin-top: 28px; padding-top: 20px; border-top: 1px solid var(--on-night-soft); font-size: 16px; line-height: 1.8; }
.own a { margin-left: 14px; font-weight: 700; text-decoration: underline; text-underline-offset: 3px; white-space: nowrap; }
.proof { display: grid; grid-template-columns: repeat(6, 1fr); gap: clamp(8px, 1.2vw, 16px); margin-top: clamp(30px, 4vw, 56px); }
.proof a { display: block; } .proof img { width: 100%; height: auto; aspect-ratio: 9 / 16; object-fit: cover; background: var(--night); }
.proof p { margin-top: 10px; font-family: var(--mono); font-size: 12px; letter-spacing: .04em; color: var(--ink-soft); }
.proof b { display: block; color: var(--ink); font-family: var(--body); font-size: 14px; }
.proof a:hover img { opacity: .85; }
.fmt { display: grid; grid-template-columns: repeat(3, 1fr); border-top: 1px solid var(--ink); }
.fmt div { padding: 22px 26px 0 0; } .fmt div + div { padding-left: 26px; border-left: 1px solid var(--line); }
.fmt h3 { font-size: clamp(22px, 2.2vw, 30px); font-weight: 900; letter-spacing: -.02em; }
.fmt .k { font-family: var(--mono); font-size: 12px; letter-spacing: .06em; color: var(--accent); }
.fmt p { margin-top: 10px; color: var(--ink-soft); font-size: 15px; }
.cases { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(20px, 3vw, 40px); border-top: 1px solid var(--line-night); }
.cases div { padding-top: 22px; }
.cases .k { font-family: var(--mono); font-size: 12px; letter-spacing: .06em; color: var(--on-night-soft); }
.cases h3 { margin-top: 8px; font-size: clamp(22px, 2.4vw, 32px); font-weight: 900; letter-spacing: -.02em; }
.cases p { margin-top: 10px; color: var(--on-night-soft); font-size: 15px; max-width: 34em; }
.reads { border-top: 1px solid var(--ink); }
.reads a { display: grid; grid-template-columns: 160px 1fr auto; gap: 20px; align-items: baseline; padding: 22px 0; border-bottom: 1px solid var(--line); }
.reads .k { font-family: var(--mono); font-size: 12px; letter-spacing: .06em; color: var(--ink-mute); }
.reads b { font-size: clamp(19px, 2vw, 26px); font-weight: 900; letter-spacing: -.02em; }
.reads .ar { font-family: var(--display); transition: transform .2s; } .reads a:hover .ar { transform: translateX(4px); } .reads a:hover b { color: var(--accent); }
@media (max-width: 600px) { .reads a { grid-template-columns: 1fr auto; } .reads .k { grid-column: 1 / -1; } }
.contact .lead2 { margin-top: 22px; max-width: 30em; font-size: clamp(16px, 1.6vw, 20px); opacity: .9; }
.contact .btn { margin-top: 34px; border-color: currentColor; } .contact .btn:hover { background: var(--accent-ink); color: var(--accent); }
@media (max-width: 900px) { .proof { grid-template-columns: repeat(3, 1fr); } .fmt { grid-template-columns: 1fr; } .fmt div + div { padding-left: 0; border-left: 0; border-top: 1px solid var(--line); margin-top: 22px; } .cases { grid-template-columns: 1fr; } .nums .g.three { grid-template-columns: 1fr; } .nums .g.three .num + .num { padding-left: 0; border-left: 0; margin-top: 26px; } }
"""
desc='캠디먼트 스튜디오는 브랜드가 이야기의 열쇠가 되는 숏드라마와 단편을 만듭니다. 직접 쓰고 찍은 13픽쳐쇼 릴스는 팔로워 3천 명 계정에서 130만 회를 기록했습니다.'
title='브랜디드 숏드라마 제작 | 캠디먼트 스튜디오 CMDMT'
url='https://cmdmt.com/branded-short-drama/'
ld={"@context":"https://schema.org","@type":"Service","name":"브랜디드 숏드라마 제작","serviceType":"브랜디드 숏드라마·브랜드 단편 영상 제작","description":desc,"url":url,"areaServed":"KR","provider":{"@type":"Organization","name":"캠디먼트 스튜디오","url":"https://cmdmt.com/"}}
html=f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/img/icon-512.png" type="image/png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<meta name="description" content="{desc}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="캠디먼트 스튜디오">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://cmdmt.com/img/og.jpg">
<meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{json.dumps(ld,ensure_ascii=False)}</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-BYBW2C9RHL"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-BYBW2C9RHL');
</script>
<script>
  (function(c,l,a,r,i,t,y){{
    c[a]=c[a]||function(){{(c[a].q=c[a].q||[]).push(arguments)}};
    t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
    y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
  }})(window, document, "clarity", "script", "zmqsk7pjja");
</script>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=IBM+Plex+Mono:wght@400;500&family=Noto+Sans+KR:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>{style}{extra}</style>
</head>
<body>
<header class="top">
  <div class="wrap">
    <a class="mark" href="/" aria-label="캠디먼트 스튜디오 홈">CMDMT<small>캠디먼트 스튜디오</small></a>
    <nav class="nav" aria-label="주요 메뉴">
      <a href="/#works">Works</a>
      <a href="/#shorts">Short-form</a>
      <a href="/#clients">Clients</a>
      <a href="/#process">Process</a>
      <a href="/branded-short-drama/" aria-current="page" style="opacity:1">Short Drama</a>
    </nav>
    <a class="btn" href="/#contact">프로젝트 문의 <span class="ar">→</span></a>
  </div>
</header>
<main>
<section class="pg-hero">
  <div class="wrap hero-g">
    <div>
    <p class="label"><i></i>Branded Short Drama</p>
    <h1>브랜디드<br><mark>숏드라마</mark> 제작</h1>
    <p class="lead">광고는 넘겨도 이야기는 끝까지 봅니다. 캠디먼트 스튜디오는 브랜드가 이야기의 열쇠가 되는 숏드라마와 단편을 기획부터 편집까지 만듭니다.</p>
    <p class="from"><b>13픽쳐쇼</b>를 만드는 스튜디오입니다</p>
    <div class="cta"><a class="btn fill" href="/#contact">프로젝트 문의 <span class="ar">→</span></a><a class="btn" href="/#works">작업 보기 <span class="ar">→</span></a></div>
    </div>
    <div class="hero-reels">
      <a href="#proof"><img src="/img/reel-13p-01.jpg" alt="13픽쳐쇼 릴스 중고거래" width="720" height="1280"><p><b>중고거래</b>130만 회</p></a>
      <a href="#proof"><img src="/img/reel-13p-02.jpg" alt="13픽쳐쇼 릴스 엘리베이터" width="720" height="1280"><p><b>엘리베이터</b>120만 회</p></a>
      <a href="#proof"><img src="/img/reel-13p-03.jpg" alt="13픽쳐쇼 릴스 뺑소니 목격자" width="720" height="1280"><p><b>뺑소니 목격자</b>87만 회</p></a>
      <p class="cap">13픽쳐쇼 인스타그램 릴스 · 2026년 12월 1일 기준</p>
    </div>
  </div>
</section>

<section class="night nums">
  <div class="wrap">
    <p class="label"><i></i>Why now</p>
    <div class="g two">
      <div class="num"><b>130%+</b><span>국내 유튜브 숏폼 드라마 관련 조회수 증가<br>2025년 7월–2026년 6월, 전년 대비</span></div>
      <div class="num"><b>6,500<u>억 원</u></b><span>2024년 국내 숏드라마 시장 규모 추산<br>카카오벤처스</span></div>
    </div>
    <p class="src">출처: <a href="https://blog.youtube/intl/ko-kr/culture-and-trends/the-evolution-of-web-series-on-youtube-microdramas-kr/" rel="noopener">YouTube 공식 블로그, 유튜브 웹시리즈의 진화: 숏폼 드라마(2026)</a> · <a href="https://kocca.kr/trendott/2026/vol02/spotlight_1.html" rel="noopener">한국콘텐츠진흥원, 트렌드 OTT 2026 vol.2</a></p>
  </div>
</section>

<section class="sec" id="proof">
  <div class="wrap">
    <div class="head">
      <div>
        <p class="label"><i></i>Proof · 13픽쳐쇼</p>
        <h2>직접 쓰고 찍은<br>이야기로 증명합니다</h2>
      </div>
      <p class="sub">자체 채널 13픽쳐쇼에서 기획, 각본, 연출, 촬영, 편집을 모두 직접 합니다. 광고비 없이 이야기만으로 사람을 모았습니다.</p>
    </div>
    <div class="nums night" style="padding:clamp(30px,4vw,56px) clamp(20px,3vw,40px)">
      <div class="g three" style="margin-top:0">
        <div class="num"><b>130<u>만</u></b><span>릴스 한 편 조회수<br>팔로워 3천 명 계정</span></div>
        <div class="num"><b>8<u>편</u></b><span>조회수 10만 회를 넘긴 릴스</span></div>
        <div class="num"><b>68<u>만</u></b><span>유튜브 단편 ‘그래서 죽이기로 했다’</span></div>
      </div>
      <p class="asof">인스타그램 @13pictureshow · 유튜브 @13picshow · 2026년 12월 1일 기준</p>
    </div>
    <div class="proof">
      <a href="https://www.instagram.com/reel/DNiS4WHyvKt/" rel="noopener"><img src="/img/reel-13p-01.jpg" alt="13픽쳐쇼 릴스 중고거래" loading="lazy" width="720" height="1280"><p><b>중고거래</b>130만 회</p></a>
      <a href="https://www.instagram.com/reel/DViaW8sD69V/" rel="noopener"><img src="/img/reel-13p-02.jpg" alt="13픽쳐쇼 릴스 엘리베이터" loading="lazy" width="720" height="1280"><p><b>엘리베이터</b>120만 회</p></a>
      <a href="https://www.instagram.com/reel/DMheTipP4JN/" rel="noopener"><img src="/img/reel-13p-03.jpg" alt="13픽쳐쇼 릴스 뺑소니 목격자" loading="lazy" width="720" height="1280"><p><b>뺑소니 목격자</b>87만 회</p></a>
      <a href="https://www.instagram.com/reel/DZUE6mFp6Y6/" rel="noopener"><img src="/img/reel-13p-04.jpg" alt="13픽쳐쇼 릴스 도시괴담 EP.1" loading="lazy" width="720" height="1280"><p><b>도시괴담 EP.1</b>39만 회</p></a>
      <a href="https://www.instagram.com/reel/DYeZMPHpjEy/" rel="noopener"><img src="/img/reel-13p-07.jpg" alt="13픽쳐쇼 릴스 위험한 취업" loading="lazy" width="720" height="1280"><p><b>위험한 취업</b>27만 회</p></a>
      <a href="https://www.instagram.com/reel/DUsCQ4Ljxrq/" rel="noopener"><img src="/img/reel-13p-08.jpg" alt="13픽쳐쇼 릴스 10억 버튼" loading="lazy" width="720" height="1280"><p><b>10억 버튼</b>27만 회</p></a>
    </div>
  </div>
</section>

<section class="sec" style="padding-top:0">
  <div class="wrap">
    <div class="head"><div><p class="label"><i></i>Formats</p><h2>이렇게 만듭니다</h2></div></div>
    <div class="fmt">
      <div><p class="k">01 · 릴스 · 쇼츠</p><h3>시리즈형 숏드라마</h3><p>1~2분짜리 이야기를 여러 편으로 나눠 공개합니다. 다음 편이 궁금해지는 지점에서 끊습니다.</p></div>
      <div><p class="k">02 · 유튜브</p><h3>브랜디드 단편</h3><p>10~20분 단편 안에서 제품이 사건을 열거나 푸는 장면이 됩니다.</p></div>
      <div><p class="k">03 · 함께 제작</p><h3>본편과 숏폼</h3><p>단편 한 편을 찍고, 같은 촬영본으로 숏폼 클립까지 만듭니다.</p></div>
    </div>
  </div>
</section>

<section class="sec" id="process" style="padding-top:0">
  <div class="wrap">
    <div class="head"><div><p class="label"><i></i>Process</p><h2>진행 방식</h2></div></div>
    <ol class="steps">
      <li><p class="n">01</p><h3>듣기</h3><p>제품과 고객, 영상을 공개할 채널을 먼저 듣습니다.</p></li>
      <li><p class="n">02</p><h3>컨셉 한 줄</h3><p>브랜드가 이야기의 열쇠가 되는 한 줄을 찾아 제안합니다.</p></li>
      <li><p class="n">03</p><h3>각본</h3><p>설명하지 않고 보여주는 장면으로 씁니다.</p></li>
      <li><p class="n">04</p><h3>촬영 · 편집</h3><p>연출부터 색보정, 사운드까지 마쳐 납품합니다.</p></li>
    </ol>
    <p class="area">서울 · 경기 기본 / 그 외 지역은 출장 촬영</p>
  </div>
</section>

<section class="sec night">
  <div class="wrap">
    <div class="head"><div><p class="label"><i></i>Case · 다른 브랜드의 사례</p><h2>브랜드는 이야기의<br>열쇠가 됩니다</h2></div></div>
    <div class="cases">
      <div><p class="k">BMW · 2001–2002</p><h3>The Hire</h3><p>BMW를 모는 운전사가 주인공인 온라인 단편 8편. 1억 회 넘게 재생됐고, 칸 라이언즈는 이 작품을 계기로 티타늄 부문을 만들었습니다.</p></div>
      <div><p class="k">Crocs · 2026</p><h3>Charmed to Meet You</h3><p>숏드라마 앱 ReelShort에 공개. 크록스에 다는 지비츠 참이 이야기의 중심 장치이고, 1,000만 회 가까이 재생돼 후속편이 나왔습니다.</p></div>
    </div>
    <p class="src">출처: <a href="https://press.bmwgroup.com/usa/article/detail/T0263898EN_US/bmw-of-north-america-announces-the-return-of-bmw-films-with-the-escape" rel="noopener">BMW 그룹 보도자료(2016)</a> · <a href="https://www.marketingdive.com/trendline/top-five-stories-marketing-dive/371/" rel="noopener">Marketing Dive(2026)</a></p>
    <p class="own">캠디먼트 스튜디오가 브랜드와 함께 만든 작업도 볼 수 있습니다 <a href="/#clients">함께한 브랜드 →</a> <a href="/#works">만든 영상 →</a></p>
  </div>
</section>

<section class="sec" id="guide">
  <div class="wrap">
    <div class="head"><div><p class="label"><i></i>Guide · 제작 가이드</p><h2>의뢰 전에<br>읽어 보세요</h2></div></div>
    <div class="reads">
{READS}
    </div>
  </div>
</section>

<section class="contact">
  <div class="wrap">
    <p class="label"><i></i>Contact</p>
    <h2>다음 이야기를<br>함께 만들어요</h2>
    <p class="lead2">제품과 고객 이야기를 먼저 들려주세요. 컨셉 한 줄은 거기서 시작합니다.</p>
    <a class="btn" href="/#contact">문의 남기기 <span class="ar">→</span></a>
  </div>
</section>
</main>
<footer>
  <div class="wrap">
    <p class="giant" aria-hidden="true">CMDMT</p>
    <div class="fine">
      <p>캠디먼트 스튜디오 · Camdiment Studio · cmdmt.com © 2026</p>
      <div class="links">
        <a href="https://www.youtube.com/@13picshow">YouTube</a>
        <a href="https://www.instagram.com/13pictureshow/">Instagram</a>
        <a href="/notes/">제작 가이드</a>
        <a href="/privacy/">개인정보 처리방침</a>
        <a href="/">홈으로</a>
      </div>
    </div>
  </div>
</footer>
</body>
</html>
'''
os.makedirs(f'{site}/branded-short-drama',exist_ok=True)
import sys; sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent)); from noperiod import transform
html=transform(html)
open(f'{site}/branded-short-drama/index.html','w').write(html)
print(len(html))
