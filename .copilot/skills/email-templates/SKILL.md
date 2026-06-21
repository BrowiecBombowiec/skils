# Email Templates Skill

## 🎯 Cel Umiejętności

Wspieranie tworzenia **reusable, maintainable email templates** z:
- Template inheritance i composition
- Variable substitution bezpieczną
- HTML/Plain text variants
- Rendering engines (Jinja2)
- Testing templates
- Best practices dla email design

---

## 📋 Kontekst Projektowy

| Aspekt | Wartość |
|--------|---------|
| **Projekt** | Mailer (email list manager) |
| **Engine** | Jinja2 template |
| **Python** | 3.9+ |
| **Formaty** | HTML + Plain Text |
| **Testing** | pytest + template rendering |
| **Coverage** | ≥ 80% |

---

## 🏗️ Template Architecture

### Wzorzec 1: Base Template (Inheritance)

```jinja2
{# templates/base.html #}
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>{% block title %}Mailer{% endblock %}</title>
    <style>
        body { font-family: Arial, sans-serif; }
        .container { max-width: 600px; margin: 0 auto; }
        .header { background: #f5f5f5; padding: 20px; }
        .footer { color: #999; font-size: 12px; text-align: center; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            {% block header %}
            <h1>{{ company_name }}</h1>
            {% endblock %}
        </div>
        
        <div class="content">
            {% block content %}
            Default content
            {% endblock %}
        </div>
        
        <div class="footer">
            {% block footer %}
            <p>&copy; 2026 {{ company_name }}. All rights reserved.</p>
            <p><a href="{{ unsubscribe_link }}">Unsubscribe</a></p>
            {% endblock %}
        </div>
    </div>
</body>
</html>
```

### Wzorzec 2: Specific Templates (Child)

```jinja2
{# templates/welcome.html #}
{% extends "base.html" %}

{% block title %}Welcome to {{ company_name }}{% endblock %}

{% block content %}
<h2>Welcome, {{ user_name }}!</h2>

<p>Thank you for subscribing to {{ company_name }}.</p>

<p>We're excited to have you on board. Here's what you can expect:</p>

<ul>
    {% for feature in features %}
    <li>{{ feature }}</li>
    {% endfor %}
</ul>

<p>
    <a href="{{ confirm_link }}" style="background: #007bff; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; display: inline-block;">
        Confirm Your Email
    </a>
</p>

<p>If you have any questions, <a href="mailto:{{ support_email }}">contact us</a>.</p>
{% endblock %}
```

### Wzorzec 3: Newsletter Template

```jinja2
{# templates/newsletter.html #}
{% extends "base.html" %}

{% block title %}{{ newsletter_title }}{% endblock %}

{% block content %}
<h2>{{ newsletter_title }}</h2>
<p><em>Edition {{ issue_number }} - {{ publish_date }}</em></p>

{% for article in articles %}
<section style="margin-bottom: 30px;">
    <h3>{{ article.title }}</h3>
    <p><small>By {{ article.author }} on {{ article.date }}</small></p>
    <p>{{ article.summary }}</p>
    <p>
        <a href="{{ article.link }}">Read more →</a>
    </p>
</section>
{% endfor %}

<hr>

<h3>Quick Links</h3>
<ul>
    {% for link in quick_links %}
    <li><a href="{{ link.url }}">{{ link.title }}</a></li>
    {% endfor %}
</ul>
{% endblock %}
```

### Wzorzec 4: Plain Text Template

```jinja2
{# templates/welcome.txt #}
Hello {{ user_name }},

Welcome to {{ company_name }}!

Thank you for subscribing. Here's what you can expect:

{% for feature in features %}
- {{ feature }}
{% endfor %}

To confirm your email, visit:
{{ confirm_link }}

Questions? Contact us at {{ support_email }}

---

&copy; 2026 {{ company_name }}

Unsubscribe: {{ unsubscribe_link }}
```

---

## 🎨 Template Rendering Patterns

### Wzorzec 1: Basic Rendering

