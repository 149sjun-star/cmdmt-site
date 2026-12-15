# _build — cmdmt.com 페이지 생성 스크립트

GitHub Pages로 그대로 서비스되는 정적 사이트다. 모든 페이지를 스크립트로 만든다. index.html을 직접 고치지 말고 build_home.py를 고친 뒤 다시 실행한다.

2026-12-16 개편: 캠디먼트(cmdmt.com)는 13픽쳐쇼 협찬 사이트, 외주 제작은 149필름(149film.com)이 맡는다.

- `build_home.py` → / (홈. 제목 '이야기의 맛 / Flavour of the story', 13픽쳐쇼 릴스 띠, 채널 현황 표, 제품이 들어가는 자리, 예시 회차, 제품이 나오는 크기, 진행 순서, 협찬 문의 양식)
- `build_bsd.py` → /branded-short-drama/ 를 홈으로 넘기는 페이지 (13픽쳐쇼 유튜브 채널의 '브랜드 협업 문의' 링크가 이 주소라 지우지 않는다)
- `build_pages.py` → /notes/ (제작 가이드 글), /privacy/
- `notes.py` → 가이드 글 목록
- `noperiod.py` → 본문 한글 문장 끝 마침표 제거(문장 사이는 줄바꿈). 사이트 전체 원칙
- `legacy_index.html` → 개편 전 홈. 가이드 글과 처리방침 페이지는 아직 이 스타일을 가져다 쓴다

홈 디자인 원칙: 흰 바탕, 진짜 검정, 글꼴은 Gothic A1 하나(로고와 영어 제목만 Archivo 넓은 폭). 제목 위 작은 영문 라벨, 한 단어 색 강조, 버튼 화살표, 순서가 아닌 곳의 번호, 경구식 문구를 쓰지 않는다. 13픽쳐쇼 숫자와 실제 작품으로 보여 준다. 예시 회차는 '실제 협찬 아님'을 밝힌다

## 가이드 글 추가 순서
1. build_pages.py의 `# ---------- notes index ----------` 위에 새 글 블록 추가 (기존 글 형식 참고, 출처 목록 필수)
2. notes.py의 NOTES 맨 위에 (경로, 분류, 제목) 추가
3. `python3 build_pages.py`
4. sitemap.xml에 주소 추가
5. 커밋, `git -c push.negotiate=true push origin main`

## 글 원칙
- 확인된 출처만 쓰고 글 끝에 출처 목록을 단다. 15단어 넘는 인용 금지, 문장은 다시 쓴다
- 회사 가격, 일정 약속, 확인 안 된 실적을 쓰지 않는다
- 13픽쳐쇼 숫자는 사이트에 이미 공개된 값만 쓴다
- '한 사람이 다 한다' 같은 개인 강조, 공포 전문 같은 장르 한정 표현을 쓰지 않는다

## 분석·문의
- 검색 등록: Google Search Console (googlebc1777b1125a2519.html), 네이버 서치어드바이저 소유 확인 태그는 홈 head(build_home.py) (2026-12-01). 다음 웹마스터는 아직
- Google 애널리틱스 G-BYBW2C9RHL (모든 페이지 head)
- Microsoft Clarity zmqsk7pjja (모든 페이지 head, GA 바로 아래). 문의 양식에는 data-clarity-mask="true"로 기록 가림
- 문의 양식 → Google 설문지 'cmdmt.com 프로젝트 문의' → 응답 시트(Drive, 소유자만 열람). 항목 이름과 entry ID는 build_home.py의 GF.map 참고 (홈 양식은 kind를 '브랜드 단편 · 숏드라마'로 고정해 보내고, 제품 링크는 내용 앞에 붙인다) (source = 알게 된 경로, entry.2012084949)
- 이 저장소와 _build 폴더는 공개되어 있고 사이트 주소로도 열린다. 비밀값, 내부 문서 ID, 개인 연락처를 여기에 적지 않는다
- 개인정보 처리방침을 바꾸는 수집 항목·도구 변경은 /privacy/ 를 먼저 고친다
