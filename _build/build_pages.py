import re, json, os, sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from noperiod import transform
from notes import reads_html

site = str(pathlib.Path(__file__).resolve().parent.parent)
src = open(f'{site}/_build/legacy_index.html').read()  # 가이드 글은 예전 홈 스타일을 그대로 씀 (2026-12-16 홈 개편)
style = re.search(r'<style>(.*?)</style>', src, re.S).group(1)
extra = """
/* article pages */
.pg-hero { padding: calc(64px + clamp(48px, 7vw, 100px)) 0 clamp(36px, 5vw, 64px); }
.pg-hero h1 { margin-top: 20px; font-weight: 900; font-size: clamp(34px, 5.6vw, 84px); line-height: 1.1; letter-spacing: -.035em; max-width: 16em; }
.pg-hero .lead { margin-top: clamp(18px, 2.4vw, 28px); max-width: 34em; font-size: clamp(16px, 1.5vw, 20px); color: var(--ink-soft); }
.pg-hero .meta { margin-top: 18px; font-family: var(--mono); font-size: 12px; letter-spacing: .06em; color: var(--ink-mute); }
.art { padding: 0 0 clamp(80px, 10vw, 140px); }
.art .body { max-width: 720px; border-top: 1px solid var(--ink); padding-top: clamp(28px, 3vw, 40px); }
.art h2 { margin-top: clamp(40px, 5vw, 64px); font-size: clamp(22px, 2.4vw, 30px); font-weight: 900; letter-spacing: -.02em; line-height: 1.35; }
.art h2:first-child { margin-top: 0; }
.art p { margin-top: 16px; font-size: 17px; line-height: 1.85; color: var(--ink); }
.art ul, .art ol { margin: 16px 0 0; padding-left: 1.3em; font-size: 17px; line-height: 1.85; }
.art li + li { margin-top: 8px; }
.art li b, .art p b { font-weight: 700; }
.art a { text-decoration: underline; text-underline-offset: 3px; }
.art .box { margin-top: 24px; padding: 22px 24px; background: var(--paper-2); font-size: 16px; }
.art .box p { margin-top: 0; font-size: 16px; } .art .box p + p { margin-top: 10px; }
.art table { width: 100%; margin-top: 16px; border-collapse: collapse; font-size: 15px; line-height: 1.7; }
.art th, .art td { text-align: left; vertical-align: top; padding: 10px 12px 10px 0; border-top: 1px solid var(--line); }
.art th { width: 9em; font-weight: 700; }
.art .srcs { margin-top: clamp(40px, 5vw, 60px); padding-top: 20px; border-top: 1px solid var(--line); font-family: var(--mono); font-size: 12px; letter-spacing: .02em; line-height: 1.9; color: var(--ink-soft); }
.art .srcs ol { font-size: 12px; line-height: 1.9; }
.art sup.fn { font-family: var(--mono); font-size: .62em; margin-left: 2px; white-space: nowrap; }
.art sup.fn a { text-decoration: none; color: var(--accent); padding: 0 1px; }
.art sup.fn a:hover { text-decoration: underline; }
.art .srcs li:target { background: var(--paper-2); }
.art .cta { margin-top: clamp(40px, 5vw, 60px); display: flex; flex-wrap: wrap; gap: 10px; }
.art .cta a { text-decoration: none; }
.reads { border-top: 1px solid var(--ink); max-width: 960px; }
.reads a { display: grid; grid-template-columns: 160px 1fr auto; gap: 20px; align-items: baseline; padding: 22px 0; border-bottom: 1px solid var(--line); }
.reads .k { font-family: var(--mono); font-size: 12px; letter-spacing: .06em; color: var(--ink-mute); }
.reads b { font-size: clamp(19px, 2vw, 26px); font-weight: 900; letter-spacing: -.02em; }
.reads .ar { font-family: var(--display); transition: transform .2s; } .reads a:hover .ar { transform: translateX(4px); } .reads a:hover b { color: var(--accent); }
@media (max-width: 600px) { .reads a { grid-template-columns: 1fr auto; } .reads .k { grid-column: 1 / -1; } .art th { width: 6.5em; } }
"""

NAV = """<header class="top">
  <div class="wrap">
    <a class="mark" href="/" aria-label="캠디먼트 스튜디오 홈">CMDMT<small>캠디먼트 스튜디오</small></a>
    <nav class="nav" aria-label="주요 메뉴">
      <a href="/#works">Works</a>
      <a href="/#shorts">Short-form</a>
      <a href="/#clients">Clients</a>
      <a href="/#process">Process</a>
      <a href="/branded-short-drama/">Short Drama</a>
    </nav>
    <a class="btn" href="/#contact">프로젝트 문의 <span class="ar">→</span></a>
  </div>
</header>"""

FOOT = """<footer>
  <div class="wrap">
    <p class="giant" aria-hidden="true">CMDMT</p>
    <div class="fine">
      <p>캠디먼트 스튜디오 · Camdiment Studio · cmdmt.com © 2026</p>
      <div class="links">
        <a href="https://www.youtube.com/@13picshow">YouTube</a>
        <a href="https://www.instagram.com/13pictureshow/">Instagram</a>
        <a href="/branded-short-drama/">브랜디드 숏드라마 제작</a>
        <a href="/notes/">제작 가이드</a>
        <a href="/privacy/">개인정보 처리방침</a>
        <a href="/">홈으로</a>
      </div>
    </div>
  </div>
</footer>"""


def footnotes(body):
    # 본문 <sup>2 4</sup> → [2][4] 링크, 출처 목록 <li>에 src-번호 id
    body = re.sub(r'<sup>([\d ]+)</sup>',
                  lambda m: '<sup class="fn">' + ''.join(f'<a href="#src-{n}">[{n}]</a>' for n in m.group(1).split()) + '</sup>',
                  body)
    def number_srcs(m):
        k = iter(range(1, 100))
        return re.sub(r'<li>', lambda _: f'<li id="src-{next(k)}">', m.group(0))
    return re.sub(r'<div class="srcs">.*?</ol>', number_srcs, body, flags=re.S)