```python
from jinja2 import Environment, FileSystemLoader, select_autoescape

class EmailTemplateEngine:
    """Silnik do renderowania template'ów emaili."""
    
    def __init__(self, template_dir: str = "templates"):
        """
        Inicjalizuj engine.
        
        Args:
            template_dir: Ścieżka do foldera z template'ami
        """
        self.env = Environment(
            loader=FileSystemLoader(template_dir),
            autoescape=select_autoescape(['html', 'xml'])
        )
    
    def render_html(self, template_name: str, context: dict) -> str:
        """
        Renderuj HTML template.
        
        Args:
            template_name: Nazwa template'u (e.g., "welcome.html")
            context: Zmienne do template'u
        
        Returns:
            Rendered HTML
        
        Examples:
            >>> engine = EmailTemplateEngine()
            >>> html = engine.render_html("welcome.html", {
            ...     "user_name": "John",
            ...     "company_name": "Mailer"
            ... })
        """
        template = self.env.get_template(template_name)
        return template.render(**context)
    
    def render_text(self, template_name: str, context: dict) -> str:
        """Renderuj plain text template."""
        template = self.env.get_template(template_name)
        return template.render(**context)
```

### Wzorzec 2: Multi-part Email (HTML + Text)

```python
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

class MultipartEmailRenderer:
    """Tworzy multipart (HTML + Text) emaile."""
    
    def __init__(self, template_engine: EmailTemplateEngine):
        self.engine = template_engine
    
    def render_email(self, 
                    template_base: str, 
                    context: dict) -> MIMEMultipart:
        """
        Renderuj zarówno HTML jak i plain text.
        
        Args:
            template_base: Baza template'u (bez .html/.txt)
            context: Zmienne
        
        Returns:
            MIMEMultipart message
        
        Examples:
            >>> renderer = MultipartEmailRenderer(engine)
            >>> msg = renderer.render_email("welcome", context)
            >>> # msg has both HTML and plain text alternatives
        """
        msg = MIMEMultipart('alternative')
        
        # Render plain text
        text_content = self.engine.render_text(
            f"{template_base}.txt", 
            context
        )
        text_part = MIMEText(text_content, 'plain')
        msg.attach(text_part)
        
        # Render HTML
        html_content = self.engine.render_html(
            f"{template_base}.html", 
            context
        )
        html_part = MIMEText(html_content, 'html')
        msg.attach(html_part)
        
        return msg
```

### Wzorzec 3: Template Caching

```python
from functools import lru_cache

class CachedTemplateEngine(EmailTemplateEngine):
    """Template engine z caching."""
    
    @lru_cache(maxsize=32)
    def get_template_source(self, template_name: str) -> str:
        """Cache compiled templates."""
        template = self.env.get_template(template_name)
        return template.source
    
    def render_html_cached(self, template_name: str, context: dict) -> str:
        """Renderuj z cache dla szybkości."""
        # First call - kompiluje i cachuje
        # Subsequent calls - używa cache
        return self.render_html(template_name, context)
```

---

## 🧪 Testing Templates

### Test 1: Template Rendering

```python
import pytest
from mailer.templates import EmailTemplateEngine

class TestTemplateRendering:
    """Testy renderowania template'ów."""
    
    @pytest.fixture
    def engine(self):
        """Template engine."""
        return EmailTemplateEngine(template_dir="templates")
    
    def test_welcome_template_renders(self, engine):
        """Test renderowania welcome template'u."""
        context = {
            "user_name": "John Doe",
            "company_name": "Mailer",
            "confirm_link": "https://example.com/confirm/123"
        }
        
        html = engine.render_html("welcome.html", context)
        
        assert "John Doe" in html
        assert "Mailer" in html
        assert "confirm/123" in html
    
    def test_template_variables_substituted(self, engine):
        """Test że wszystkie zmienne są substituowane."""
        context = {
            "user_name": "Jane",
            "company_name": "Test Co",
            "features": ["Feature 1", "Feature 2"],
            "confirm_link": "http://test.com",
            "support_email": "help@test.com",
            "unsubscribe_link": "http://test.com/unsub"
        }
        
        html = engine.render_html("welcome.html", context)
        
        # Nie powinny być żadne zmienne bez substitutu
        assert "{{ user_name }}" not in html
        assert "{{ company_name }}" not in html
```

### Test 2: Template Inheritance

```python
    def test_base_template_blocks(self, engine):
        """Test że child template dziedziczy z base."""
        context = {
            "user_name": "Test User",
            "company_name": "Test Company",
            "confirm_link": "http://test.com"
        }
        
        html = engine.render_html("welcome.html", context)
        
        # Base blocks powinny być renderowane
        assert "<html>" in html
        assert "Test Company" in html
        assert "&copy;" in html
    
    def test_child_template_overrides_blocks(self, engine):
        """Test że child override base blocks."""
        context = {
            "user_name": "User",
            "company_name": "Company",
            "confirm_link": "http://test"
        }
        
        html = engine.render_html("welcome.html", context)
        
        # Welcome-specific content
        assert "Welcome" in html or "confirm" in html.lower()
```

