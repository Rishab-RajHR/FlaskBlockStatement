Flask uses Jinja2 templating to structure HTML pages efficiently.

Blocks allow child templates to replace or extend specific sections of a base layout.

Defined using {% block name %}{% endblock %} inside base.html.

Common blocks include: title, content, header, footer.

Child templates use {% extends "base.html" %} to inherit the layout.

Blocks help avoid repeating code across pages and keep designs consistent.

Useful for multi-page websites, dashboards, and reusable layouts.