def page(path, title, desc, body, ld=None, noindex=False):
    body = footnotes(body)
    url = 'https://cmdmt.com' + path
    ldtag = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n' if ld else ''
    robots = '<meta name="robots" content="noindex">\n' if noindex else ''
    html = f'''<!DOCTYPE html>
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
{robots}<meta property="og:type" content="article">
<meta property="og:site_name" content="캠디먼트 스튜디오">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://cmdmt.com/img/og.jpg">
<meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary_large_image">
{ldtag}<script async src="https://www.googletagmanager.com/gtag/js?id=G-BYBW2C9RHL"></script>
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
{NAV}
<main>
{body}
</main>
{FOOT}
</body>
</html>
'''
    html = transform(html)
    os.makedirs(site + path, exist_ok=True)
    open(site + path + 'index.html', 'w').write(html)
    print(path, len(html))


def article_ld(path, headline, desc, date="2026-12-02"):
    return {"@context": "https://schema.org", "@type": "Article", "headline": headline, "description": desc,
            "datePublished": date, "dateModified": date, "inLanguage": "ko",
            "mainEntityOfPage": "https://cmdmt.com" + path, "image": "https://cmdmt.com/img/og.jpg",
            "author": {"@type": "Organization", "name": "캠디먼트 스튜디오", "url": "https://cmdmt.com/"},
            "publisher": {"@type": "Organization", "name": "캠디먼트 스튜디오", "logo": {"@type": "ImageObject", "url": "https://cmdmt.com/img/icon-512.png"}}}


CTA = """<div class="cta"><a class="btn fill" href="/#contact">프로젝트 문의 <span class="ar">→</span></a><a class="btn" href="/branded-short-drama/">브랜디드 숏드라마 제작 <span class="ar">→</span></a></div>"""

# ---------- 1. 편수·길이 ----------
p1 = '/notes/short-drama-episodes/'
h1 = '브랜드 숏드라마, 몇 편·몇 분으로 만들까'
d1 = '브랜드 숏드라마를 기획할 때 먼저 정하는 편수와 길이 해외 브랜드 사례와 공개 채널별 구성 방법을 정리했습니다'
b1 = f"""<section class="pg-hero">
  <div class="wrap">
    <p class="label"><i></i>Guide · 편수와 길이</p>
    <h1>브랜드 숏드라마,<br>몇 편·몇 분으로 만들까</h1>
    <p class="lead">브랜드 숏드라마를 기획할 때 가장 먼저 정하는 건 편수와 한 편의 길이입니다. 이 두 가지가 촬영 분량과 제작비, 그리고 시청자가 끝까지 따라오는지를 함께 결정합니다.</p>
    <p class="meta">캠디먼트 스튜디오 · 2026년 12월 2일</p>
  </div>
</section>
<section class="art">
  <div class="wrap">
    <div class="body">
      <h2>최근 사례는 한 편 1분 안팎, 다섯 편</h2>
      <p>신발 브랜드 크록스는 2026년 2월 숏드라마 앱 ReelShort에 ‘Charmed to Meet You’를 공개했습니다. 다섯 편짜리 로맨틱 코미디이고 한 편은 60초에서 90초 사이입니다.<sup>1</sup></p>
      <p>이야기는 한 직원의 실제 경험에서 시작했습니다. 주인공이 이웃의 크록스에 자기 지비츠 참을 하나 달아 두면서 두 사람의 주고받기가 시작되고, 제품이 그대로 이야기의 장치가 됩니다.<sup>2</sup><br>공개 직후 앱에 올라 있던 250편이 넘는 작품 가운데 인기 4위까지 올랐다고 합니다.<sup>2</sup></p>
      <h2>긴 호흡도 있습니다: 10분 단편 여덟 편</h2>
      <p>BMW의 ‘The Hire’는 2001년과 2002년 두 시즌에 걸쳐 단편 여덟 편을 온라인에 공개했습니다.<sup>3</sup><br>한 편은 평균 10분 정도이고, 여덟 편을 모두 합치면 64분 분량입니다.<sup>4</sup><br>짧게 끊어 보는 숏드라마와 달리, 한 편 한 편을 완결된 단편으로 만든 방식입니다.</p>
      <h2>공개할 채널이 길이를 정합니다</h2>
      <p>편수와 길이는 영상을 어디에 올리느냐에서 출발합니다.</p>
      <ul>
        <li><b>릴스 · 쇼츠 · 숏드라마 앱</b> 세로 화면에 1~2분짜리 이야기를 여러 편으로 나눕니다. 한 편 안에서 사건 하나가 열리고, 다음 편으로 넘어갈 이유가 생겨야 합니다.</li>
        <li><b>유튜브</b> 10~20분 단편 한 편 안에서 제품이 사건을 열거나 푸는 장면이 됩니다. 같은 촬영본으로 숏폼 클립을 함께 만들면 짧은 채널까지 이어집니다.</li>
      </ul>
      <h2>편을 어디서 끊을까</h2>
      <p>여러 편으로 나눌 때는 편마다 질문 하나를 남기고 끝냅니다. 누가 보냈는지, 왜 그랬는지, 다음에 무슨 일이 생길지처럼 시청자가 답을 알고 싶어지는 지점입니다. 편이 끝나는 자리가 곧 다음 편을 여는 이유가 됩니다.</p>
      <div class="box">
        <p><b>13픽쳐쇼에서 확인한 것</b></p>
        <p>캠디먼트 스튜디오가 직접 쓰고 찍는 13픽쳐쇼에서는 1분 안팎의 단편 릴스 한 편이 팔로워 3천 명 계정에서 130만 회 재생됐습니다. 짧은 길이 안에서도 이야기가 완결되면 사람들은 끝까지 봅니다.</p>
      </div>
      <p>편수와 길이는 공개 채널, 예산, 일정에 맞춰 함께 정합니다. 제품과 고객 이야기를 먼저 들려주세요.</p>
      {CTA}
      <div class="srcs">
        <p>출처</p>
        <ol>
          <li><a href="https://www.modernretail.co/marketing/brands-briefing-why-crocs-davids-bridal-and-stockx-are-embracing-episodic-content/" rel="noopener">Modern Retail, Brands Briefing: Why Crocs, David’s Bridal and StockX are embracing episodic content (2026)</a></li>
          <li><a href="https://www.fastcompany.com/91543096/microdramas-just-might-be-the-next-metaverse" rel="noopener">Fast Company, Microdramas just might be the next metaverse (2026)</a></li>
          <li><a href="https://press.bmwgroup.com/usa/article/detail/T0263898EN_US/bmw-of-north-america-announces-the-return-of-bmw-films-with-the-escape" rel="noopener">BMW of North America 보도자료 (2016)</a></li>
          <li><a href="https://en.wikipedia.org/wiki/The_Hire" rel="noopener">Wikipedia, The Hire</a></li>
        </ol>
      </div>
    </div>
  </div>
</section>"""
page(p1, f'{h1} | 캠디먼트 스튜디오 CMDMT', d1, b1, article_ld(p1, h1, d1))

