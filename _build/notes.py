# 제작 가이드 글 목록 (최신 글이 위)
# 새 글을 추가하면 build_pages.py에 본문을 넣고, 여기 목록 맨 위에 한 줄 추가한 뒤
# build_pages.py → build_bsd.py 순서로 실행하고 sitemap.xml에도 주소를 추가한다
NOTES = [
    ('/notes/short-drama-metrics/', '성과 지표', '브랜드 숏드라마, 성과는 무엇으로 잴까'),
    ('/notes/video-production-brief/', '브리프', '브랜드 영상 제작 의뢰, 브리프에는 무엇을 적을까'),
    ('/notes/branded-content-disclosure/', '광고 표시', '브랜드 숏드라마, 광고 표시는 어떻게 해야 할까'),
    ('/notes/short-drama-episodes/', '편수 · 길이', '브랜드 숏드라마, 몇 편·몇 분으로 만들까'),
    ('/notes/short-drama-budget/', '예산', '브랜드 숏드라마 제작비는 무엇으로 정해질까'),
]

def reads_html(indent='      '):
    return '\n'.join(f'{indent}<a href="{p}"><span class="k">{k}</span><b>{t}</b><span class="ar">→</span></a>' for p, k, t in NOTES)
