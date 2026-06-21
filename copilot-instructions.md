# GitHub Copilot Instructions - Mailer Project

Globalne wytyczne dla GitHub Copilota na poziomie projektu Mailer. Dokument określa standardy kodowania, konwencje i best practices dla wszystkich komponentów.

## 1. Wersja Pythona i Zależności

### Python Version
- **Wymaganá**: Python 3.9+
- **Preferowana**: Python 3.11+
- Nie używaj f-stringów starszych niż Python 3.6

### Zarządzanie Zależnościami
- Używaj `requirements.txt` dla produkcji
- Używaj `requirements-dev.txt` dla development
- Zawsze pinnuj wersje dla reproducibility
- Format: `package==X.Y.Z`

### Przykład requirements.txt
```
Flask==2.3.0
pytest==7.4.0
pytest-cov==4.1.0
```

---

## 2. Standardy Kodowania

### PEP 8 - Code Style
- Max 88 characters per line (Black formatter)
- 4 spaces indentation (NOT tabs)
- Use `black` for auto-formatting
- Use `flake8` for linting

### Type Hints - OBOWIĄZKOWE
```python
# ✅ Dobry kod - z type hints
def send_email(recipient: str, subject: str, body: str) -> Result:
    """Wysyła email do odbiorcy."""
    pass

# ❌ Niedopuszczalny - bez type hints
def send_email(recipient, subject, body):
    pass
```

### Nazewnictwo (Naming Conventions)
| Element | Konwencja | Przykład |
|---------|-----------|---------|
| Functions | `snake_case` | `send_email()` |
| Classes | `PascalCase` | `EmailSender` |
| Constants | `UPPER_SNAKE_CASE` | `MAX_RETRIES = 3` |
| Private | `_leading_underscore` | `_internal_method()` |
| Protected | `_protected_attr` | `_config` |

### Dokumentacja - Google Style Docstrings

```python
def send_email(recipient: str, subject: str, body: str) -> Result:
    """
    Wysyła email do wskazanego odbiorcy.
    
    Args:
        recipient: Adres email odbiorcy
        subject: Temat wiadomości
        body: Treść wiadomości
    
    Returns:
        Result: Obiekt z wynikiem operacji
            - success: bool
            - message_id: str | None
            - error: str | None
    
    Raises:
        ValidationError: Jeśli email jest nieprawidłowy
        SMTPException: Jeśli wysyłanie się nie powiodło
    
    Example:
        >>> result = send_email("user@example.com", "Hello", "Hi!")
        >>> assert result.success == True
    """
    pass
```

---

## 3. Struktura Kodu

### Rozmiary Modułów
- **Modułów**: max 500 linii
- **Funkcji**: max 50 linii
- **Metod w klasie**: max 30 linii
- Jeśli przekracza → refaktor na mniejsze funkcje

### Single Responsibility Principle (SRP)
```python
# ✅ Dobry kod - jedna odpowiedzialność
class EmailValidator:
    """Waliduje adresy email."""
    def validate(self, email: str) -> bool:
        pass

class EmailSender:
    """Wysyła wiadomości email."""
    def send(self, email: str, subject: str, body: str) -> Result:
        pass

# ❌ Niedopuszczalny - mieszane odpowiedzialności
class Email:
    def validate(self, email: str) -> bool:
        pass
    def send(self, email: str, subject: str, body: str) -> Result:
        pass
```

### Organizacja Kodu
```
mailer/
├── validators.py      # Walidacja danych
├── email_sender.py    # Logika wysyłania
├── subscribers.py     # Zarządzanie subskrybentami
├── web.py            # Flask aplikacja
├── exceptions.py     # Custom exceptions
└── __init__.py

tests/
├── __init__.py
├── conftest.py                  # Shared fixtures
├── test_validators.py
├── test_email_sender.py
├── test_subscribers.py
└── test_web.py
```

---

## 4. Testowanie (OBOWIĄZKOWE)

### Coverage Wymagania
- **Minimum**: 80% code coverage
- **Target**: 90% code coverage
- **Każda funkcja**: co najmniej 2 testy
- **Edge cases**: muszą być pokryte

### Framework Testowy
- Używaj `pytest` (NOT unittest)
- Używaj `pytest-mock` dla mockowania
- Używaj `pytest-cov` dla coverage reports