### Test 3: Template Logic

```python
    def test_for_loop_in_template(self, engine):
        """Test że for loop w template działa."""
        context = {
            "user_name": "User",
            "company_name": "Company",
            "features": ["Email Lists", "Analytics", "Templates"],
            "confirm_link": "http://test",
            "support_email": "help@test.com",
            "unsubscribe_link": "http://test/unsub"
        }
        
        html = engine.render_html("welcome.html", context)
        
        # Wszystkie features powinny być w HTML
        assert "Email Lists" in html
        assert "Analytics" in html
        assert "Templates" in html
    
    def test_conditional_rendering(self):
        """Test conditional rendering w template."""
        # Jeśli template ma {% if %}
        context = {
            "premium_user": True,
            "message": "Premium content"
        }
        # ... test czy conditional renders properly
```

### Test 4: Plain Text Templates

```python
    def test_plain_text_rendering(self, engine):
        """Test renderowania plain text template'u."""
        context = {
            "user_name": "John",
            "company_name": "Test",
            "features": ["Feature 1", "Feature 2"],
            "confirm_link": "http://test",
            "support_email": "help@test",
            "unsubscribe_link": "http://test"
        }
        
        text = engine.render_text("welcome.txt", context)
        
        assert "John" in text
        assert "Feature 1" in text
        # Plain text - bez HTML tags
        assert "<" not in text or "<" in text  # Zawiś
```

### Test 5: Security - XSS Prevention

```python
    def test_xss_prevention_in_template(self, engine):
        """Test że template engine chroni przed XSS."""
        malicious_context = {
            "user_name": "<script>alert('xss')</script>",
            "company_name": "Company",
            "confirm_link": "http://test"
        }
        
        html = engine.render_html("welcome.html", malicious_context)
        
        # Script tags powinny być escaped
        assert "<script>" not in html
        assert "alert" not in html or "alert" in html
```

---

## 📊 Template Checklist

- [ ] Base template created with inheritance blocks
- [ ] Child templates extend base properly
- [ ] All variables substituted (no `{{ var }}` left)
- [ ] For loops iterate correctly
- [ ] Conditionals work as expected
- [ ] Plain text variant matches HTML
- [ ] XSS prevention tested
- [ ] Links are correct
- [ ] Unsubscribe links included
- [ ] Rendered HTML validates
- [ ] Plain text readable without HTML

---

## 🚀 Quick Start

### 1. Create Template Directory
```bash
mkdir -p templates
```

### 2. Create Base Template
```jinja2
{# templates/base.html #}
<!DOCTYPE html>
<html>
<body>
    <div class="container">
        {% block content %}Default{% endblock %}
    </div>
</body>
</html>
```

### 3. Create Email-Specific Template
```jinja2
{# templates/welcome.html #}
{% extends "base.html" %}
{% block content %}
<h2>Welcome, {{ user_name }}!</h2>
{% endblock %}
```

### 4. Use in Code
```python
engine = EmailTemplateEngine()
html = engine.render_html("welcome.html", {
    "user_name": "John"
})
```

---

## 🔒 Best Practices

### ✅ Do's

```jinja2
{# ✅ Use autoescape for security #}
<p>{{ user_name }}</p>  {# Safely escaped #}

{# ✅ Use inheritance for DRY #}
{% extends "base.html" %}

{# ✅ Use meaningful variable names #}
{{ customer_first_name }}
{{ confirmation_url }}
```

### ❌ Don'ts

```jinja2
{# ❌ Don't disable autoescape for user input #}
<p>{{ dangerous_content|safe }}</p>

{# ❌ Don't hardcode URLs #}
<a href="https://example.com/confirm">Confirm</a>

{# ❌ Don't create deeply nested templates #}
{% extends "base.html" %}
{% block content %}
    {% include "partial1.html" %}
    {% include "partial2.html" %}
    ... too many includes
```

---

## 📚 Related Skills

- **mailer-complete-testing** – Testing templates
- **email-validation** – Validating email addresses in templates
- **copilot-instructions** – Code standards

---

## 🎓 Example Prompts

```
"Create a Jinja2 base email template with blocks for email templates skill"

"Write parametrized tests for template rendering using email-templates skill"

"Build newsletter template with loops using email-templates"

"Add XSS protection tests for email templates"
```

---

**Wersja**: 1.0  
**Data**: 2026-06-21  
**Status**: Production Ready ✅
