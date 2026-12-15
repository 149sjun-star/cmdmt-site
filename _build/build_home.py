# cmdmt.com 홈 (13픽쳐쇼 협찬 · 이야기의 맛). 2026-12-16 개편. 실행: python3 _build/build_home.py
import sys
import pathlib
site=str(pathlib.Path(__file__).resolve().parent.parent)
sys.path.insert(0, site+'/_build')
from noperiod import transform
reels=[('DNiS4WHyvKt','01','중고거래','130만'),('DViaW8sD69V','02','엘리베이터','120만'),('DMheTipP4JN','03','뺑소니 목격자','87만'),('DZUE6mFp6Y6','04','도시괴담 EP.1','39만'),('DYeZMPHpjEy','07','위험한 취업','27만'),('DUsCQ4Ljxrq','08','10억 버튼','27만')]
strip=''.join(f'<a href="https://www.instagram.com/reel/{c}/" rel="noopener"><img src="/img/reel-13p-{n}.jpg" alt="13픽쳐쇼 릴스 {t}" width="720" height="1280"></a>' for c,n,t,v in reels)
cap='왼쪽부터 '+', '.join(f'{t} {v} 회' for c,n,t,v in reels)+'. 인스타그램 릴스 조회수, 2026년 12월 1일 기준.'
fits=[('01','중고거래','중고거래처럼 낯선 사람과 물건을 주고받는 이야기','중고거래 앱, 간편결제'),
      ('02','엘리베이터','엘리베이터처럼 매일 지나는 집 안팎이 무대인 이야기','아파트 관리, 보안, 스마트홈'),
      ('03','뺑소니 목격자','뺑소니 목격자처럼 길 위에서 벌어지는 이야기','블랙박스, 보험, 차량 서비스')]
