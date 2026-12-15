# cmdmt.com 홈 (13픽쳐쇼 협찬 · 이야기의 맛). 실행: python3 _build/build_home.py
# head 메타·분석 코드는 home_head.html, 문의 양식은 home_form.html, 전송 스크립트는 home_form.js.html
import sys, pathlib
B=pathlib.Path(__file__).resolve().parent; site=B.parent
sys.path.insert(0,str(B))
from noperiod import transform
rd=lambda n:(B/n).read_text(encoding='utf-8')
reels=[('DNiS4WHyvKt','01','중고거래','130만'),('DViaW8sD69V','02','엘리베이터','120만'),('DMheTipP4JN','03','뺑소니 목격자','87만'),('DZUE6mFp6Y6','04','도시괴담 EP.1','39만'),('DYeZMPHpjEy','07','위험한 취업','27만'),('DUsCQ4Ljxrq','08','10억 버튼','27만')]
cell=lambda c,n,t,v,h='':f'<a href="https://www.instagram.com/reel/{c}/" rel="noopener"{h}><img src="/img/reel-13p-{n}.jpg" alt="13픽쳐쇼 릴스 {t}" width="720" height="1280"><span><b>{t}</b>{v} 회</span></a>'
strip=''.join(cell(*r) for r in reels)+''.join(cell(*r,' aria-hidden="true" tabindex="-1"') for r in reels)
fits=[('01','중고거래','낯선 사람과 물건을 주고받는 이야기','중고거래 앱, 간편결제'),('02','엘리베이터','매일 지나는 집 안팎이 무대인 이야기','아파트 관리, 보안, 스마트홈'),('03','뺑소니 목격자','길 위에서 벌어지는 이야기','블랙박스, 보험, 차량 서비스')]
fitc=''.join(f'<li><img src="/img/reel-13p-{n}.jpg" alt="13픽쳐쇼 릴스 {t}" loading="lazy" width="720" height="1280"><div><h3>{d}</h3><p>‘{t}’처럼</p><p class="cat">어울리는 브랜드<br>{c}</p></div></li>' for n,t,d,c in fits)
CSS='''
:root{--ink:#000;--paper:#fff;--green:#0F4D3A;--pale:#E9EEEB;--gra:#50545A;--rule:#CDD3D0}
*{box-sizing:border-box;margin:0;padding:0}html{-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{background:var(--paper);color:var(--ink);font-family:'Gothic A1',system-ui,sans-serif;font-size:17px;line-height:1.75;word-break:keep-all}
a{color:inherit}img{display:block;max-width:100%}:focus-visible{outline:3px solid currentColor;outline-offset:3px}
.col{width:min(100% - 48px,1200px);margin-inline:auto}
h1,h2{font-family:'Black Han Sans','Gothic A1',sans-serif;font-weight:400;letter-spacing:-.01em}
h2{font-size:clamp(34px,5vw,72px);line-height:1.15;margin-bottom:clamp(24px,3vw,44px)}
.wide{font-family:'Archivo',sans-serif;font-stretch:125%;font-weight:900}
.btn{display:inline-block;padding:14px 24px;border:2px solid currentColor;font-weight:700;font-size:16px;text-decoration:none}
.btn.solid{background:#fff;color:#000;border-color:#fff}.btn:hover{background:var(--green);border-color:var(--green);color:#fff}
/* hero */
.hero{background:#000;color:#fff;min-height:100svh;display:flex;flex-direction:column;overflow:hidden}
.hud{display:flex;justify-content:space-between;align-items:center;padding:20px 24px;font-size:14px}
.hud .name{font-size:20px;text-decoration:none;letter-spacing:.01em}
.hud nav a{margin-left:20px;font-weight:500}
.rec{display:flex;gap:18px;align-items:center;padding:0 24px;font-family:'Archivo',sans-serif;font-weight:700;font-size:13px;letter-spacing:.04em}
.rec i{display:inline-block;width:9px;height:9px;border-radius:50%;background:#E5332A;margin-right:7px;animation:blink 1.6s steps(2) infinite}
.rec .tc{margin-left:auto;font-variant-numeric:tabular-nums}
@keyframes blink{50%{opacity:.2}}
.film{margin-top:14px;border-block:14px solid #000;background:repeating-linear-gradient(90deg,#fff 0 14px,transparent 14px 34px) 0 0/auto 8px repeat-x,repeating-linear-gradient(90deg,#fff 0 14px,transparent 14px 34px) 0 100%/auto 8px repeat-x;padding:16px 0;outline:1px solid #2a2a2a}
.track{display:flex;gap:10px;width:max-content;animation:roll 70s linear infinite}
.film:hover .track{animation-play-state:paused}
@keyframes roll{to{transform:translateX(calc(-50% - 5px))}}
.track a{position:relative;display:block;width:clamp(150px,19vw,270px);flex:none;text-decoration:none}
.track img{width:100%;height:auto;aspect-ratio:9/16;object-fit:cover}
.track span{position:absolute;left:0;right:0;bottom:0;padding:26px 10px 9px;background:linear-gradient(transparent,#000);font-size:13px;line-height:1.4}
.track b{display:block;font-size:15px}
.title{flex:1;display:grid;grid-template-columns:1fr auto;align-items:end;gap:24px;padding:clamp(20px,3vw,40px) 24px clamp(24px,3vw,40px)}
.title h1{font-size:clamp(64px,13.5vw,230px);line-height:.95}
.title .side{text-align:right;padding-bottom:1vw}
.title .en{font-size:clamp(18px,2.3vw,38px);line-height:1.1;color:#fff}
.title .who{margin-top:8px;font-size:clamp(14px,1.2vw,17px);color:#BFC5C1}
.title .acts{margin-top:20px;display:flex;gap:10px;justify-content:flex-end;flex-wrap:wrap}
/* intro */
.intro{padding:clamp(70px,10vw,150px) 0}
.intro p{font-size:clamp(22px,3vw,44px);line-height:1.5;font-weight:700;letter-spacing:-.02em;max-width:24em}
.intro p em{font-style:normal;background:linear-gradient(transparent 62%,#BFE3D2 62%)}
/* channels */
.chan{background:var(--green);color:#fff;padding:clamp(60px,8vw,120px) 0}
.chan table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}
.chan th,.chan td{text-align:left;vertical-align:baseline;padding:clamp(16px,2vw,28px) 20px clamp(16px,2vw,28px) 0;border-top:1px solid rgba(255,255,255,.35)}
.chan thead th{font-size:14px;font-weight:500;border-top:0;padding-block:0 12px;opacity:.75}
.chan tbody th{font-size:clamp(17px,1.6vw,22px);font-weight:700}
.chan td.big{font-family:'Archivo','Black Han Sans',sans-serif;font-stretch:125%;font-weight:900;font-size:clamp(40px,6.5vw,104px);line-height:1;letter-spacing:-.03em;white-space:nowrap}
.chan td.big small{font-family:'Black Han Sans',sans-serif;font-size:.42em;letter-spacing:0;margin-left:.12em}
.chan td span,.chan th span{display:block;font-size:15px;opacity:.85;font-weight:500}
.note{margin-top:18px;font-size:14px;opacity:.8}
section.pad{padding:clamp(70px,9vw,140px) 0 0}
.sub{max-width:34em;margin:-8px 0 clamp(24px,3vw,40px);font-size:18px;color:var(--gra)}
/* fits */
.fits{list-style:none;display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(14px,2vw,28px)}
.fits li{background:#000;color:#fff;display:grid;grid-template-columns:42% 1fr}
.fits img{width:100%;height:100%;aspect-ratio:9/16;object-fit:cover}
.fits div{padding:18px 16px;display:flex;flex-direction:column}
.fits h3{font-size:clamp(17px,1.5vw,21px);line-height:1.45;font-weight:700}
.fits p{font-size:14px;color:#BFC5C1;margin-top:6px}
.fits .cat{margin-top:auto;padding-top:14px;border-top:1px solid #444;color:#fff;font-weight:500}
/* script sheets */
.sheets{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(14px,2vw,28px)}
.sheet{background:var(--pale);padding:clamp(22px,2.4vw,34px);min-height:300px;display:flex;flex-direction:column;box-shadow:6px 6px 0 #000}
.sheet:nth-child(2){transform:translateY(22px)}
.sheet .sn{font-family:'Archivo',sans-serif;font-stretch:125%;font-weight:900;font-size:15px}
.sheet h3{margin-top:4px;font-size:20px;font-weight:700;padding-bottom:12px;border-bottom:2px solid #000}
.sheet .slug{margin-top:16px;font-weight:700;font-size:15px}
.sheet p{margin-top:8px;font-size:17px;line-height:1.85}
.flag{margin-top:clamp(40px,4vw,56px);font-size:14px;color:var(--gra)}
/* sizes */
.sizes{display:grid;grid-template-columns:repeat(3,1fr);gap:clamp(14px,2vw,28px);align-items:end}
.sizes figure{display:grid;grid-template-columns:auto 1fr;gap:20px;align-items:end;border-top:2px solid #000;padding-top:20px}
.fr{position:relative;background:#000;aspect-ratio:9/16;width:clamp(84px,9vw,128px)}
.fr i{position:absolute;background:#3FBF8E}
.s1 i{width:26%;height:12%;right:14%;bottom:22%}
.s2 i{left:0;right:0;top:34%;height:34%}
.s3 i{inset:0}
.sizes h3{font-family:'Black Han Sans',sans-serif;font-weight:400;font-size:clamp(26px,2.6vw,38px);line-height:1.2}
.sizes p{margin-top:6px;font-size:16px;color:var(--gra)}
/* steps */
.steps{list-style:none;counter-reset:s;display:grid;grid-template-columns:repeat(4,1fr);border-top:2px solid #000}
.steps li{counter-increment:s;padding:20px 20px 0 0}
.steps li+li{padding-left:20px;border-left:1px solid var(--rule)}
.steps li::before{content:counter(s);font-family:'Archivo',sans-serif;font-stretch:125%;font-weight:900;font-size:clamp(44px,5vw,76px);line-height:1;color:var(--green)}
.steps b{display:block;margin-top:10px;font-size:20px}.steps span{color:var(--gra);font-size:16px}
/* ask */
.ask{margin-top:clamp(80px,10vw,150px);background:var(--pale);padding:clamp(56px,7vw,100px) 0}
.ask .two{display:grid;grid-template-columns:1fr 1.3fr;gap:clamp(28px,5vw,80px)}
.ask dl{margin-top:24px}.ask dl div{display:flex;gap:14px;padding:6px 0}.ask dt{width:3.5em;color:var(--gra)}
form label{display:block;font-size:14px;font-weight:500;margin-bottom:14px}
form input,form textarea,form select{display:block;width:100%;margin-top:6px;font:inherit;font-size:16px;padding:12px;border:1px solid #9AA19D;background:#fff;border-radius:0}
form textarea{min-height:130px}form .r2{display:grid;grid-template-columns:1fr 1fr;gap:14px}
form .agree{display:flex;gap:8px;align-items:flex-start;font-weight:400}form .agree input{width:auto;margin-top:5px}
form .hp{position:absolute;left:-9999px;width:1px;height:1px}
.pnote{margin:4px 0 18px;font-size:12.5px;line-height:1.7;color:var(--gra)}
form .btn.solid{background:#000;color:#fff;border-color:#000;cursor:pointer}form .btn.solid:hover{background:var(--green);border-color:var(--green)}
.msg{margin-top:12px;font-size:15px;font-weight:500}
footer{background:#000;color:#B9BEBB;padding:clamp(40px,5vw,70px) 0 34px;overflow:hidden;font-size:14px}
footer .wm{container-type:inline-size;width:min(100% - 48px,1200px);margin-inline:auto}
footer .giant{font-family:'Archivo',sans-serif;font-stretch:125%;font-weight:900;font-size:20cqw;line-height:.82;letter-spacing:-.03em;color:#fff;text-align:center;white-space:nowrap}
footer .col{margin-top:30px;display:flex;flex-wrap:wrap;justify-content:space-between;gap:12px}footer a{margin-left:16px}footer a:hover{color:#fff}
@media (max-width:860px){
 .title{grid-template-columns:1fr}.title .side{text-align:left}.title .acts{justify-content:flex-start}
 .hud nav a:not(:last-child){display:none}
 .fits,.sheets,.sizes{grid-template-columns:1fr}.sheet:nth-child(2){transform:none}.sheet{min-height:0}
 .steps{grid-template-columns:1fr 1fr}.steps li:nth-child(3){padding-left:0;border-left:0}.steps li:nth-child(n+3){margin-top:26px}
 .ask .two,form .r2{grid-template-columns:1fr}
 .chan table,.chan thead,.chan tbody,.chan tr,.chan th,.chan td{display:block}.chan thead{display:none}
 .chan tbody tr{border-top:1px solid rgba(255,255,255,.35);padding:18px 0}.chan th,.chan td{border:0;padding:3px 0}
}
@media (prefers-reduced-motion:reduce){.track,.rec i{animation:none}html{scroll-behavior:auto}}
'''
HTML='''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
@@HEAD@@<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,100..900&family=Black+Han+Sans&family=Gothic+A1:wght@400;500;700;900&display=swap" rel="stylesheet">
<style>@@CSS@@</style>
</head>
<body>
<div class="hero">
  <header class="hud">
    <a class="name wide" href="/">CMDMT</a>
    <nav><a href="https://www.youtube.com/@13picshow" rel="noopener">유튜브</a><a href="https://www.instagram.com/13pictureshow/" rel="noopener">인스타그램</a><a href="#contact">협찬 문의</a></nav>
  </header>
  <p class="rec" aria-hidden="true"><span><i></i>REC</span><span>13픽쳐쇼 릴스</span><span class="tc" id="tc">00:00:00:00</span></p>
  <div class="film"><div class="track">@@STRIP@@</div></div>
  <div class="title">
    <h1>이야기의 맛</h1>
    <div class="side">
      <p class="en wide" lang="en">Flavour of the story</p>
      <p class="who">13픽쳐쇼를 만드는 캠디먼트 스튜디오</p>
      <p class="acts"><a class="btn solid" href="#contact">협찬 문의하기</a><a class="btn" href="https://www.youtube.com/@13picshow" rel="noopener">13픽쳐쇼 보기</a></p>
    </div>
  </div>
</div>
<main>
<section class="intro col">
  <p>캠디먼트 스튜디오는 13픽쳐쇼를 만듭니다. 중고거래, 택시, 엘리베이터처럼 누구나 겪는 장소와 물건에서 시작하는 짧은 드라마입니다. 협찬을 받으면 <em>제품이 이야기 안에서 실제로 쓰이는 회차</em>를 만들어 인스타그램과 유튜브에 올립니다.</p>
</section>

<section class="chan" id="channels">
  <div class="col">
    <h2>채널 현황</h2>
    <table>
      <thead><tr><th>채널</th><th>가장 많이 본 영상</th><th>구독자 · 팔로워</th><th>그 밖에</th></tr></thead>
      <tbody>
        <tr><th>인스타그램<span>@13pictureshow</span></th><td class="big">130<small>만 회</small><span style="font:500 15px/1.6 'Gothic A1',sans-serif;letter-spacing:0;margin-top:10px">릴스 ‘중고거래’</span></td><td>약 3천 명</td><td>10만 회를 넘긴 릴스 8편</td></tr>
        <tr><th>유튜브<span>@13picshow</span></th><td class="big">68<small>만 회</small><span style="font:500 15px/1.6 'Gothic A1',sans-serif;letter-spacing:0;margin-top:10px">단편 ‘그래서 죽이기로 했다’</span></td><td>약 3,570명</td><td>채널 누적 104만 회</td></tr>
      </tbody>
    </table>
    <p class="note">2026년 12월 1일 기준이며 유튜브 누적 조회수는 11월 기준입니다. 광고비를 써서 올린 조회수는 없습니다.</p>
  </div>
</section>

<section class="pad col">
  <h2>제품이 들어가는 자리</h2>
  <p class="sub">13픽쳐쇼 이야기는 대부분 일상 속 서비스나 물건에서 시작합니다. 협찬 회차에서는 제품이 문제를 푸는 쪽에 섭니다.</p>
  <ul class="fits">@@FITS@@</ul>
</section>

<section class="pad col">
  <h2>이런 협찬 회차를<br>만들 수 있습니다</h2>
  <div class="sheets">
    <article class="sheet"><p class="sn">S#1</p><h3>택시 호출 앱</h3><p class="slug">택시 안, 밤</p><p>막차를 놓친 여자가 택시를 부른다. 기사는 지름길이라며 처음 보는 길로 들어선다. 친구 휴대폰에 공유된 경로가 멈춘 곳에 경찰차가 먼저 와 있다.</p></article>
    <article class="sheet"><p class="sn">S#2</p><h3>스마트 도어락</h3><p class="slug">현관 앞, 새벽</p><p>이사 온 첫날, 도어락 앱에 새벽 3시 출입 기록이 찍힌다. 다음 날도, 그다음 날도. 들어온 사람은 전 세입자가 아니다.</p></article>
    <article class="sheet"><p class="sn">S#3</p><h3>블랙박스</h3><p class="slug">지하 주차장, 낮</p><p>아랫집 남자가 주차장 접촉 사고의 목격자를 찾는다. 주인공의 블랙박스에 찍힌 건 사고가 아니다.</p></article>
  </div>
  <p class="flag">위 세 편은 예시입니다. 실제 협찬이 아니며 특정 브랜드와 관계없습니다.</p>
</section>

<section class="pad col">
  <h2>제품이 나오는 크기</h2>
  <div class="sizes">
    <figure><div class="fr s1" aria-hidden="true"><i></i></div><figcaption><h3>소품</h3><p>제품이 장면 안에 놓이거나 인물이 자연스럽게 씁니다.</p></figcaption></figure>
    <figure><div class="fr s2" aria-hidden="true"><i></i></div><figcaption><h3>장면</h3><p>제품을 쓰는 장면이 따로 들어가고, 제품 이름이 대사에 나옵니다.</p></figcaption></figure>
    <figure><div class="fr s3" aria-hidden="true"><i></i></div><figcaption><h3>이야기</h3><p>제품이 사건을 풀거나 결말을 바꾸는 열쇠가 됩니다.</p></figcaption></figure>
  </div>
  <p class="flag">비용은 크기와 편수에 따라 달라서, 문의를 받은 뒤 안내합니다.</p>
</section>

<section class="pad col">
  <h2>진행 순서</h2>
  <ol class="steps">
    <li><b>문의</b><span>제품과 알리고 싶은 점, 공개를 원하는 시기를 보내 주세요.</span></li>
    <li><b>이야기 제안</b><span>제품이 들어갈 이야기 한두 개를 짧게 써서 보내 드립니다.</span></li>
    <li><b>각본 확인</b><span>브랜드와 각본을 함께 확인한 뒤 촬영합니다.</span></li>
    <li><b>공개</b><span>‘유료 광고 포함’을 표시해 13픽쳐쇼 채널에 올립니다. <a href="/notes/branded-content-disclosure/">광고 표시 기준 보기</a></span></li>
  </ol>
</section>
</main>

<div class="ask" id="contact">
  <div class="col two">
    <div>
      <h2>협찬 문의</h2>
      <p>제품과 공개를 원하는 시기를 적어 주세요. 기업 홍보 영상 같은 외주 제작 문의는 <a href="https://149film.com" rel="noopener">149필름</a>에서 받습니다.</p>
      <dl><div><dt>메일</dt><dd><a href="mailto:149sjun@gmail.com">149sjun@gmail.com</a></dd></div><div><dt>전화</dt><dd><a href="tel:01026245129">010-2624-5129</a></dd></div></dl>
    </div>
    @@FORM@@
  </div>
</div>
<footer><div class="wm"><p class="giant" aria-hidden="true">CMDMT</p></div><div class="col"><p>캠디먼트 스튜디오는 149필름 프로덕션이 운영합니다</p><p><a href="/privacy/">개인정보 처리방침</a><a href="https://149film.com" rel="noopener">149film.com</a></p></div></footer>
<script>
(function(){var tc=document.getElementById('tc');if(!tc)return;function p(n){return(n<10?'0':'')+n}
function up(){var f=Math.floor(window.scrollY/4);tc.textContent='00:'+p(Math.floor(f/1440)%60)+':'+p(Math.floor(f/24)%60)+':'+p(f%24)}
window.addEventListener('scroll',up,{passive:true});up()})();
</script>
@@JS@@
</body>
</html>'''
body=transform(HTML.replace('@@STRIP@@',strip).replace('@@FITS@@',fitc).replace('@@FORM@@','@@F@@'))
html=body.replace('@@HEAD@@',rd('home_head.html')).replace('@@CSS@@',CSS).replace('@@F@@',rd('home_form.html')).replace('@@JS@@',rd('home_form.js.html'))
(site/'index.html').write_text(html,encoding='utf-8'); print('index.html',len(html))
