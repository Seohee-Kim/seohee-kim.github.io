---
title: DE
icon: fas fa-server
order: 2
---

**Data Engineering**

{% assign entries = site.posts | where: "section", "DE" %}
{% for entry in entries %}
- [{{ entry.title | escape }}]({{ entry.url | relative_url }}) ({{ entry.date | date: "%Y-%m-%d" }})
{% else %}
아직 발행한 글이 없습니다.
{% endfor %}
