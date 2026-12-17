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

- [블로그 Markdown 서식 기준표](guides/blog-markdown-reference.md)는 블로그 전용 서식 문법을 확인할 때 본다.
- [블로그 글 편집과 발행 규칙](guides/blog-writing-guide.md)은 원문을 글로 다듬고 발행할 때 본다.
- [블로그 화면 개발 가이드](guides/blog-ui-guide.md)는 블로그 화면을 고칠 때 본다.
- [블로그 초안](site/_drafts/)
- [Chirpy 공식 데모](https://chirpy.cotes.page/)는 이 블로그의 디자인 레퍼런스입니다. 왼쪽 프로필과 메뉴, 가운데 글 목록, 오른쪽 최근 글 목록과 자주 쓴 태그 구성을 참고했습니다.
- [Chirpy 테마 저장소](https://github.com/cotes2020/jekyll-theme-chirpy)

## 폴더 구조

| 경로 | 역할 |
| --- | --- |
| [.github/](.github/) | GitHub Actions 빌드, 링크 검사, Pages 배포 |
| [guides/](guides/) | 작성 규칙과 저장소 관리 지침 |
| [site/](site/) | Jekyll 사이트 소스 |

`site/_drafts/`는 미발행 글, `site/_posts/`는 발행 글을 담는다. `site/_tabs/`는 메뉴 컬렉션이다. 화면 소스는 `site/theme/` 아래에 모은다. `layouts/`는 페이지 틀, `includes/`는 공통 요소, `data/`는 화면 문구와 설정, `sass/`는 Sass 공통 코드다. 브라우저에서 읽는 CSS, JavaScript, 아이콘과 글 이미지는 `site/assets/`에 둔다.

GitHub Actions는 `site/`를 Jekyll 소스 폴더로 지정해 빌드한다. 저장소 경로의 `site/`는 블로그 주소에 붙지 않는다.

## 블로그 메뉴

홈 아래에 DA, DE, DS, AI를 둔다. 태그와 정보는 독립 메뉴로 표시한다.

글의 YAML 헤더에서 `section`으로 분야를 지정한다.

- `DA` 데이터 아키텍처와 데이터 분석
- `DE` 데이터 엔지니어링
- `DS` 통계 모형, 예측, 머신러닝
- `AI` 생성형 AI와 에이전트 활용
