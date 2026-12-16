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

## 블로그 메뉴

홈 아래에 DA, DE, DS, AI를 둔다. 태그와 정보는 독립 메뉴로 표시한다.

글의 YAML 헤더에서 `section`으로 분야를 지정한다.

- `DA` 데이터 아키텍처와 데이터 분석
- `DE` 데이터 엔지니어링
- `DS` 통계 모형, 예측, 머신러닝
- `AI` 생성형 AI와 에이전트 활용

## 디자인

- [상단 경로](_includes/topbar.html)는 메뉴 계층을 표시한다. 글 페이지에서는 홈 > 섹션(DA, DE, DS, AI) > 글 제목 순서로 표시한다.
- [파비콘](_includes/favicons.html)은 GitHub 프로필 사진을 사용한다.
- [테마 스타일](assets/css/jekyll-theme-chirpy.scss)에서 Chirpy의 밝은 모드와 어두운 모드 색상, 글꼴, 카드와 사이드바 스타일을 설정한다.
- 링크, 태그, 버튼, 메뉴의 호버와 포커스는 모두 메인 컬러 한 가지로 표시한다.
- 기본 화면은 다크 모드다. 화면 모드는 검색창 오른쪽 버튼에서만 바꾼다.
- [화면 모드 전환 스크립트](assets/js/theme-switch.js)에서 검색창 오른쪽의 전환 버튼을 만든다.
- [글꼴과 스크립트 설정](_includes/metadata-hook.html)에서 Pretendard Variable, 다크 모드 기본값, 화면 모드 전환 스크립트를 불러온다.
- [섹션 글 목록](_includes/section-list.html)에서 DA, DE, DS, AI 탭의 글 목록을 홈 목록과 같은 모양으로 그린다.
- [홈 레이아웃](_layouts/home.html)은 섹션 탭과 같은 위계로 맨 위에 제목(홈)과 설명을 둔다.
- 제목과 설명이 있는 목록 페이지에서는 오른쪽 패널의 위쪽을 글 목록 위 선에 맞춘다. 정렬 규칙은 [레이아웃 기준선](assets/css/layout-grid.scss)에 둔다.
- 상단 바 아래 선과 푸터 위 선은 사이드바 하단 선처럼 본문 영역 양끝까지 긋는다. 상단 경로와 푸터 글자는 같은 크기와 색을 쓴다.
- 사이드바 메뉴, 사이드바 하단, 검색창, 화면 모드 버튼의 아이콘은 모두 16px이다.
- 글은 카테고리 대신 섹션으로 나눈다. [글 레이아웃](_layouts/post.html)은 글 하단의 카테고리 링크를 빼고, 카테고리 페이지는 만들지 않는다. 글 목록 행과 [검색 결과](assets/js/data/search.json)의 분류에는 섹션을 표시한다.
- [홈](_layouts/home.html) 첫 화면은 [분야 카드](_includes/home-sections.html)(섹션별 글 수와 최근 글)와 최근 글 목록을 보여준다. 홈 설명은 `_config.yml`의 `description`, 분야 카드 설명은 각 탭의 `subtitle`을 쓴다. 새 문구를 만들지 않고 기존 문구를 다시 쓴다.
- [읽는 시간 표시](_includes/read-time.html)는 "읽는 시간 6분" 순서로 쓴다. 글 정보는 "게시", "작성자", "읽는 시간" 이름표 뒤에 값을 둔다.
- 글 페이지의 오른쪽 패널에는 목차만 둔다. 최근 글 목록과 자주 쓴 태그는 목록 페이지에서만 보인다.
- [문구 설정](_data/locales/ko-KR.yml)에서 푸터와 글 하단 라이선스 문구를 영어로 바꾼다. 적지 않은 문구는 테마의 한국어 문구를 쓴다.
- [아이콘 설정](_sass/site-icons.scss)에서 테마의 Font Awesome 아이콘 클래스를 [Lucide 아이콘](assets/icons/lucide/)과 [브랜드 로고](assets/icons/brands/)로 바꿔 그린다. Lucide는 ISC 라이선스, 브랜드 로고는 Simple Icons(CC0)를 쓴다.
