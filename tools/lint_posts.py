#!/usr/bin/env python3
"""글과 초안이 guides/의 규약을 지키는지 검사한다.

사용법: python3 tools/lint_posts.py [파일...]
파일을 주지 않으면 site/_posts와 site/_drafts의 모든 글을 검사한다.
기계로 판정할 수 있는 규칙만 검사한다. 수치의 원문 대조, 용어 통일,
전문 용어의 첫 등장 풀이는 발행 검증에서 사람이 확인한다.
"""
import re
import sys
import glob

BANNED_CHARS = ["\u00b7", "\u2014"]  # 가운데점, 긴 대시
EXTERNAL_REF_WORDS = ["노트북", "ipynb", "dev-archives", "원문 요청"]
# 한 글에서 함께 쓰면 안 되는 같은 뜻의 용어. 괄호 안 풀이는 세지 않는다.
SYNONYM_GROUPS = [
    ("검색어", "키워드"), ("군집", "클러스터", "묶음"), ("모형", "모델"),
    ("설명변수", "외생변수", "독립변수"), ("종속변수", "반응변수"),
    ("자사명 검색량", "브랜드 검색량"), ("독자", "사용자", "이용자", "유저"),
    ("OLS", "최소제곱"), ("릿지", "Ridge"), ("라쏘", "Lasso"),
    ("결측값", "결측치"), ("추세", "트렌드"), ("실방문수", "방문객 수", "방문자 수"),
    ("이례성 점수", "이상 점수"), ("세션 시간", "체류 시간"),
    ("적합", "피팅"), ("교차검증", "교차 검증"),
]
# 영문 줄임말 통계 용어와 원어. 글에서 처음 나올 때 "줄임말 (원어)"로 쓴다.
ABBREVIATIONS = {
    "SARIMAX": "Seasonal AutoRegressive Integrated Moving Average with eXogenous regressors",
    "ADF": "Augmented Dickey-Fuller",
    "AIC": "Akaike Information Criterion",
    "ACF": "AutoCorrelation Function",
    "PACF": "Partial AutoCorrelation Function",
    "VIF": "Variance Inflation Factor",
    "OLS": "Ordinary Least Squares",
    "RSS": "Residual Sum of Squares",
    "DTW": "Dynamic Time Warping",
    "STL": "Seasonal-Trend decomposition using LOESS",
    "MAD": "Median Absolute Deviation",
    "GRP": "Gross Rating Point",
    "AF": "Average Frequency",
    "DAU": "Daily Active Users",
    "GA": "Google Analytics",
    "GA4": "Google Analytics 4",
    "GTM": "Google Tag Manager",
    "PDP": "Product Detail Page",
    "UTM": "Urchin Tracking Module",
    "MAPE": "Mean Absolute Percentage Error",
    "PCA": "Principal Component Analysis",
    "MTF": "Markov Transition Field",
}
FIGURATIVE_WORDS = ["출렁", "떠안", "스며들", "걷어내", "걸림돌", "우겨넣"]
SECTION_SET = ["요약", "서론", "본론", "결론"]
PROMPT_KINDS = {"info", "tip", "warning", "danger"}


EXEMPT = ["blog-format"]  # 마크다운 예시 글은 모든 서식을 보여주는 글이라 구조와 한도 규칙에서 제외한다


