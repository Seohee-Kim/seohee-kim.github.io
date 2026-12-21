# 저장소 작업 지침

[블로그](https://seohee-kim.github.io/)는 `main`에 푸시하면 GitHub Actions가 `site/`를 Jekyll 소스로 빌드해 GitHub Pages에 배포한다. 저장소 경로의 `site/`는 블로그 주소에 붙지 않는다.

| 문서 | 언제 보는지 |
| --- | --- |
| [서식 원칙](guides/blog-markdown-reference.md) | 블로그 전용 서식 문법을 확인할 때 |
| [글짓기 원칙](guides/blog-writing-guide.md) | 원문을 글로 다듬고 발행할 때 |
| [화면 원칙](guides/blog-ui-guide.md) | 블로그 화면을 고칠 때 |

| 경로 | 역할 |
| --- | --- |
| [.github/](.github/) | GitHub Actions 빌드, 링크 검사, Pages 배포 |
| [guides/](guides/) | 블로그 작성 규칙과 화면 지침 |
| [tools/](tools/) | 규약 검사 스크립트. 글을 고치면 `python3 tools/lint_posts.py`를 실행한다 |
| [site/_drafts/](site/_drafts/) | 미발행 초안 |
| [site/_posts/](site/_posts/) | 발행 글 |
| [site/_tabs/](site/_tabs/) | 메뉴 컬렉션 |
| [site/theme/](site/theme/) | 화면 소스. `layouts/`는 페이지 틀, `includes/`는 공통 요소, `data/`는 화면 문구와 설정, `sass/`는 Sass 공통 코드 |
| [site/assets/](site/assets/) | 브라우저에서 읽는 CSS, JavaScript, 아이콘과 글 자산 |

공통 문서 작성과 저장소 관리 규칙은 비공개 dev-guides의 GitHub 저장소 등록 및 문서 작성 지침을 따른다. 이 저장소는 공개라 README 규칙을 적용하지 않고 README를 두지 않는다.
