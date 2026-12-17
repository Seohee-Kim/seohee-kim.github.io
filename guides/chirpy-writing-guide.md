# 블로그 글 작성 규칙

## 파일과 발행

- 초안은 `site/_drafts/`에 두고 머리말에 `published: false`를 넣는다.
- 사용자가 발행을 요청한 글만 발행한다.
- 발행할 때는 `site/_posts/YYYY-MM-DD-slug.md`로 옮기고 `published: false`를 삭제한다.
- `slug`는 영어 소문자와 하이픈으로 쓴다. `sql-notes`의 글 주소는 `/posts/sql-notes/`다.

- 글 이미지는 글의 파일명에서 날짜와 확장자를 뺀 이름을 써서 `site/assets/img/posts/<slug>/`에 모은다. 초안이 발행돼도 이미지 폴더와 URL은 그대로 둔다. 글에서는 `/assets/img/posts/<slug>/`로 참조한다.
- 분석 노트북은 `site/_drafts/notebooks/<slug>/`에 원래 파일명으로 보관한다. 초안에서 상대경로로 연결한다. 글을 발행할 때는 공개할 노트북 링크만 GitHub 경로로 연결한다.
- 공개 저장소에 올리기 전에 노트북의 실행 출력과 민감한 값을 확인한다.
- 원본 이미지, 수식, 결과표는 해당 문단에 배치한다. 공개 전에 정확한 매출 수치 등 민감한 값만 가린다.

## 머리말

```yaml
---
title: "글 제목"
date: 2026-12-15 09:00:00 +0900
section: DA
tags: ["sql", "bigquery"]
description: "글의 핵심을 한두 문장으로 요약"
---
```

- `title`과 `section`을 지정한다. `section`은 대문자로 `DA`, `DE`, `DS`, `AI` 중 하나를 쓴다. 이 값으로 섹션 탭의 글 목록을 구성한다.
- 발행 시각 `date`는 한국 시간으로 쓰고 `+0900`을 붙인다.
- `tags`는 필요할 때 쓴다. 태그는 소문자로 통일한다. `description`은 목록에 표시하는 요약이다.
- `categories`는 쓰지 않는다. 글 분류는 `section`으로 하고, 목록과 검색 결과의 분류에도 `section` 값이 표시된다.

## 본문

- 서론, 본론, 결론을 갖춘다. 서론에서 다룰 문제를 밝히고, 본론에서 방법과 결과를 설명하며, 결론에서 해석과 한계를 정리한다.
- 본문 제목은 `##`부터 시작한다. `##`와 `###` 제목은 목차에도 사용된다.
- 코드 블록에는 `sql`, `python`, `bash`처럼 언어를 지정한다.
- 수식이 필요하면 머리말에 `math: true`를 넣는다. Mermaid를 쓰면 `mermaid: true`를 넣는다.
- GTM, Jinja, dbt 예제에 Liquid 구분 기호가 들어가면 해당 블록을 `{% raw %}`와 `{% endraw %}`로 감싼다. 글 전체에서 Liquid를 끄려면 `render_with_liquid: false`를 쓴다.

[Chirpy 작성 안내](https://chirpy.cotes.page/posts/write-a-new-post/)