# ---------- 2. 제작비 ----------
p2 = '/notes/short-drama-budget/'
h2 = '브랜드 숏드라마 제작비는 무엇으로 정해질까'
d2 = '같은 길이의 영상도 제작비는 크게 다릅니다 브랜드 숏드라마 예산을 움직이는 요소와 견적 요청 전에 정리하면 좋은 것을 정리했습니다'
b2 = f"""<section class="pg-hero">
  <div class="wrap">
    <p class="label"><i></i>Guide · 예산</p>
    <h1>브랜드 숏드라마 제작비는<br>무엇으로 정해질까</h1>
    <p class="lead">같은 3분짜리 영상이라도 제작비는 크게 다릅니다. 차이를 만드는 건 길이보다 무엇을, 얼마나 찍느냐입니다.</p>
    <p class="meta">캠디먼트 스튜디오 · 2026년 12월 2일</p>
  </div>
</section>
<section class="art">
  <div class="wrap">
    <div class="body">
      <h2>예산을 움직이는 기본 요소</h2>
      <p>기업과 영상 제작사를 연결하는 플랫폼 드롭샷매치는 예산에 영향을 주는 요소로 영상 길이, 촬영 포함 여부, 그래픽 포함 여부와 종류, 스튜디오나 모델 섭외 여부를 꼽습니다. 예산을 정할 때 가장 중요한 기준으로 참고 영상을 듭니다.<sup>1</sup></p>
      <h2>숏드라마에 맞춰 풀어 보면</h2>
      <ol>
        <li><b>편수와 길이</b> 편이 늘어나면 대본과 촬영 분량이 함께 늘어납니다.</li>
        <li><b>출연자</b> 배우가 몇 명인지, 며칠 나오는지가 비용에 바로 반영됩니다.</li>
        <li><b>장소</b> 장소가 바뀔 때마다 이동과 조명 세팅에 시간이 듭니다.</li>
        <li><b>촬영 일수</b> 위의 세 가지가 합쳐져 결정되고, 현장 인력 비용을 좌우합니다.</li>
        <li><b>후반 작업</b> 색보정, 사운드, 그래픽, 자막 범위에 따라 달라집니다.</li>
      </ol>
      <h2>예산 안에서 이야기를 지키는 설계</h2>
      <ul>
        <li><b>장소를 줄입니다</b> 한두 공간에서 벌어지는 이야기는 촬영 일수를 줄이고, 그만큼 장면의 밀도에 시간을 쓸 수 있습니다.</li>
        <li><b>출연자는 이야기에 필요한 만큼만</b> 인물이 적을수록 관계가 선명해지는 이야기도 많습니다.</li>
        <li><b>한 번 찍어 여러 번 씁니다</b> 본편과 숏폼 클립을 같은 촬영본으로 만들면 채널마다 따로 찍지 않아도 됩니다.</li>
      </ul>
      <h2>견적을 요청하기 전에 정리하면 좋은 것</h2>
      <p>드롭샷매치의 견적 요청서도 제작 목적과 영상 스타일, 일정, 편수, 길이, 예산, 참고 영상을 묻습니다.<sup>2</sup><br>이 정도만 정리돼 있어도 첫 대화가 훨씬 구체적이 됩니다.</p>
      <ul>
        <li>영상으로 얻고 싶은 것 (인지도, 제품 이해, 구매 등)</li>
        <li>공개할 채널 (유튜브, 릴스·쇼츠, 광고 집행 여부)</li>
        <li>원하는 편수와 길이, 공개 시점</li>
        <li>예산 범위 (정하지 않았다면 그대로 말씀해 주셔도 됩니다)</li>
        <li>마음에 드는 참고 영상 한두 편</li>
      </ul>
      <p>캠디먼트 스튜디오는 제품과 고객 이야기를 먼저 듣고, 예산 안에서 이야기가 가장 살아나는 구성을 찾아 제안합니다.</p>
      {CTA}
      <div class="srcs">
        <p>출처</p>
        <ol>
          <li><a href="https://docs.channel.io/dropshotmatch/ko/articles/%EB%B9%84%EA%B5%90-%EA%B2%AC%EC%A0%81-%EC%83%98%ED%94%8C-%EB%AF%B8%EB%A6%AC%EB%B3%B4%EA%B8%B0--3847d873" rel="noopener">드롭샷매치 고객센터, 비교 견적 샘플 미리보기</a></li>
          <li><a href="https://docs.channel.io/dropshotmatch/ko/articles/%EB%B9%84%EA%B5%90-%EA%B2%AC%EC%A0%81-%EB%B0%9B%EA%B8%B0--88eb456d" rel="noopener">드롭샷매치 고객센터, 비교 견적 받기</a></li>
        </ol>
      </div>
    </div>
  </div>
</section>"""
page(p2, f'{h2} | 캠디먼트 스튜디오 CMDMT', d2, b2, article_ld(p2, h2, d2))

