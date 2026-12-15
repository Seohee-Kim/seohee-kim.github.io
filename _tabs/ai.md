---
title: AI
icon: fas fa-robot
order: 4
---

**Artificial Intelligence**

{% assign entries = site.posts | where: "section", "AI" %}
{% for entry in entries %}
- [{{ entry.title | escape }}]({{ entry.url | relative_url }}) ({{ entry.date | date: "%Y-%m-%d" }})
{% else %}
아직 발행한 글이 없습니다.
{% endfor %}
