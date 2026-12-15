# _build — cmdmt.com 페이지 생성 스크립트

GitHub Pages로 그대로 서비스되는 정적 사이트다. index.html은 직접 편집하고, 아래 페이지는 스크립트로 만든다.

- `build_bsd.py` → /branded-short-drama/
- `build_pages.py` → /notes/ (제작 가이드 글), /privacy/
- `notes.py` → 가이드 글 목록 (노트 목록과 숏드라마 페이지의 '의뢰 전에 읽어 보세요' 링크에 함께 쓰임)
- `noperiod.py` → 본문 한글 문장 끝 마침표 제거(문장 사이는 줄바꿈). 사이트 전체 원칙

스타일은 index.html의 `<style>`을 그대로 가져온다. index.html CSS를 바꿨다면 두 스크립트를 다시 실행한다.

## 가이드 글 추가 순서
1. build_pages.py의 `# ---------- notes index ----------` 위에 새 글 블록 추가 (기존 글 형식 참고, 출처 목록 필수)
2. notes.py의 NOTES 맨 위에 (경로, 분류, 제목) 추가
3. `python3 build_pages.py && python3 build_bsd.py`
4. sitemap.xml에 주소 추가
5. 커밋, `git -c push.negotiate=true push origin main`

## 글 원칙
- 확인된 출처만 쓰고 글 끝에 출처 목록을 단다. 15단어 넘는 인용 금지, 문장은 다시 쓴다
- 회사 가격, 일정 약속, 확인 안 된 실적을 쓰지 않는다
- 13픽쳐쇼 숫자는 사이트에 이미 공개된 값만 쓴다
- '한 사람이 다 한다' 같은 개인 강조, 공포 전문 같은 장르 한정 표현을 쓰지 않는다

## 분석·문의
- 검색 등록: Google Search Console (googlebc1777b1125a2519.html), 네이버 서치어드바이저 소유 확인 태그는 index.html head (2026-12-01). 다음 웹마스터는 아직
- Google 애널리틱스 G-BYBW2C9RHL (모든 페이지 head)
- Microsoft Clarity zmqsk7pjja (모든 페이지 head, GA 바로 아래). 문의 양식에는 data-clarity-mask="true"로 기록 가림
- 문의 양식 → Google 설문지 'cmdmt.com 프로젝트 문의' → 응답 시트(Drive, 소유자만 열람). 항목 이름과 entry ID는 index.html의 GF.map 참고 (source = 알게 된 경로, entry.2012084949)
- 이 저장소와 _build 폴더는 공개되어 있고 사이트 주소로도 열린다. 비밀값, 내부 문서 ID, 개인 연락처를 여기에 적지 않는다
- 개인정보 처리방침을 바꾸는 수집 항목·도구 변경은 /privacy/ 를 먼저 고친다