# ---------- 3. 광고 표시 ----------
p3 = '/notes/branded-content-disclosure/'
h3 = '브랜드 숏드라마, 광고 표시는 어떻게 해야 할까'
d3 = '브랜드가 제작비나 제품을 지원한 숏드라마를 크리에이터 채널에 올릴 때 지켜야 할 광고 표시 기준을 공정거래위원회 추천·보증 심사지침을 바탕으로 정리했습니다'
b3 = f"""<section class="pg-hero">
  <div class="wrap">
    <p class="label"><i></i>Guide · 광고 표시</p>
    <h1>브랜드 숏드라마,<br>광고 표시는 어떻게 해야 할까</h1>
    <p class="lead">브랜드가 제작비를 내거나 제품을 지원한 숏드라마를 크리에이터 채널에 올린다면, 보는 사람이 광고라는 사실을 알 수 있게 표시해야 합니다. 공정거래위원회 기준을 실제 제작 흐름에 맞춰 정리했습니다.</p>
    <p class="meta">캠디먼트 스튜디오 · 2026년 12월 2일</p>
  </div>
</section>
<section class="art">
  <div class="wrap">
    <div class="body">
      <h2>언제 표시해야 할까</h2>
      <p>기준은 공정거래위원회의 ‘추천·보증 등에 관한 표시·광고 심사지침’입니다. 광고주와 콘텐츠를 올리는 쪽 사이에 경제적 이해관계가 있으면 그 사실을 공개해야 합니다.<sup>1</sup><br>제품을 무료로 받았다면 ‘상품 협찬’, 광고비를 받았다면 ‘광고’처럼 대가의 종류가 드러나는 말로 씁니다.<sup>2</sup></p>
      <p>이 지침은 법령 그 자체는 아니지만, 표시광고법이 금지하는 기만적인 광고에 해당하는지 판단할 때 쓰는 공정위의 실무 기준입니다.<sup>3</sup></p>
      <h2>영상에서는 어디에 넣을까</h2>
      <ul>
        <li><b>제목이나 영상 안</b> 동영상이 중심인 콘텐츠는 게시물 제목이나 영상 안에 표시 문구를 넣습니다.<sup>4</sup></li>
        <li><b>시작과 끝, 그리고 반복</b> 영상 전체가 제품을 알리는 내용이라면 시작과 끝에 넣고 중간에도 반복합니다. 일부 구간만 해당한다면 그 구간의 시작과 끝에 넣습니다.<sup>1</sup></li>
        <li><b>유튜브 배너만으로는 부족</b> 유튜브의 ‘유료 광고 포함’ 배너는 영상 시작 부분에만 나오므로 중간과 끝에는 따로 표시해야 합니다.<sup>2</sup></li>
      </ul>
      <h2>피해야 할 표시</h2>
      <ul>
        <li>‘더보기’를 눌러야 보이는 설명란, 게시물 중간, 댓글, 별도 페이지에만 적는 것<sup>1</sup></li>
        <li>‘sponsored’, ‘partner’, ‘thanks to’, ‘Collaboration’처럼 대가 관계가 분명하지 않은 표현<sup>1</sup></li>
      </ul>
      <p>대신 ‘유료 광고 포함’, ‘광고’, ‘협찬 받음’처럼 누구나 바로 알아볼 수 있는 말을 씁니다.<sup>3</sup></p>
      <h2>이야기를 해치지 않고 넣는 방법</h2>
      <p>숏드라마는 첫 몇 초에 이야기로 끌어들여야 해서, 표시 문구를 어디에 둘지 미리 설계해 두는 편이 좋습니다.</p>
      <ul>
        <li><b>시리즈라면 편마다</b> 한 편만 보는 사람도 있으니 편마다 같은 위치에 표시합니다.</li>
        <li><b>타이틀과 엔딩을 활용</b> 오프닝 타이틀 화면과 엔딩 크레딧에 문구를 넣으면 장면을 가리지 않고 시작과 끝을 함께 챙길 수 있습니다.</li>
        <li><b>자막 줄과 겹치지 않게</b> 화면 한쪽에 작게 고정해 두면 대사 자막과 부딪히지 않습니다.</li>
      </ul>
      <div class="box">
        <p><b>참고</b></p>
        <p>이 글은 공개된 공정위 지침과 관련 보도를 정리한 것이고 법률 자문이 아닙니다. 구체적인 사안은 공정거래위원회의 경제적 이해관계 표시 안내서를 직접 확인하거나 전문가와 상의하세요.</p>
      </div>
      <p>표시 위치는 기획 단계에서 미리 정해 두면 공개 직전에 다시 손볼 일이 줄어듭니다.</p>
      {CTA}
      <div class="srcs">
        <p>출처</p>
        <ol>
          <li><a href="https://www.inews24.com/view/1295063" rel="noopener">아이뉴스24, 내일부터 ‘뒷광고’ 금지 … 공정위, 가이드라인 발표 (2020)</a></li>
          <li><a href="https://news.tf.co.kr/read/ogmeta/1809883.htm" rel="noopener">더팩트, 내일부터 SNS ‘뒷광고’ 금지 … 협찬·광고 명확히 밝혀야 (2020)</a></li>
          <li><a href="https://www.lawtimes.co.kr/news/articleView.html?idxno=228953" rel="noopener">법률신문, 공정거래위원회 ‘추천·보증 심사지침’ 칼럼</a></li>
          <li><a href="https://www.lawtimes.co.kr/news/articleView.html?idxno=164043" rel="noopener">법률신문, 개정 추천·보증 심사지침 해설</a></li>
        </ol>
      </div>
    </div>
  </div>
</section>"""
page(p3, f'{h3} | 캠디먼트 스튜디오 CMDMT', d3, b3, article_ld(p3, h3, d3))

