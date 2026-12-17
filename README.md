# seohee-kim.github.io

## 개요

Seohee Kim의 데이터 분석과 데이터 엔지니어링 기록을 모은 기술 블로그입니다. [블로그 열기](https://seohee-kim.github.io/)

## 실행 환경

| 항목 | 값 |
| --- | --- |
| 실행 형태 | 정적 웹사이트 |
| 인프라 유형 | 관리형 정적 호스팅 |
| 운영 플랫폼/연동 서비스 | GitHub Actions에서 Jekyll과 Chirpy로 사이트를 빌드하고 GitHub Pages에 배포 |
| 실행주기/트리거 | `main` 브랜치에 변경을 푸시하면 빌드와 배포 실행 |
| 도커 사용 여부 | N |
| 클라우드플레어 사용 여부 | N |

## 문서

- [블로그 글 작성 규칙](guides/chirpy-writing-guide.md)
- [블로그 초안과 분석 노트북](_drafts/)
- [GitHub 저장소 등록 및 문서 작성 지침](guides/github-repository-workflow.md)
- [Chirpy 공식 데모](https://chirpy.cotes.page/)는 이 블로그의 디자인 레퍼런스입니다. 왼쪽 프로필과 메뉴, 가운데 글 목록, 오른쪽 최근 글 목록과 자주 쓴 태그 구성을 참고했습니다.
- [Chirpy 테마 저장소](https://github.com/cotes2020/jekyll-theme-chirpy)

## 폴더 구조

| 경로 | 역할 |
| --- | --- |
| [.github/](.github/) | GitHub Actions 빌드, 링크 검사, Pages 배포 |
| [guides/](guides/) | 작성 규칙과 저장소 관리 지침 |
| [site/](site/) | Jekyll 사이트 소스 |

`site/_drafts/`는 초안과 연결된 노트북, `site/_posts/`는 발행 글을 담는다. `site/_tabs/`는 메뉴 컬렉션이다. 화면 소스는 `site/theme/` 아래에 모은다. `layouts/`는 페이지 틀, `includes/`는 공통 요소, `data/`는 화면 문구와 설정, `sass/`는 Sass 공통 코드다. 브라우저에서 읽는 CSS, JavaScript, 아이콘과 글 이미지는 `site/assets/`에 둔다.

GitHub Actions는 `site/`를 Jekyll 소스 폴더로 지정해 빌드한다. 저장소 경로의 `site/`는 블로그 주소에 붙지 않는다.

## 블로그 메뉴

홈 아래에 DA, DE, DS, AI를 둔다. 태그와 정보는 독립 메뉴로 표시한다.

글의 YAML 헤더에서 `section`으로 분야를 지정한다.

- `DA` 데이터 아키텍처와 데이터 분석
- `DE` 데이터 엔지니어링
- `DS` 통계 모형, 예측, 머신러닝
- `AI` 생성형 AI와 에이전트 활용

## 디자인

- [상단 경로](site/theme/includes/topbar.html)는 메뉴 계층을 표시한다. 글 페이지에서는 홈 > 섹션(DA, DE, DS, AI) > 글 제목 순서로 표시한다.
- [파비콘](site/theme/includes/favicons.html)은 GitHub 프로필 사진을 사용한다.
- [테마 스타일](site/assets/css/jekyll-theme-chirpy.scss)에서 Chirpy의 밝은 모드와 어두운 모드 색상, 글꼴, 카드와 사이드바 스타일을 설정한다.
- 링크, 태그, 버튼, 메뉴의 호버와 포커스는 모두 메인 컬러 한 가지로 표시한다.
- 기본 화면은 다크 모드다. 화면 모드는 검색창 오른쪽 버튼에서만 바꾼다.
- [화면 모드 전환 스크립트](site/assets/js/theme-switch.js)에서 검색창 오른쪽의 전환 버튼을 만든다.
- [글꼴과 스크립트 설정](site/theme/includes/metadata-hook.html)에서 Pretendard Variable, 다크 모드 기본값, 화면 모드 전환 스크립트를 불러온다.
- 모든 페이지는 같은 머리 구조를 쓴다: 제목(사이드바 메뉴 이름) > 영어 설명 > 기준선 > 본문. [페이지 레이아웃](site/theme/layouts/page.html)이 탭 페이지(DA, DE, DS, AI, 태그, 정보)를, [태그별 레이아웃](site/theme/layouts/tag.html)과 [404](site/assets/404.html)가 같은 구조를 쓴다. 영어 설명은 탭의 `subtitle`, 없으면 테마 영어 문구(Home, Tags, About)를 쓴다.
- [글 목록 행](site/theme/includes/section-list.html)은 섹션 탭과 태그별 페이지가 함께 쓴다.
- 브라우저 탭 제목은 모든 페이지가 "페이지 이름 | Seohee Kim"이다. 홈은 [head](site/theme/includes/head.html)에서 바꾼다.
- 오른쪽 패널의 위쪽은 모든 페이지에서 설명 아래 기준선(본문 시작선)에 맞춘다. 정렬 규칙은 [레이아웃 기준선](site/assets/css/layout-grid.scss)에 둔다.
- 상단 바 아래 선과 푸터 위 선은 사이드바 하단 선처럼 본문 영역 양끝까지 긋는다. 상단 경로와 푸터 글자는 같은 크기와 색을 쓴다.
- 사이드바 메뉴, 사이드바 하단, 검색창, 화면 모드 버튼의 아이콘은 모두 16px이다.
- 글은 카테고리 대신 섹션으로 나눈다. 카테고리 페이지는 만들지 않는다.
- 글 정보는 모든 곳(글 목록 행, 글 페이지, [검색 결과](site/theme/includes/search-loader.html), 관련된 글)에서 아이콘 + 값 형식이다: 달력 + 날짜, 폴더 + 섹션. 글 페이지는 수정일(되돌리기 시계)과 읽는 시간(시계)을 더한다. 작성자는 표시하지 않는다.
- [글 레이아웃](site/theme/layouts/post.html)은 태그를 글 하단 대신 글 정보 바로 아래에 둔다.
- 글 정보 글자와 태그 칩 글자는 같은 크기(13px)이고, 아이콘과 내용 사이 간격은 모든 곳에서 같다(0.375rem). 태그 칩은 글 페이지, 오른쪽 패널, 태그 페이지에서 같은 모양이다.
- [태그 페이지](site/theme/layouts/tags.html)는 태그 칩 목록과 태그별 글 수 막대 그래프(자주 쓴 태그)를 보여준다. 그래프가 있으므로 이 페이지에서는 오른쪽 패널의 자주 쓴 태그를 숨긴다.
- 빈 상태 문구(아직 발행한 글이 없습니다.)는 목록 요약 글과 같은 크기, 더 연한 색이고 아래 선이 없다.
- 검색창과 화면 모드 버튼은 같은 높이(2rem)다.

### 좁은 화면

화면이 좁아져도 넓은 화면과 같은 구성을 유지하고, 공간이 없는 기능은 다른 형태로 바꾸지 않고 숨긴다.

- 페이지 제목과 설명은 모든 폭에서 본문 맨 위에 보인다. 글 제목과 같은 높이에서 시작한다.
- 오른쪽 칸(바로가기, 최근 글 목록, 자주 쓴 태그)은 1200px 이상에서만 보인다. 그보다 좁으면 바로가기를 버튼이나 팝업으로 바꾸지 않고 보여주지 않는다.
- 850px 미만에서는 사이드바가 왼쪽 위 메뉴 버튼으로, 검색창이 검색 아이콘으로 바뀐다. 상단 가운데에는 사이트 이름이 보인다.
- 목록 행, 글 정보, 검색 결과의 날짜와 분야는 모든 폭에서 한 줄에 같은 간격으로 놓인다.
- [홈](site/theme/layouts/home.html) 본문은 [분야 카드](site/theme/includes/home-sections.html)만 둔다. 카드마다 섹션 이름, 글 수, 탭 설명, 최근 글 최대 3개를 보여준다. 글이 적어도 최근 글 3줄 자리를 항상 확보한다. 최근 글 목록은 오른쪽 패널에만 둔다. 홈은 글 목록이 없으므로 페이지 넘김(paginate)을 쓰지 않는다.
- 새 문구를 만들지 않고 기존 문구를 다시 쓴다.
- [읽는 시간 표시](site/theme/includes/read-time.html)는 "6분"처럼 숫자와 단위를 붙여 쓴다.
- 글 페이지의 오른쪽 패널에는 목차만 둔다. 최근 글 목록과 자주 쓴 태그는 목록 페이지에서만 보인다.
- [문구 설정](site/theme/data/locales/ko-KR.yml)에서 푸터, 글 하단 라이선스 문구와 같은 줄의 공유 문구(Share)를 영어로 바꾸고, 섹션 탭 이름을 등록한다. 적지 않은 문구는 테마의 한국어 문구를 쓴다.
- [아이콘 설정](site/theme/sass/site-icons.scss)에서 테마의 Font Awesome 아이콘 클래스를 [Lucide 아이콘](site/assets/icons/lucide/)과 [브랜드 로고](site/assets/icons/brands/)로 바꿔 그린다. Lucide는 ISC 라이선스, 브랜드 로고는 Simple Icons(CC0)를 쓴다.
