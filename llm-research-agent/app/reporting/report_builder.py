"""Report building stub."""

from __future__ import annotations

from typing import Sequence

from jinja2 import Template


TEMPLATE = Template("""
# Research Summary
Topic: {{ topic }}

{% for fragment in fragments %}
## Step {{ fragment.step }}
{{ fragment.content }}

{% endfor %}
""")


def build_markdown(topic: str, fragments: Sequence[object]) -> str:
    return TEMPLATE.render(topic=topic, fragments=fragments)