# ---------- 4. 브리프 ----------
p4 = '/notes/video-production-brief/'
h4 = '브랜드 영상 제작 의뢰, 브리프에는 무엇을 적을까'
d4 = '브랜드 숏드라마나 브랜드 필름을 의뢰하기 전에 쓰는 브리프에 꼭 들어가야 할 항목과 흔히 놓치는 점을 여러 제작 가이드를 바탕으로 정리했습니다'
b4 = f"""<section class="pg-hero">
  <div class="wrap">
    <p class="label"><i></i>Guide · 브리프</p>
    <h1>브랜드 영상 제작 의뢰,<br>브리프에는 무엇을 적을까</h1>
    <p class="lead">제작사에 보내는 첫 문서가 브리프입니다. 길 필요는 없지만, 몇 가지가 빠지면 견적도 기획도 서로 다른 그림을 보고 시작하게 됩니다. 여러 제작 가이드가 공통으로 꼽는 항목을 숏드라마와 브랜드 필름에 맞춰 정리했습니다.</p>
    <p class="meta">캠디먼트 스튜디오 · 2026년 12월 7일</p>
  </div>
</section>
<section class="art">
  <div class="wrap">
    <div class="body">
      <h2>브리프는 한두 장이면 충분합니다</h2>
      <p>영상 기획 도구 Celtx의 가이드는 브리프 분량으로 한두 페이지를 권하고, 너무 막연한 브리프만큼 너무 많은 걸 담은 브리프도 피하라고 말합니다.<sup>3</sup><br>정해진 양식이 꼭 필요한 것도 아닙니다. 중요한 건 아래 항목이 빠짐없이, 구체적으로 적혀 있는지입니다.<sup>1</sup></p>
      <h2>꼭 들어가야 할 여덟 가지</h2>
      <ol>
        <li><b>왜 만드는가</b> 인지도, 제품 이해, 구매, 채널 구독처럼 영상으로 얻고 싶은 것을 적습니다. 가능하면 조회수나 전환처럼 잴 수 있는 목표를 함께 둡니다.<sup>2 4</sup></li>
        <li><b>누구에게 보여 주는가</b> ‘2030 여성’보다 ‘퇴근길에 릴스로 쇼핑 정보를 찾는 직장인’처럼 좁게 적을수록 이야기가 선명해집니다.<sup>2 3</sup></li>
        <li><b>남기고 싶은 메시지 하나</b> 보고 난 사람이 기억할 핵심 한 가지와, 그것을 받쳐 줄 내용 몇 가지로 나눠 적습니다.<sup>2 3</sup></li>
        <li><b>어디에 올리는가</b> 유튜브인지 릴스·쇼츠인지, 광고로 집행하는지에 따라 화면 비율과 자막, 길이가 달라집니다.<sup>1 2</sup></li>
        <li><b>몇 편, 몇 분</b> 본편 외에 숏폼 클립이나 세로 버전이 필요하다면 이때 함께 적습니다.<sup>1 3</sup></li>
        <li><b>참고 영상 두세 편</b> 링크만 보내기보다 색감, 속도, 말투처럼 무엇이 좋았는지 한 줄씩 붙이면 오해가 줄어듭니다.<sup>1 2</sup></li>
        <li><b>일정</b> ‘최대한 빨리’ 대신 공개 날짜를 적고, 대본 확정과 촬영, 최종본처럼 중간 단계도 함께 정합니다.<sup>1 3</sup></li>
        <li><b>예산 범위</b> 정확한 금액이 없어도 범위를 알려 주면 그 안에서 가능한 구성을 제안받을 수 있습니다.<sup>1 4</sup></li>
      </ol>
      <h2>흔히 빠지는 것</h2>
      <ul>
        <li><b>누가 확인하고 승인하는가</b> 검토할 사람과 최종 결정권자를 미리 적어 두면 중간에 방향이 바뀌는 일이 줄어듭니다. 여러 가이드가 제작 전에 관계자 합의를 받아 두라고 권합니다.<sup>3 4</sup></li>
        <li><b>쓸 수 있는 자료</b> 브랜드 가이드라인, 기존 촬영본, 제품 이미지처럼 이미 있는 자료를 알려 주면 제작 범위가 정확해집니다.<sup>1 2</sup></li>
        <li><b>촬영 조건</b> 원하는 장소나 출연자, 다국어 자막·내레이션이 필요한지도 브리프 단계에서 정해 두는 편이 좋습니다.<sup>1</sup></li>
      </ul>
      <h2>숏드라마라면 하나 더: 제품이 이야기에서 맡을 역할</h2>
      <p>브랜드 숏드라마는 제품을 화면에 오래 비추는 것보다, 제품이 사건을 열거나 푸는 장치가 될 때 끝까지 보게 됩니다. 브리프에 제품의 특징과 함께 실제 고객이 그 제품을 쓰는 장면이나 에피소드를 몇 가지 적어 주세요. 그 이야기들이 대본의 출발점이 됩니다.</p>
      <div class="box">
        <p><b>한 장짜리 브리프 예시 구성</b></p>
        <p>목표 · 시청자 · 핵심 메시지 · 공개 채널 · 편수와 길이 · 참고 영상(좋았던 점) · 공개 날짜 · 예산 범위 · 승인자 · 제공 자료 · 제품이 등장하는 실제 고객 이야기</p>
      </div>
      <p>모든 칸을 채우지 못해도 괜찮습니다. 아직 정하지 못한 것은 정하지 못했다고 적어 주시면, 첫 대화에서 함께 정합니다. 예산을 정하는 기준은 <a href="/notes/short-drama-budget/">제작비 글</a>에, 편수와 길이는 <a href="/notes/short-drama-episodes/">편수·길이 글</a>에 정리해 두었습니다.</p>
      {CTA}
      <div class="srcs">
        <p>출처</p>
        <ol>
          <li><a href="https://match.dropshot.io/blog/%EC%98%81%EC%83%81-%EA%B8%B0%ED%9A%8D%EC%95%88-%EC%93%B0%EB%8A%94-%EB%B2%95-%EC%A0%9C%EC%9E%91-%EC%9D%98%EB%A2%B0-%EC%A0%84-%EA%BC%AD-%EC%A0%95%ED%95%B4%EC%95%BC-%ED%95%98%EB%8A%94-6%EA%B0%80%EC%A7%80-12129" rel="noopener">드롭샷매치, 영상 기획안 쓰는 법: 제작 의뢰 전 꼭 정해야 하는 6가지 (2026)</a></li>
          <li><a href="https://www.storyblocks.com/resources/blog/video-creative-brief-template-download" rel="noopener">Storyblocks, How to write a video brief (2025, 2026 갱신)</a></li>
          <li><a href="https://blog.celtx.com/how-to-write-a-creative-brief-video/" rel="noopener">Celtx, How to Write a Creative Brief for Video Production (2026)</a></li>
          <li><a href="https://asana.com/ko/resources/how-write-creative-brief-examples-template" rel="noopener">Asana, 크리에이티브 브리프 작성 완벽 가이드 (2026)</a></li>
        </ol>
      </div>
    </div>
  </div>
</section>"""
page(p4, f'{h4} | 캠디먼트 스튜디오 CMDMT', d4, b4, article_ld(p4, h4, d4, "2026-12-07"))

