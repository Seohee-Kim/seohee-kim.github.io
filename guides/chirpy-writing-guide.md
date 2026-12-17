# 블로그 글 작성 규칙

## 본문

- 서론, 본론, 결론을 갖춘다. 서론에서 다룰 문제를 밝히고, 본론에서 방법과 결과를 설명하며, 결론에서 해석과 한계를 정리한다.
- 원본 이미지, 수식, 결과표는 해당 문단에 배치한다.
- 본문 제목은 `##`부터 시작한다. `##`와 `###` 제목은 목차에도 사용된다.
- 코드 블록에는 `sql`, `python`, `bash`처럼 언어를 지정한다.
- 수식이 필요하면 머리말에 `math: true`를 넣는다. Mermaid를 쓰면 `mermaid: true`를 넣는다.
- GTM, Jinja, dbt 예제에 Liquid 구분 기호가 들어가면 해당 블록을 `{% raw %}`와 `{% endraw %}`로 감싼다. 글 전체에서 Liquid를 끄려면 `render_with_liquid: false`를 쓴다.

[Chirpy 작성 안내](https://chirpy.cotes.page/posts/write-a-new-post/)

[블로그 파일 관리 및 발행 규칙](blog-publishing-workflow.md)