def lint(path):
    errors, warnings = [], []
    if any(name in path for name in EXEMPT):
        return [], []
    text = open(path, encoding="utf-8").read()
    parts = text.split("---\n", 2)
    if len(parts) < 3:
        return [f"{path}: 머리말이 없다"], []
    head, body = parts[1], parts[2]

    # 머리말
    m = re.search(r'title: "(.*)"', head)
    if not m:
        errors.append("머리말에 title이 없다")
    elif len(m.group(1)) > 35:
        errors.append(f"제목이 {len(m.group(1))}자다. 35자 이내로 쓴다")
    sec = re.search(r"section: (\w+)", head)
    if not sec:
        errors.append("머리말에 section이 없다")
    elif sec.group(1) not in ("DA", "DE", "AI"):
        errors.append(f"section {sec.group(1)}은 쓰지 않는다. DA, DE, AI 중 하나를 쓴다")
    for key in ["description:"]:
        if key not in head:
            errors.append(f"머리말에 {key}가 없다")
    if "categories" in head:
        errors.append("categories는 쓰지 않는다. section으로 분류한다")
    import os
    fname = os.path.basename(path)
    if not re.match(r"^\d{4}-\d{2}-\d{2}-[a-z0-9-]+\.md$", fname):
        errors.append("파일명을 YYYY-MM-DD-slug.md로 쓴다")
    mdate = re.search(r"date: (\d{4}-\d{2}-\d{2})", head)
    if not mdate:
        errors.append("머리말에 date(작성일)가 없다. 작성일은 사용자에게 확인한다")
    elif not fname.startswith(mdate.group(1)):
        errors.append(f"파일명 날짜와 머리말 date({mdate.group(1)})가 다르다")
    is_draft = "_drafts/" in path
    if is_draft and "published: false" not in head:
        errors.append("초안에는 published: false가 필요하다")
    if not is_draft and "published: true" not in head:
        errors.append("발행 글에는 published: true가 필요하다")

    # 본문: 코드 블록과 독립 수식을 제외하고 줄 단위 검사
    fence = disp = False
    h2 = []
    cur = sub = "(머리말 아래)"
    bold_by_sec, box_by_sec = {}, {}
    marks = total_boxes = 0
    has_math = False
    conclusion_has_limit = False
    in_math = False
    for n, ln in enumerate(body.split("\n"), 1):
        if ln.strip() == "$$":
            in_math = not in_math
        elif in_math and re.match(r"^\s*([-=+*]\s*$|[-+*]\s|#)", ln):
            errors.append(f"{n}행: 독립 수식 안의 줄이 -, =, +, *, #로 시작한다. GitHub 미리보기가 제목이나 목록으로 읽으므로 앞 줄 끝에 붙인다")
        st = ln.strip()
        if st.startswith("```"):
            fence = not fence
            continue
        if fence:
            continue
        if st == "$$":
            disp = not disp
            has_math = True
            continue
        if disp:
            if "\\operatorname" in ln:
                errors.append(f"{n}행: \\operatorname은 GitHub이 지원하지 않는다. \\mathrm을 쓴다")
            if "\\_" in ln:
                errors.append(f"{n}행: 수식 속 \\_는 GitHub 수식 인식을 깨뜨린다. 기호로 표기한다")
            continue
        if re.match(r"^# ", st):
            errors.append(f"{n}행: 본문에 H1을 쓰지 않는다. 제목은 머리말 title에 둔다")
        if re.match(r"^####", st):
            errors.append(f"{n}행: H4 아래 단계는 쓰지 않는다")
        if re.match(r"^## (?!#)", st):
            h2.append(st[3:])
            cur = st[3:]
            sub = cur
        if re.match(r"^### ", st):
            sub = st[4:]
        if cur == "요약":
            for w in ("다만", "한계", "해야 한다", "잠정", "어렵다"):
                if w in inline:
                    warnings.append(f"{n}행: 요약에 한계나 남은 검증으로 보이는 표현({w})이 있다. 결론으로 옮긴다")
        if cur == "결론" and "한계" in inline:
            conclusion_has_limit = True
        bold_by_sec.setdefault(cur, 0)
        box_by_sec.setdefault(sub, 0)
        inline = re.sub(r"`[^`]*`", "", ln)
        if not in_math:
            tilde_text = re.sub(r"\$\$.*?\$\$|~~|\]\([^)]*\)|https?://\S+", "", inline)
            if re.search(r"(?<!\\)~", tilde_text):
                errors.append(f"{n}행: 범위 물결표를 \\~로 쓰지 않았다. GitHub 미리보기에서 취소선이 된다")
        if re.search(r"!\[[^\]]*\]\([^)]*\)", ln) and re.sub(r"!\[[^\]]*\]\([^)]*\)(\{:[^}]*\})?", "", ln).strip():
            errors.append(f"{n}행: 이미지와 문장이 같은 줄에 있다. 이미지는 단독 문단으로 둔다")
        bolds = [b for b in re.findall(r"\*\*([^*]+)\*\*", inline)
                 if b not in ("정보", "팁", "풀이", "주의", "위험")]
        bold_by_sec[cur] += len(bolds)
        marks += inline.count("<mark>")
        mbox = re.match(r"^\{: \.prompt-(\w+) \}", st)
        if mbox and mbox.group(1) != "tip":
            total_boxes += 1
            box_by_sec[sub] += 1
            if mbox.group(1) not in PROMPT_KINDS:
                errors.append(f"{n}행: 안내 상자 종류 {mbox.group(1)}는 없다")
        if re.search(r"(?<![\$\\])\$(?!\$)([^\$\n]+?)(?<!\$)\$(?!\$)", inline):
            errors.append(f"{n}행: 단일 $ 인라인 수식은 렌더링되지 않는다. $$식$$으로 쓴다")
            has_math = True
        if "$$" in ln:
            has_math = True
        if "탓에" in inline:
            errors.append(f"{n}행: 탓에를 쓰지 않는다. 원인을 그대로 잇는 어미로 쓴다")
        for ch in BANNED_CHARS:
            if ch in ln:
                errors.append(f"{n}행: 가운데점이나 긴 대시를 쓰지 않는다")
        for w in EXTERNAL_REF_WORDS:
            if w in inline:
                errors.append(f"{n}행: 글 밖을 가리키는 표현({w})을 본문에 두지 않는다")
        for w in FIGURATIVE_WORDS:
            if w in inline:
                warnings.append(f"{n}행: 비유어 의심({w}). 정확한 서술어로 바꿀 수 있는지 확인한다")
        for m2 in re.finditer(r"(?:한|두|세|네|다섯|여섯|일곱|여덟|아홉|열)\s*(?:개|건|배|곳|단위|번(?!째))", inline):
            warnings.append(f"{n}행: 셈 표기 의심({m2.group(0)}). 아라비아 숫자에 한정사를 붙여 쓴다")

    if sec and sec.group(1) != "AI" and h2 != SECTION_SET:
        errors.append(f"H2 구성이 {h2}다. 요약, 서론, 본론, 결론 순서로 쓴다")
    if sec and sec.group(1) != "AI" and "결론" in h2 and not conclusion_has_limit:
        warnings.append("결론에 한계가 없다. 한계는 항상 결론에 포함한다")
    plain = re.sub(r"```.*?```", "", text, flags=re.S)
    abbr_text = re.sub(r"\A---\n.*?\n---\n", "", plain, flags=re.S)
    abbr_text = re.sub(r"\$\$.*?\$\$", "", abbr_text, flags=re.S)
    abbr_text = re.sub(r"`[^`\n]*`|!\[[^\]]*\]\([^)]*\)|\]\([^)]*\)|^#.*$|^\[\^[^\]]+\]:.*$", "", abbr_text, flags=re.M)
    for ab, full in ABBREVIATIONS.items():
        m_ab = re.search(r"(?<![A-Za-z_])" + ab + r"(?![A-Za-z0-9_])", abbr_text)
        if m_ab and not abbr_text[m_ab.end():].startswith(f" ({full})"):
            errors.append(f"{ab}가 처음 나오는 곳에 원어가 없다. '{ab} ({full})'로 쓴다")
    plain = re.sub(r"`[^`\n]*`", "", plain)
    plain = re.sub(r"\([^)\n]*\)", "", plain)
    for group in SYNONYM_GROUPS:
        used = [f"{w} {plain.count(w)}회" for w in group if w in plain]
        if len(used) > 1:
            errors.append("용어가 통일되지 않았다: " + ", ".join(used) + ". 하나로 통일한다")
    # 요약과 결론의 수치는 서론과 본론에 같은 값이 있어야 한다
    parts = re.split(r"^## (.+)$", plain, flags=re.M)
    secs = {parts[i].strip(): parts[i + 1] for i in range(1, len(parts) - 1, 2)}
    base = secs.get("서론", "") + secs.get("본론", "")
    for name in ("요약", "결론"):
        body = re.sub(r"\[\^[^\]]+\]:.*", "", secs.get(name, ""))
        for num in sorted(set(re.findall(r"-?\d[\d,]*(?:\.\d+)?", body))):
            if num not in base:
                errors.append(f"{name}의 수치 {num}이 서론과 본론에 없다. 본문에 근거가 있는 수치만 쓴다")
    for k, v in bold_by_sec.items():
        if v > 3:
            errors.append(f"'{k}' 절에 굵게가 {v}곳이다. 한 절 3곳 이하로 쓴다")
    if marks > 1:
        errors.append(f"형광펜이 {marks}곳이다. 글 전체 1곳 이하로 쓴다")
    for k, v in box_by_sec.items():
        if v > 1:
            errors.append(f"'{k}' 세부 절에 안내 상자가 {v}개다. 한 세부 절 1개 이하로 쓴다")
    if total_boxes > 3:
        errors.append(f"안내 상자가 {total_boxes}개다. 글 전체 3개 이하로 쓴다")
    if has_math and "math: true" not in head:
        errors.append("수식이 있는데 머리말에 math: true가 없다")
    if "```mermaid" in body and "mermaid: true" not in head:
        errors.append("Mermaid가 있는데 머리말에 mermaid: true가 없다")
    return errors, warnings


def main(argv):
    files = argv or sorted(glob.glob("site/_posts/*.md") + glob.glob("site/_drafts/*.md"))
    failed = False
    for f in files:
        errors, warnings = lint(f)
        for e in errors:
            print(f"오류  {f}: {e}")
            failed = True
        for w in warnings:
            print(f"주의  {f}: {w}")
    if not failed:
        print(f"검사한 글 {len(files)}개, 규칙 위반 없음")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
