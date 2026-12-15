---
title: DS
icon: fas fa-flask
order: 3
---

**Data Science**

{% assign entries = site.posts | where: "section", "DS" %}
{% for entry in entries %}
- [{{ entry.title | escape }}]({{ entry.url | relative_url }}) ({{ entry.date | date: "%Y-%m-%d" }})
{% else %}
아직 발행한 글이 없습니다.
{% endfor %}