# ---------- 5. 성과 지표 ----------
p5 = '/notes/short-drama-metrics/'
h5 = '브랜드 숏드라마, 성과는 무엇으로 잴까'
d5 = '조회수만으로는 브랜드 숏드라마의 성과를 알기 어렵습니다 플랫폼마다 다른 조회 기준과 시청 지속률, 공유·저장, 브랜드 리프트까지 기획 단계에서 정해 둘 지표를 정리했습니다'
b5 = f"""<section class="pg-hero">
  <div class="wrap">
    <p class="label"><i></i>Guide · 성과 지표</p>
    <h1>브랜드 숏드라마,<br>성과는 무엇으로 잴까</h1>
    <p class="lead">공개하고 나면 가장 먼저 보는 숫자는 조회수입니다. 하지만 조회수는 플랫폼마다 세는 방식이 다르고, 이야기가 제 역할을 했는지까지 알려 주지는 않습니다. 기획 단계에서 함께 정해 두면 좋은 지표를 네 갈래로 정리했습니다.</p>
    <p class="meta">캠디먼트 스튜디오 · 2026년 12월 14일</p>
  </div>
</section>
<section class="art">
  <div class="wrap">
    <div class="body">
      <h2>1. 조회수: 플랫폼마다 기준이 다릅니다</h2>
      <p>같은 ‘1회 조회’라도 어디서 세느냐에 따라 뜻이 달라집니다. 마케팅 매체 MarTech의 정리에 따르면 페이스북·인스타그램 광고는 3초 재생을 조회로 보고, 유튜브 광고(트루뷰)는 30초를 보거나 광고와 상호작용했을 때 조회로 셉니다.<sup>1</sup><br>메타의 ThruPlay는 15초 이상 보거나, 그보다 짧은 영상이면 끝까지 본 경우를 셉니다. 2026년 11월에는 6초 기준을 고를 수 있게 됐다는 보도도 나왔습니다.<sup>2</sup></p>
      <p>광고로 집행하지 않는 유튜브 영상의 조회수는 재생이 시작되면 집계됩니다.<sup>3</sup><br>그래서 채널이 다른 두 영상의 조회수를 나란히 놓고 비교하기보다, 같은 채널 안에서 아래 지표를 함께 보는 편이 정확합니다.</p>
      <h2>2. 끝까지 봤는가: 시청 지속률</h2>
      <p>숏드라마에서 가장 중요한 숫자는 사람들이 이야기를 따라왔는지입니다.</p>
      <ul>
        <li><b>평균 시청 지속 시간</b> 유튜브는 시청한 사람들이 평균 몇 분을 봤는지 보여 줍니다.<sup>3 4</sup></li>
        <li><b>처음 30초</b> 유튜브 시청 지속률 보고서의 ‘인트로’ 항목은 30초가 지난 뒤에도 남아 있는 시청자 비율입니다. 도입부가 시청자를 붙잡았는지 바로 알 수 있습니다.<sup>4</sup></li>
        <li><b>올라가는 곳과 꺼지는 곳</b> 그래프가 솟는 구간은 다시 보거나 공유한 장면이고, 꺼지는 구간은 사람들이 떠나거나 건너뛴 장면입니다.<sup>4</sup><br>다음 편이나 다음 작품의 대본을 고칠 때 가장 쓸모 있는 자료입니다.</li>
        <li><b>릴스 평균 시청 시간</b> 인스타그램 릴스에서는 총 시청 시간을 처음 재생 수로 나눈 평균 시청 시간을 봅니다. 다시 보기는 분모에서 빠집니다.<sup>5</sup></li>
      </ul>
      <p>유튜브의 주요 구간 분석은 60초 이상이면서 조회 100회 이상인 영상에만 나옵니다.<sup>4</sup><br>아주 짧은 편이나 공개 초기에는 숫자가 보이지 않을 수 있습니다.</p>
      <h2>3. 이야기에 반응했는가: 공유·저장·댓글</h2>
      <p>릴스 분석 지표에는 좋아요, 댓글, 저장, 공유, 그리고 릴스를 보고 계정을 팔로우한 수가 들어 있습니다.<sup>5</sup><br>이 가운데 공유는 남에게 보여 줄 만하다고 느꼈다는 뜻이고, 저장은 나중에 다시 보고 싶다는 뜻입니다.<sup>5</sup><br>숏드라마라면 댓글에 등장인물 이름이나 다음 편 이야기가 나오는지도 함께 보면, 사람들이 광고가 아니라 이야기로 받아들였는지 짐작할 수 있습니다.</p>
      <h2>4. 브랜드가 남았는가: 브랜드 리프트</h2>
      <p>유튜브에 광고로 집행한다면 구글의 브랜드 리프트 조사를 검토할 수 있습니다. 광고를 본 사람과 볼 수 있었지만 보지 않은 사람에게 짧은 설문을 보여 주고, 두 집단의 답 차이로 광고 회상, 브랜드 인지, 고려 의향이 얼마나 올랐는지 잽니다.<sup>6</sup><br>모든 계정에서 쓸 수 있는 것은 아니고 구글 담당자를 통해 신청해야 하며, 조사 기간 동안 최소 집행 금액을 채워야 합니다.<sup>6</sup></p>
      <p>광고 집행 없이 채널에만 올린다면, 공개 전후로 브랜드 이름 검색량이나 자사몰 유입이 어떻게 달라졌는지를 함께 기록해 두는 방법도 있습니다.</p>
      <h2>시리즈라면: 편마다 따로 봅니다</h2>
      <p>여러 편으로 나눈 숏드라마는 1화 조회수만 보면 판단이 흐려집니다. 편별 조회수가 어디서 크게 줄어드는지, 각 편의 처음 30초 지속률이 어떻게 변하는지를 나란히 놓으면 어느 편의 끝맺음이 다음 편으로 이어지지 못했는지가 보입니다.</p>
      <div class="box">
        <p><b>기획 단계에서 정해 둘 것</b></p>
        <p>목표 한 가지(인지 · 이해 · 구매 · 구독) · 그 목표를 보여 줄 주 지표 하나와 보조 지표 두세 개 · 비교 기준(같은 채널의 이전 영상) · 숫자를 확인할 날짜(공개 1주 · 4주 뒤)</p>
      </div>
      <p>목표와 지표는 브리프에 함께 적어 두면 제작사와 같은 기준으로 결과를 볼 수 있습니다. 브리프에 들어갈 항목은 <a href="/notes/video-production-brief/">브리프 글</a>에, 편수와 길이는 <a href="/notes/short-drama-episodes/">편수·길이 글</a>에 정리해 두었습니다.</p>
      {CTA}
      <div class="srcs">
        <p>출처</p>
        <ol>
          <li><a href="https://martech.org/whats-a-video-view-on-facebook-only-3-seconds-vs-30-at-youtube/" rel="noopener">MarTech, What counts as a video view? (2022)</a></li>
          <li><a href="https://ppc.land/six-seconds-can-now-count-as-a-watched-video-ad-on-meta/" rel="noopener">PPC Land, Six seconds can now count as a watched video ad on Meta (2026)</a></li>
          <li><a href="https://support.google.com/youtube/answer/9313698?hl=en" rel="noopener">YouTube Help, Understand your YouTube engagement</a></li>
          <li><a href="https://support.google.com/youtube/answer/9314415?hl=en" rel="noopener">YouTube Help, Measure key moments for audience retention</a></li>
          <li><a href="https://sproutsocial.com/insights/instagram-reels-analytics/" rel="noopener">Sprout Social, Instagram Reels analytics (2025, 2026 갱신)</a></li>
          <li><a href="https://support.google.com/google-ads/answer/9049825?hl=en" rel="noopener">Google Ads Help, About Brand Lift</a></li>
        </ol>
      </div>
    </div>
  </div>
</section>"""
page(p5, f'{h5} | 캠디먼트 스튜디오 CMDMT', d5, b5, article_ld(p5, h5, d5, "2026-12-14"))