### Struktura Testu - Arrange-Act-Assert

```python
import pytest

class TestComponent:
    @pytest.fixture
    def setup(self):
        """Setup dla testów."""
        return Component()
    
    def test_happy_path(self, setup):
        # Arrange - przygotuj dane
        data = {"email": "user@example.com"}
        
        # Act - wykonaj akcję
        result = setup.method(data)
        
        # Assert - weryfikuj rezultat
        assert result.success == True
    
    def test_error_case(self, setup):
        # Edge cases i error scenarios
        with pytest.raises(ValidationError):
            setup.method(None)
```

### Uruchamianie Testów

```bash
# Wszystkie testy
pytest tests/ -v

# Z coverage report
pytest tests/ --cov=mailer --cov-report=html

# Konkretny test
pytest tests/test_validators.py::TestValidator::test_valid_email -v

# Stop on first failure
pytest tests/ -x
```

### Fixture Reusability
```python
@pytest.fixture
def mock_smtp():
    """Mock SMTP - używany w wielu testach."""
    with patch('mailer.email_sender.smtplib.SMTP') as mock:
        yield mock.return_value

@pytest.fixture
def test_email_data():
    """Testowe dane email - reusable fixture."""
    return {
        "recipient": "user@example.com",
        "subject": "Test",
        "body": "Test body"
    }
```

---

## 5. Bezpieczeństwo

### Secrets Management
- **Nigdy** commituj credentials, API keys, passwords
- Używaj environment variables dla wszystkich secrets
- Plik `.env` – NIGDY do repo

```python
# ✅ Dobry kod
import os
SMTP_PASSWORD = os.getenv('SMTP_PASSWORD')
SMTP_USER = os.getenv('SMTP_USER')

# ❌ Niedopuszczalny
SMTP_PASSWORD = "my-secret-password"  # NIE!
```

### Walidacja Inputu
```python
# ✅ Dobry kod - zawsze waliduj
def add_subscriber(email: str, name: str) -> Result:
    if not email or not isinstance(email, str):
        return Result(success=False, error="Invalid email")
    
    if len(email) > 254:
        return Result(success=False, error="Email too long")
    
    # Proceed with addition
    return add_to_database(email, name)

# ❌ Niedopuszczalny - bez walidacji
def add_subscriber(email: str, name: str):
    return add_to_database(email, name)  # Nie walidujesz!
```

### Error Handling
```python
# ✅ Dobry kod - explicit error handling
try:
    result = sender.send(email, subject, body)
except SMTPException as e:
    logger.error(f"SMTP error: {e}")
    return Result(success=False, error=str(e))
except ValidationError as e:
    logger.warning(f"Validation error: {e}")
    return Result(success=False, error=str(e))

# ❌ Niedopuszczalny - bare except
try:
    result = sender.send(email, subject, body)
except:  # NIE!
    pass
```

---

## 6. Konwencje Git'a

### Commit Messages
Używaj **Conventional Commits**:

```
<type>(<scope>): <subject>

<body>

<footer>
```

#### Typy Commitów
- `feat`: Nowa funkcjonalność
- `fix`: Bug fix
- `docs`: Dokumentacja
- `test`: Testy
- `refactor`: Refaktoryzacja kodu
- `style`: Formatowanie (bez zmian logiki)
- `chore`: Maintenance

#### Przykłady

```
feat(email): add retry mechanism for SMTP

Implement exponential backoff retry logic for failed SMTP connections.
Allows up to 3 retries before giving up.

Fixes #123
```

```
fix(validators): handle unicode emails correctly

EmailValidator now properly rejects unicode characters per RFC 5322.

Closes #456
```

```
test(subscribers): add parametrized test cases

Add parametrized tests for subscriber validation covering 20 edge cases.
```

### Branch Naming
- `feature/<description>` – Nowa funkcja
- `bugfix/<description>` – Bug fix
- `docs/<description>` – Dokumentacja
- `refactor/<description>` – Refaktoryzacja

Przykłady:
- `feature/email-retry-mechanism`
- `bugfix/unicode-email-validation`
- `docs/api-reference`

