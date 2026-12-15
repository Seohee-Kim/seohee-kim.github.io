---
title: DA
icon: fas fa-chart-bar
order: 1
---

**Data Architecture & Analytics**

{% assign entries = site.posts | where: "section", "DA" %}
{% for entry in entries %}
- [{{ entry.title | escape }}]({{ entry.url | relative_url }}) ({{ entry.date | date: "%Y-%m-%d" }})
{% else %}
아직 발행한 글이 없습니다.
{% endfor %}