# ---------- notes index ----------
b0 = """<section class="pg-hero">
  <div class="wrap">
    <p class="label"><i></i>Guide</p>
    <h1>제작 가이드</h1>
    <p class="lead">브랜드 영상을 의뢰하기 전에 알아 두면 좋은 것들을 정리합니다.</p>
  </div>
</section>
<section class="art">
  <div class="wrap">
    <div class="reads">
""" + reads_html() + """
    </div>
  </div>
</section>"""
page('/notes/', '제작 가이드 | 캠디먼트 스튜디오 CMDMT', '브랜드 숏드라마와 브랜드 영상을 의뢰하기 전에 알아 두면 좋은 편수, 길이, 예산 이야기를 정리합니다', b0)

# ---------- privacy ----------
bp = """<section class="pg-hero">
  <div class="wrap">
    <p class="label"><i></i>Privacy</p>
    <h1>개인정보 처리방침</h1>
    <p class="lead">캠디먼트 스튜디오(사업자등록상 상호 149필름 프로덕션, 이하 ‘스튜디오’)는 「개인정보 보호법」에 따라 정보주체의 개인정보를 보호하고 관련 고충을 원활하게 처리하기 위해 다음과 같이 처리방침을 둡니다.</p>
    <p class="meta">시행일 2026년 12월 2일</p>
  </div>
</section>
<section class="art">
  <div class="wrap">
    <div class="body">
      <h2>1. 처리 목적</h2>
      <p>홈페이지 문의 양식, 메일, 전화로 받은 영상 제작 문의를 확인하고 답변하며, 견적과 미팅 일정을 조율하기 위해 개인정보를 처리합니다. 이 목적 밖으로는 쓰지 않으며, 목적이 바뀌면 다시 동의를 받습니다.</p>
      <h2>2. 처리 항목</h2>
      <table>
        <tr><th>필수</th><td>회사·브랜드명, 담당자 이름, 이메일, 문의 내용</td></tr>
        <tr><th>선택</th><td>전화번호, 만들고 싶은 영상 종류, 예산 범위, 희망 일정, 알게 된 경로</td></tr>
      </table>
      <h2>3. 보유 및 이용 기간</h2>
      <p>문의일로부터 1년 동안 보관한 뒤 파기합니다. 문의가 계약으로 이어진 경우, 계약과 관련된 기록은 관계 법령이 정한 기간 동안 보관합니다.</p>
      <h2>4. 파기 절차와 방법</h2>
      <p>보유 기간이 끝나면 설문지 응답, 응답 스프레드시트, 메일함에서 지체 없이 삭제합니다.</p>
      <h2>5. 제3자 제공</h2>
      <p>정보주체의 개인정보를 제3자에게 제공하지 않습니다. 법령에 특별한 규정이 있는 경우는 예외로 합니다.</p>
      <h2>6. 국외 이전</h2>
      <p>스튜디오는 Google의 서비스를 이용해 개인정보를 보관하고 방문 통계를 내며, Microsoft의 서비스를 이용해 사이트 이용 행태를 분석합니다. 정보주체와의 계약 체결과 이행을 위해 필요한 보관으로서, 「개인정보 보호법」 제28조의8 제1항 제3호에 따라 아래 사항을 공개합니다.</p>
      <table>
        <tr><th>이전받는 자</th><td>Google LLC (문의: <a href="https://policies.google.com/privacy?hl=ko" rel="noopener">Google 개인정보처리방침</a>의 문의 창구)</td></tr>
        <tr><th>이전 국가</th><td>미국</td></tr>
        <tr><th>이전 항목</th><td>문의 양식: 2번의 문의 양식 항목 전체<br>방문 분석: 9번의 자동 수집 정보</td></tr>
        <tr><th>시기와 방법</th><td>문의 양식을 제출할 때, 사이트를 방문할 때 정보통신망으로 전송</td></tr>
        <tr><th>이용 목적과 기간</th><td>문의 내용 저장: 3번의 보유 기간과 같음<br>방문 통계: Google 애널리틱스 데이터 보관 기간 설정에 따름</td></tr>
        <tr><th>거부 방법</th><td>문의 양식 대신 전화로 문의할 수 있습니다. 방문 분석은 9번의 방법으로 거부할 수 있습니다. 거부해도 문의와 상담에는 불이익이 없습니다.</td></tr>
      </table>
      <table>
        <tr><th>이전받는 자</th><td>Microsoft Corporation (문의: <a href="https://privacy.microsoft.com/ko-kr/privacystatement" rel="noopener">Microsoft 개인정보처리방침</a>의 문의 창구)</td></tr>
        <tr><th>이전 국가</th><td>미국</td></tr>
        <tr><th>이전 항목</th><td>9번의 이용 행태 정보(Microsoft Clarity)</td></tr>
        <tr><th>시기와 방법</th><td>사이트를 방문할 때 정보통신망으로 전송</td></tr>
        <tr><th>이용 목적과 기간</th><td>사이트 이용 개선을 위한 방문 행태 분석<br>화면 재생 기록은 30일, 히트맵 같은 집계 정보는 13개월 동안 보관된 뒤 삭제됩니다</td></tr>
        <tr><th>거부 방법</th><td>9번의 방법으로 거부할 수 있습니다. 거부해도 사이트 이용과 문의에는 불이익이 없습니다.</td></tr>
      </table>
      <h2>7. 정보주체의 권리와 행사 방법</h2>
      <p>정보주체는 언제든지 자신의 개인정보 열람, 정정, 삭제, 처리정지를 요구할 수 있습니다. 아래 개인정보 보호책임자에게 메일이나 전화로 요청하면 지체 없이 조치합니다.</p>
      <h2>8. 안전성 확보 조치</h2>
      <p>문의 응답은 스튜디오 담당자의 계정에서만 열람할 수 있도록 접근 권한을 제한하고, 업무 목적 외에는 열람하지 않습니다.</p>
      <h2>9. 자동으로 수집되는 정보와 거부 방법</h2>
      <p>스튜디오는 방문 통계를 위해 Google 애널리틱스를 씁니다. 이 도구는 쿠키를 이용해 방문한 페이지, 유입 경로, 기기와 브라우저 종류, 대략적인 지역, 문의 양식 제출과 연락처 클릭 같은 이용 기록을 수집합니다. 이름이나 연락처처럼 개인을 직접 알아볼 수 있는 정보는 여기에 보내지 않습니다.</p>
      <p>원하지 않으면 브라우저 설정에서 쿠키를 차단하거나, Google이 제공하는 <a href="https://tools.google.com/dlpage/gaoptout?hl=ko" rel="noopener">애널리틱스 차단 부가기능</a>을 설치해 수집을 거부할 수 있습니다. 쿠키를 차단해도 사이트를 보거나 문의하는 데에는 지장이 없습니다.</p>
      <p>사이트를 더 쓰기 쉽게 고치기 위해 Microsoft Clarity도 씁니다. 이 도구는 쿠키를 이용해 방문한 페이지, 클릭, 스크롤, 마우스 움직임, 기기와 브라우저 종류 같은 이용 행태를 기록하고 화면 재생과 히트맵으로 보여 줍니다. 입력란에 적은 내용은 기록하지 않으며, 스튜디오는 문의 양식 영역 전체를 기록에서 가리도록 설정했습니다.</p>
      <p>Clarity 수집을 원하지 않으면 브라우저 설정에서 쿠키를 차단하거나, 브라우저의 추적 방지 기능이나 추적 차단 확장 프로그램으로 clarity.ms 연결을 막을 수 있습니다.</p>
      <p>이 밖에 사이트를 호스팅하는 GitHub와 글꼴을 제공하는 Google이 접속 과정에서 IP 주소 같은 기술 정보를 처리할 수 있습니다.</p>
      <h2>10. 개인정보 보호책임자</h2>
      <table>
        <tr><th>책임자</th><td>대표 장서준</td></tr>
        <tr><th>메일</th><td><a href="mailto:149sjun@gmail.com">149sjun@gmail.com</a></td></tr>
        <tr><th>전화</th><td><a href="tel:01026245129">010-2624-5129</a></td></tr>
      </table>
      <h2>11. 권익침해 구제 방법</h2>
      <p>개인정보 침해에 대한 신고나 상담이 필요하면 아래 기관에 문의할 수 있습니다.</p>
      <ul>
        <li>개인정보분쟁조정위원회 1833-6972 · <a href="https://www.kopico.go.kr" rel="noopener">kopico.go.kr</a></li>
        <li>개인정보침해신고센터 (국번 없이) 118 · <a href="https://privacy.kisa.or.kr" rel="noopener">privacy.kisa.or.kr</a></li>
        <li>대검찰청 (국번 없이) 1301 · <a href="https://www.spo.go.kr" rel="noopener">spo.go.kr</a></li>
        <li>경찰청 (국번 없이) 182 · <a href="https://ecrm.police.go.kr" rel="noopener">ecrm.police.go.kr</a></li>
      </ul>
      <h2>12. 처리방침의 변경</h2>
      <p>이 처리방침은 2026년 12월 2일부터 적용됩니다. 같은 날 방문 분석 도구(Google 애널리틱스, Microsoft Clarity) 사용 내용과 선택 항목 '알게 된 경로'를 추가했습니다. 내용이 바뀌면 이 페이지에 시행일과 함께 알립니다.</p>
    </div>
  </div>
</section>"""
page('/privacy/', '개인정보 처리방침 | 캠디먼트 스튜디오 CMDMT', '캠디먼트 스튜디오 홈페이지 문의 양식의 개인정보 처리방침', bp)