### Pull Requests
- **Obowiązkowe**:
  - Opisanie zmian w PR description
  - Minimum 1 reviewer
  - Wszystkie testy muszą przechodzić
  - Coverage nie może spaść poniżej 80%
- Usuwaj branch po merge'u

---

## 7. Architektura

### Separation of Concerns
```
Logic Layer (validators, email_sender, subscribers)
↓
Web Layer (Flask routes, templates)
↓
Database Layer (models, queries)
```

### Dependency Injection Pattern
```python
# ✅ Dobry kod - łatwy do testowania
class EmailSender:
    def __init__(self, smtp_client):
        self.smtp_client = smtp_client
    
    def send(self, email: str) -> Result:
        return self.smtp_client.sendmail(...)

# W testach - łatwe mockowanie
mock_smtp = Mock()
sender = EmailSender(smtp_client=mock_smtp)

# W produkcji
import smtplib
sender = EmailSender(smtp_client=smtplib.SMTP())
```

### Layer Organization

**Business Logic** (mailer/)
- Pure functions, no side effects
- Fully testable

**Web Layer** (mailer/web.py)
- Flask routes only
- Calls business logic

**Database Layer** (models, db.py)
- Abstraction for DB operations
- Mockable for tests

---

## 8. Tooling & Configuration

### EditorConfig (.editorconfig)
```ini
root = true

[*]
charset = utf-8
end_of_line = lf
indent_size = 4
indent_style = space
trim_trailing_whitespace = true

[*.md]
trim_trailing_whitespace = false
```

### pytest.ini
```ini
[pytest]
minversion = 7.0
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --tb=short
```

### setup.cfg (Coverage)
```ini
[coverage:run]
branch = True
source = mailer

[coverage:report]
precision = 2
show_missing = True
fail_under = 80
```

### .flake8 (Linting)
```ini
[flake8]
max-line-length = 88
exclude = .git,__pycache__,venv
ignore = E501  # Long lines handled by Black
```

---

## 9. Development Workflow

### Local Setup
```bash
# Clone repo
git clone <repo>
cd mailer

# Create virtual environment
python3.9 -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Run linting
black .
flake8 mailer/

# Run tests
pytest tests/

# Run with coverage
pytest tests/ --cov=mailer --cov-report=html
```

### Before Committing
```bash
# 1. Format code
black mailer/ tests/

# 2. Lint
flake8 mailer/ tests/

# 3. Run tests
pytest tests/ --cov=mailer

# 4. Check coverage >= 80%
# Look at htmlcov/index.html

# 5. Commit
git add .
git commit -m "feat(scope): description"
```

---

## 10. Copilot Skills & Agents

### Dostępne Skills
1. **mailer-complete-testing** – Testowanie wszystkich komponentów
2. **email-validation** – Walidacja emaili
3. **email-templates** – Templaty emaili

### Dostępne Agents
1. **docs-generator-agent** – Automatyczne generowanie dokumentacji

### Kiedy Używać Skills?
```
Pytasz o test? → Używaj mailer-complete-testing skill
Pytasz o walidację? → Używaj email-validation skill
Pytasz o templaty? → Używaj email-templates skill
```

### Jak Użyć Skills w Copilot Chat?
```
"Use mailer-complete-testing skill to write test for email sender"

"@copilot use email-validation skill for subscriber validation"
```

---

## 11. Szybka Referenca - Checklist

Przed commitem:
- [ ] Kod ma type hints
- [ ] Funkcje mają docstrings (Google style)
- [ ] PEP 8 (black + flake8 Pass)
- [ ] Testy pokrywają 80%+ kodu
- [ ] Brak credentials w kodzie
- [ ] Edge cases są testowane
- [ ] Commit message per Conventional Commits
- [ ] Branch named correctly

---

## 12. Przydatne Linki

| Temat | Link |
|-------|------|
| PEP 8 | https://pep8.org/ |
| Google Docstring | https://google.github.io/styleguide/pyguide.html |
| pytest | https://docs.pytest.org/ |
| Black Formatter | https://black.readthedocs.io/ |
| Conventional Commits | https://www.conventionalcommits.org/ |

---

**Wersja**: 1.0  
**Data**: 2026-06-21  
**Obowiązkowe**: Tak  
**Stanowisko**: Dla całego projektu Mailer