fitrows=''.join(f'<li><img src="/img/reel-13p-{n}.jpg" alt="13픽쳐쇼 릴스 {t}" loading="lazy" width="720" height="1280"><div><p>{d}</p><p class="cat">어울리는 브랜드: {c}</p></div></li>' for n,t,d,c in fits)
html=f'''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>이야기의 맛 | 캠디먼트 스튜디오 · 13픽쳐쇼 브랜드 협찬</title>
<meta name="description" content="캠디먼트 스튜디오는 13픽쳐쇼를 만듭니다. 제품이 이야기 안에서 쓰이는 협찬 회차를 만들어 13픽쳐쇼 인스타그램과 유튜브에 올립니다.">
<link rel="canonical" href="https://cmdmt.com/">
<meta name="naver-site-verification" content="245912bef6bc010e947ffa4464939d2fdecff250">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" href="/img/icon-512.png" type="image/png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="캠디먼트 스튜디오">
<meta property="og:title" content="이야기의 맛 | 캠디먼트 스튜디오">
<meta property="og:description" content="캠디먼트 스튜디오는 13픽쳐쇼를 만듭니다. 제품이 이야기 안에서 쓰이는 협찬 회차를 만들어 13픽쳐쇼 인스타그램과 유튜브에 올립니다.">
<meta property="og:url" content="https://cmdmt.com/">
<meta property="og:image" content="https://cmdmt.com/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:locale" content="ko_KR">
<meta name="twitter:card" content="summary_large_image">
<script type="application/ld+json">{{"@context": "https://schema.org", "@type": "Organization", "name": "캠디먼트 스튜디오", "alternateName": ["CMDMT", "Camdiment Studio"], "url": "https://cmdmt.com/", "logo": "https://cmdmt.com/img/icon-512.png", "image": "https://cmdmt.com/img/og.jpg", "description": "캠디먼트 스튜디오는 13픽쳐쇼를 만듭니다. 제품이 이야기 안에서 쓰이는 협찬 회차를 만들어 13픽쳐쇼 인스타그램과 유튜브에 올립니다.", "areaServed": "KR", "knowsAbout": ["브랜드 협찬", "브랜디드 숏드라마", "단편 드라마", "13픽쳐쇼"], "sameAs": ["https://www.youtube.com/@13picshow", "https://www.instagram.com/13pictureshow/"]}}</script>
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
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=Gothic+A1:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>
:root {{ --paper:#FFFFFF; --ink:#000000; --graphite:#50545A; --fluor:#E9EEEB; --rule:#CDD3D0; }}
* {{ box-sizing:border-box; margin:0; padding:0; }}
html {{ -webkit-text-size-adjust:100%; }}
body {{ background:var(--paper); color:var(--ink); font-family:'Gothic A1', system-ui, sans-serif; font-size:17px; line-height:1.75; word-break:keep-all; }}
a {{ color:inherit; }}
img {{ display:block; max-width:100%; }}
:focus-visible {{ outline:3px solid var(--ink); outline-offset:3px; }}
.col {{ width:min(100% - 48px, 1120px); margin-inline:auto; }}
.text {{ max-width:36em; }}
header {{ display:flex; justify-content:space-between; align-items:baseline; padding:22px 24px; }}
header .name {{ font-weight:900; font-size:19px; text-decoration:none; letter-spacing:-.01em; }}
header .name span {{ font-weight:500; font-size:14px; color:var(--graphite); margin-left:8px; }}
header nav a {{ font-size:15px; margin-left:20px; }}
.frame {{ background:var(--ink); color:#fff; }}
.band {{ text-align:center; padding:clamp(22px,3.4vw,46px) 24px; }}
.band h1 {{ font-weight:900; font-size:clamp(30px,5.2vw,76px); line-height:1.2; letter-spacing:-.02em; }}
.band h1.en {{ font-family:'Archivo', sans-serif; font-stretch:125%; font-weight:900; letter-spacing:-.025em; font-size:clamp(30px,5.6vw,84px); line-height:1.05; }}
.band .en2 {{ margin-top:6px; font-family:'Archivo', sans-serif; font-stretch:125%; font-weight:800; font-size:clamp(17px,2vw,30px); letter-spacing:-.01em; }}
.band .q {{ margin-top:14px; font-weight:500; font-size:clamp(15px,1.4vw,19px); color:#C9CECB; }}
.band.low {{ padding:16px 24px 18px; font-weight:700; font-size:clamp(15px,1.4vw,19px); }}
.band.low a {{ text-decoration:none; }}
.strip {{ display:grid; grid-template-columns:repeat(6,1fr); }}
.strip img {{ width:100%; height:auto; aspect-ratio:9/16; object-fit:cover; }}
.strip a:hover img {{ filter:brightness(1.1); }}
.caption {{ margin-top:12px; font-size:14px; color:var(--graphite); }}
section {{ padding-top:clamp(64px,8vw,112px); }}
h2 {{ font-weight:900; font-size:clamp(24px,2.6vw,34px); line-height:1.35; letter-spacing:-.015em; margin-bottom:22px; }}
.lead {{ font-size:clamp(18px,1.6vw,21px); line-height:1.8; }}
.acts {{ margin-top:30px; display:flex; flex-wrap:wrap; gap:12px; }}
.btn {{ display:inline-block; padding:13px 22px; border:2px solid var(--ink); font-weight:700; font-size:16px; text-decoration:none; }}
.btn.solid {{ background:var(--ink); color:#fff; }}
.btn:hover {{ background:var(--ink); color:#fff; }}
table {{ width:100%; border-collapse:collapse; font-variant-numeric:tabular-nums; }}
th, td {{ text-align:left; vertical-align:top; padding:16px 18px 16px 0; border-bottom:1px solid var(--rule); }}
thead th {{ font-size:14px; font-weight:500; color:var(--graphite); border-bottom:2px solid var(--ink); }}
tbody th {{ font-weight:700; }}
td b {{ font-weight:900; font-size:20px; }}
.small {{ margin-top:14px; font-size:14px; color:var(--graphite); }}
.fits {{ list-style:none; display:grid; gap:0; border-top:2px solid var(--ink); }}
.fits li {{ display:grid; grid-template-columns:96px 1fr; gap:22px; align-items:center; padding:18px 0; border-bottom:1px solid var(--rule); }}
.fits img {{ width:96px; height:auto; aspect-ratio:9/16; object-fit:cover; }}
.fits p {{ font-size:18px; font-weight:500; }}
.fits .cat {{ margin-top:4px; font-size:15px; font-weight:400; color:var(--graphite); }}
.ex {{ list-style:none; border-top:2px solid var(--ink); margin-top:28px; }}
.ex li {{ display:grid; grid-template-columns:11em 1fr; gap:24px; padding:20px 0; border-bottom:1px solid var(--rule); }}
.ex h3 {{ font-weight:700; font-size:18px; line-height:1.6; }}
.ex p {{ font-size:18px; line-height:1.8; max-width:34em; }}
.flag {{ display:inline-block; margin-top:6px; font-size:14px; color:var(--graphite); }}
ol.steps {{ list-style:none; counter-reset:s; border-top:2px solid var(--ink); }}
ol.steps li {{ counter-increment:s; display:grid; grid-template-columns:3.2em 1fr; padding:16px 0; border-bottom:1px solid var(--rule); }}
ol.steps li::before {{ content:counter(s); font-weight:900; font-size:20px; }}
ol.steps b {{ display:block; font-weight:700; }}
ol.steps span {{ color:var(--graphite); }}
.ask {{ margin-top:clamp(64px,8vw,112px); background:var(--fluor); padding:clamp(40px,6vw,80px) 0; }}
.ask .two {{ display:grid; grid-template-columns:1fr 1.4fr; gap:clamp(28px,5vw,72px); }}
.ask dl div {{ display:flex; gap:14px; padding:6px 0; }} .ask dt {{ width:3.5em; color:var(--graphite); }}
form label {{ display:block; font-size:14px; font-weight:500; margin-bottom:14px; }}
form input, form textarea {{ display:block; width:100%; margin-top:6px; font:inherit; font-size:16px; padding:11px 12px; border:1px solid #9AA19D; background:#fff; border-radius:0; }}
form textarea {{ min-height:130px; }}
form select {{ display:block; width:100%; margin-top:6px; font:inherit; font-size:16px; padding:11px 10px; border:1px solid #9AA19D; background:#fff; border-radius:0; }}
form .hp {{ position:absolute; left:-9999px; width:1px; height:1px; }}
.pnote {{ margin:4px 0 18px; font-size:12.5px; line-height:1.7; color:var(--graphite); }}
.msg {{ margin-top:12px; font-size:15px; font-weight:500; }} .msg a {{ text-decoration:underline; }}
form .r2 {{ display:grid; grid-template-columns:1fr 1fr; gap:14px; }}
form .agree {{ display:flex; gap:8px; align-items:flex-start; font-weight:400; }} form .agree input {{ width:auto; margin-top:5px; }}
footer {{ background:var(--ink); color:#B9BEBB; padding:clamp(40px,5vw,70px) 0 34px; overflow:hidden; font-size:14px; }}
footer .wm {{ container-type:inline-size; width:min(100% - 48px, 1120px); margin-inline:auto; }}
footer .giant {{ font-family:'Archivo', sans-serif; font-stretch:125%; font-weight:900; font-size:20cqw; line-height:.82; letter-spacing:-.03em; color:#fff; text-align:center; white-space:nowrap; }}
footer .col {{ margin-top:30px; display:flex; flex-wrap:wrap; justify-content:space-between; gap:12px; }}
footer a {{ margin-left:16px; }} footer a:hover {{ color:#fff; }}
header .name {{ font-family:'Archivo', sans-serif; font-stretch:125%; }} header .name span {{ font-family:'Gothic A1', sans-serif; }}
@media (max-width:760px) {{
  .strip {{ grid-template-columns:repeat(3,1fr); }}
  .ask .two, form .r2 {{ grid-template-columns:1fr; }}
  table, thead, tbody, tr, th, td {{ display:block; }} thead {{ display:none; }}
  tbody tr {{ padding:14px 0; border-bottom:1px solid var(--rule); }} tbody th, td {{ border:0; padding:2px 0; }}
  header nav a:not(:last-child) {{ display:none; }}
  .ex li {{ grid-template-columns:1fr; gap:6px; }}
}}
</style>
</head>
<body>
<header>
  <a class="name" href="/">CMDMT<span>캠디먼트 스튜디오</span></a>
  <nav><a href="https://www.youtube.com/@13picshow" rel="noopener">유튜브</a><a href="https://www.instagram.com/13pictureshow/" rel="noopener">인스타그램</a><a href="#contact">협찬 문의</a></nav>
</header>
<main>
<div class="frame">
  <div class="band"><h1>이야기의 맛</h1><p class="en2" lang="en">Flavour of the story</p><p class="q">13픽쳐쇼를 만드는 캠디먼트 스튜디오</p></div>
  <div class="strip">{strip}</div>
  <p class="band low"><a href="#contact">▼ 협찬 문의는 아래에서</a></p>
</div>
<div class="col"><p class="caption">{cap}</p></div>

<section class="col">
  <div class="text">
    <p class="lead">캠디먼트 스튜디오는 13픽쳐쇼를 만듭니다. 13픽쳐쇼는 중고거래, 택시, 엘리베이터처럼 누구나 겪는 장소와 물건에서 시작하는 짧은 드라마 채널입니다. 협찬을 받으면 제품이 이야기 안에서 실제로 쓰이는 회차를 만들어 인스타그램과 유튜브에 올립니다.</p>
    <div class="acts"><a class="btn solid" href="#contact">협찬 문의하기</a><a class="btn" href="https://www.youtube.com/@13picshow" rel="noopener">13픽쳐쇼 유튜브 보기</a></div>
  </div>
</section>

<section class="col" id="channels">
  <h2>채널 현황</h2>
  <table>
    <thead><tr><th>채널</th><th>구독자 · 팔로워</th><th>가장 많이 본 영상</th><th>그 밖에</th></tr></thead>
    <tbody>
      <tr><th>인스타그램 @13pictureshow</th><td>약 3천 명</td><td><b>130만 회</b><br>릴스 ‘중고거래’</td><td>10만 회를 넘긴 릴스 8편</td></tr>
      <tr><th>유튜브 @13picshow</th><td>약 3,570명</td><td><b>68만 회</b><br>단편 ‘그래서 죽이기로 했다’</td><td>채널 누적 104만 회</td></tr>
    </tbody>
  </table>
  <p class="small">2026년 12월 1일 기준이며 유튜브 누적 조회수는 11월 기준입니다. 광고비를 써서 올린 조회수는 없습니다.</p>
</section>

<section class="col">
  <div class="text"><h2>제품이 들어가는 자리</h2><p>13픽쳐쇼 이야기는 대부분 일상 속 서비스나 물건에서 시작합니다. 협찬 회차에서는 제품이 문제를 푸는 쪽에 섭니다.</p></div>
  <ul class="fits" style="margin-top:28px">{fitrows}</ul>
</section>

<section class="col">
  <div class="text"><h2>이런 협찬 회차를 만들 수 있습니다</h2><p class="flag">아래는 예시입니다. 실제 협찬이 아니며 특정 브랜드와 관계없습니다.</p></div>
  <ul class="ex">
    <li><h3>택시 호출 앱</h3><p>막차를 놓친 여자가 택시를 부른다. 기사는 지름길이라며 처음 보는 길로 들어선다. 친구 휴대폰에 공유된 경로가 멈춘 곳에 경찰차가 먼저 와 있다.</p></li>
    <li><h3>스마트 도어락</h3><p>이사 온 첫날, 도어락 앱에 새벽 3시 출입 기록이 찍힌다. 다음 날도, 그다음 날도. 들어온 사람은 전 세입자가 아니다.</p></li>
    <li><h3>블랙박스</h3><p>아랫집 남자가 주차장 접촉 사고의 목격자를 찾는다. 주인공의 블랙박스에 찍힌 건 사고가 아니다.</p></li>
  </ul>
</section>

<section class="col">
  <h2>제품이 나오는 크기</h2>
  <table>
    <thead><tr><th>크기</th><th>화면에서는</th></tr></thead>
    <tbody>
      <tr><th>소품</th><td>제품이 장면 안에 놓이거나 인물이 자연스럽게 씁니다.</td></tr>
      <tr><th>장면</th><td>제품을 쓰는 장면이 따로 들어가고, 제품 이름이 대사에 나옵니다.</td></tr>
      <tr><th>이야기</th><td>제품이 사건을 풀거나 결말을 바꾸는 열쇠가 됩니다.</td></tr>
    </tbody>
  </table>
  <p class="small">비용은 크기와 편수에 따라 달라서, 문의를 받은 뒤 안내합니다.</p>
</section>

<section class="col">
  <h2>진행 순서</h2>
  <ol class="steps">
    <li><p><b>문의</b><span>제품과 알리고 싶은 점, 공개를 원하는 시기를 보내 주세요.</span></p></li>
    <li><p><b>이야기 제안</b><span>제품이 들어갈 이야기 한두 개를 짧게 써서 보내 드립니다.</span></p></li>
    <li><p><b>각본 확인</b><span>브랜드와 각본을 함께 확인한 뒤 촬영합니다.</span></p></li>
    <li><p><b>공개</b><span>‘유료 광고 포함’을 표시해 13픽쳐쇼 채널에 올립니다. <a href="/notes/branded-content-disclosure/">광고 표시 기준 보기</a></span></p></li>
  </ol>
</section>
</main>

<div class="ask" id="contact">
  <div class="col two">
    <div>
      <h2>협찬 문의</h2>
      <p>제품과 공개를 원하는 시기를 적어 주세요. 기업 홍보 영상 같은 외주 제작 문의는 <a href="https://149film.com" rel="noopener">149필름</a>에서 받습니다.</p>
      <dl style="margin-top:24px"><div><dt>메일</dt><dd><a href="mailto:149sjun@gmail.com">149sjun@gmail.com</a></dd></div><div><dt>전화</dt><dd><a href="tel:01026245129">010-2624-5129</a></dd></div></dl>
    </div>
    <form class="ask-form" id="ask" aria-label="협찬 문의 양식" data-clarity-mask="true">
      <div class="r2"><label>회사 · 브랜드<input name="company" required autocomplete="organization"></label><label>담당자 이름<input name="name" required autocomplete="name"></label></div>
      <div class="r2"><label>이메일<input type="email" name="email" required autocomplete="email"></label><label>전화 (선택)<input type="tel" name="phone" autocomplete="tel"></label></div>
      <div class="r2"><label>제품이나 서비스 링크 (선택)<input name="product" inputmode="url"></label><label>공개 희망 시기 (선택)<input name="when" placeholder="예) 3월 중"></label></div>
      <div class="r2"><label>예산 범위 (선택)<select name="budget"><option value="">선택해 주세요</option><option>아직 정하지 않았어요</option><option>500만 원 미만</option><option>500만 ~ 1,500만 원</option><option>1,500만 ~ 3,000만 원</option><option>3,000만 원 이상</option></select></label><label>어떻게 알게 되셨나요 (선택)<select name="source"><option value="">선택해 주세요</option><option>인스타그램</option><option>유튜브</option><option>검색 (구글 · 네이버 등)</option><option>커뮤니티 · 칼럼 글</option><option>지인 소개 · 기존 거래</option><option>기타</option></select></label></div>
      <label>내용<textarea name="message" required placeholder="알리고 싶은 점, 참고할 영상이 있으면 적어 주세요"></textarea></label>
      <input type="hidden" name="kind" value="브랜드 단편 · 숏드라마">
      <input class="hp" type="text" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">
      <label class="agree"><input type="checkbox" name="agree" required> <span>개인정보 수집·이용에 동의합니다 <a href="/privacy/">처리방침 보기</a></span></label>
      <p class="pnote">수집 항목: 회사·브랜드, 담당자 이름, 이메일, 전화(선택), 문의 내용 / 목적: 문의 확인과 답변 / 보유 기간: 문의일로부터 1년<br>보낸 내용은 Google LLC(미국)의 Google 설문지에 저장됩니다 (국외 이전)<br>동의하지 않아도 되며, 이 경우 왼쪽 메일이나 전화로 문의할 수 있습니다</p>
      <button class="btn solid" type="submit">문의 보내기</button>
      <p class="msg" role="status" aria-live="polite"></p>
    </form>
  </div>
</div>
<footer><div class="wm"><p class="giant" aria-hidden="true">CMDMT</p></div><div class="col"><p>캠디먼트 스튜디오는 149필름 프로덕션이 운영합니다</p><p><a href="/privacy/">개인정보 처리방침</a><a href="https://149film.com" rel="noopener">149film.com</a></p></div></footer>
<script>
(function () {{
  var f = document.getElementById('ask'); if (!f) return;
  var GF = {{ action: 'https://docs.google.com/forms/d/e/1FAIpQLScknIMHXXbi9NIgCyypMZID3nhdz8l4n_hN0kDUsbA_-lo3WA/formResponse', map: {{ company: 'entry.899515312', name: 'entry.789782691', email: 'entry.370734278', phone: 'entry.63910434', kind: 'entry.1615757562', budget: 'entry.405451735', when: 'entry.196404917', source: 'entry.2012084949', message: 'entry.324121692', agree: 'entry.1555752353' }} }};
  var msg = f.querySelector('.msg'), btn = f.querySelector('button[type=submit]');
  f.addEventListener('submit', function (e) {{
    e.preventDefault();
    var el = f.elements; if (el.website.value) return;
    if (!f.reportValidity()) return;
    var body = new URLSearchParams();
    Object.keys(GF.map).forEach(function (k) {{
      var v = el[k].type === 'checkbox' ? (el[k].checked ? '동의' : '') : el[k].value;
      if (k === 'message') {{ var NL = String.fromCharCode(10); v = '[협찬 문의 · cmdmt.com]' + (el.product.value.trim() ? NL + '제품: ' + el.product.value.trim() : '') + NL + NL + v; }}
      body.append(GF.map[k], v.trim());
    }});
    btn.disabled = true; msg.textContent = '보내는 중';
    fetch(GF.action, {{ method: 'POST', mode: 'no-cors', body: body }}).then(function () {{
      f.reset(); msg.textContent = '문의가 접수됐어요 확인하고 메일로 답장드릴게요';
      if (window.gtag) gtag('event', 'generate_lead');
    }}).catch(function () {{
      var mail = 'mailto:149sjun@gmail.com?subject=' + encodeURIComponent('[cmdmt.com 협찬 문의] ' + el.company.value) + '&body=' + encodeURIComponent(el.message.value);
      var a = document.createElement('a'); a.href = mail; a.textContent = '메일로 보내기';
      msg.textContent = '전송이 되지 않았어요 '; msg.appendChild(a);
    }}).then(function () {{ btn.disabled = false; }});
  }});
}})();
document.addEventListener('click', function (e) {{
  var a = e.target.closest && e.target.closest('a[href^="mailto:"], a[href^="tel:"]');
  if (a && window.gtag) gtag('event', 'contact_click', {{ method: a.getAttribute('href').indexOf('tel:') === 0 ? 'phone' : 'email' }});
}});
</script>
</body>
</html>'''
html=transform(html)
open(site+'/index.html','w',encoding='utf-8').write(html)
print('index.html', len(html))
