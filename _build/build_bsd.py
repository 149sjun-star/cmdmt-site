# /branded-short-drama/ → 새 홈(/)으로 넘기는 페이지 (2026-12-16 홈 개편)
# 13픽쳐쇼 유튜브 채널 상단 '브랜드 협업 문의' 링크가 이 주소를 가리키므로 페이지 자체는 남겨 둔다
# 예전 숏드라마 페이지는 git 기록(커밋 866a299 이전)에 있다
import pathlib
site = pathlib.Path(__file__).resolve().parent.parent
html = '''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>이야기의 맛 | 캠디먼트 스튜디오</title>
<link rel="canonical" href="https://cmdmt.com/">
<meta name="robots" content="noindex, follow">
<meta http-equiv="refresh" content="0; url=/">
<script>location.replace('/' + location.hash);</script>
</head>
<body>
<p><a href="/">캠디먼트 스튜디오 홈으로 이동</a></p>
</body>
</html>
'''
(site / 'branded-short-drama' / 'index.html').write_text(html, encoding='utf-8')
print('branded-short-drama → /')
