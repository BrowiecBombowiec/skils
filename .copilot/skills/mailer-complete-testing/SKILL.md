# Mailer Complete Testing Skill

## 🎯 Cel Umiejętności

Wspieranie tworzenia **kompletnych, profesjonalnych testów** dla wszystkich komponentów projektu Mailer:
- ✅ Walidacja emaili
- ✅ Wysyłanie wiadomości
- ✅ Zarządzanie subskrybentami
- ✅ Interfejs web (Flask)

Skill zapewnia **gotowe wzorce**, **fixture'y**, **strategie mockowania** i **wytyczne coverage**.

---

## 📋 Kontekst Projektowy

| Aspekt | Wartość |
|--------|---------|
| **Projekt** | Mailer (Python + Flask) |
| **Framework** | pytest + pytest-cov |
| **Python** | 3.9+ |
| **Mocking** | unittest.mock, pytest-mock |
| **Coverage Target** | ≥ 80% |
| **Test Organization** | Separate `/tests/` directory |

---

## 🏗️ Architektura Testów

### Struktura Projektu
```
mailer/
├── email_sender.py      # Wysyłanie emaili
├── subscribers.py       # Zarządzanie subskrybentami
├── validators.py        # Walidacja danych
└── web.py              # Flask aplikacja

tests/
├── __init__.py
├── conftest.py          # Shared fixtures
├── test_email_sender.py
├── test_subscribers.py
├── test_validators.py
└── test_web.py
```

### Wzorzec Testowy (Arrange-Act-Assert)
```python
class TestComponent:
    """Testy dla konkretnego komponentu."""
    
    # 1. ARRANGE - Setup
    def test_scenario(self, fixture):
        # Setup warunków początkowych
        data = {"email": "user@example.com"}
        
        # 2. ACT - Akcja
        result = component.do_something(data)
        
        # 3. ASSERT - Weryfikacja
        assert result.success == True
```

---

## 🧪 Komponenty do Testowania

### 1️⃣ Email Validation Tests

**Moduł:** `mailer/validators.py`

#### Wzorzec: Walidacja Formatu Email

```python
import pytest
from mailer.validators import EmailValidator

class TestEmailValidator:
    """Testy walidatora emaili."""
    
    @pytest.mark.parametrize("email,expected", [
        # Valid emails
        ("user@example.com", True),
        ("user+tag@domain.co.uk", True),
        ("first.last@company-name.org", True),
        ("user_123@sub.domain.com", True),
        
        # Invalid emails
        ("invalid@", False),
        ("@domain.com", False),
        ("user@.com", False),
        ("user", False),
        ("user @example.com", False),  # Spacja
        ("", False),
        (None, False),
    ])
    def test_email_format_validation(self, email, expected):
        """Test walidacji formatu emaila (parametryzowany)."""
        result = EmailValidator.validate(email)
        assert result == expected
    
    def test_email_length_validation(self):
        """Test limitów długości emaila."""
        too_long = "a" * 100 + "@example.com"
        assert EmailValidator.validate(too_long) == False
    
    def test_email_normalization(self):
        """Test normalizacji emaila (whitespace trimming)."""
        email = "  user@example.com  "
        result = EmailValidator.validate(email)
        assert result == True
```

#### Edge Cases
```python
def test_unicode_characters_in_email(self):
    """Test obsługi Unicode w emailu."""
    email = "użytkownik@example.com"
    result = EmailValidator.validate(email)
    assert result == False  # Standard RFC nie obsługuje

def test_email_with_dots(self):
    """Test emaila z wieloma kropkami."""
    email = "user.name.extended@sub.domain.co.uk"
    assert EmailValidator.validate(email) == True
```

---

### 2️⃣ Email Sending Tests

**Moduł:** `mailer/email_sender.py`

#### Wzorzec: Wysłanie Emaila (z Mockowaniem)

```python
import pytest
from unittest.mock import Mock, patch, MagicMock
from mailer.email_sender import EmailSender
from mailer.exceptions import SMTPException

class TestEmailSender:
    """Testy systemu wysyłania emaili."""
    
    @pytest.fixture
    def mock_smtp(self):
        """Mock SMTP servera."""
        with patch('mailer.email_sender.smtplib.SMTP') as mock:
            yield mock.return_value
    
    @pytest.fixture
    def sender(self, mock_smtp):
        """EmailSender z zmockowanym SMTP."""
        return EmailSender(smtp_client=mock_smtp)
    
    # ✅ Happy Path
    def test_send_email_single_recipient(self, sender, mock_smtp):
        """Test wysłania emaila do jednego odbiorcy."""
        # Arrange
        recipient = "user@example.com"
        subject = "Welcome"
        body = "Hello User"
        
        # Act
        result = sender.send(recipient, subject, body)
        
        # Assert
        assert result.success == True
        mock_smtp.sendmail.assert_called_once()
    
    # ✅ Happy Path - Multiple Recipients
    def test_send_email_multiple_recipients(self, sender, mock_smtp):
        """Test wysłania emaila do wielu odbiorców."""
        recipients = ["user1@example.com", "user2@example.com"]
        subject = "Newsletter"
        body = "Content"
        
        result = sender.send(recipients, subject, body)
        
        assert result.success == True
        assert mock_smtp.sendmail.call_count == 1
    
    # ❌ Error Handling
    def test_send_email_smtp_failure(self, sender, mock_smtp):
        """Test obsługi błędu SMTP."""
        mock_smtp.sendmail.side_effect = SMTPException("Connection failed")
        
        result = sender.send("user@example.com", "Subject", "Body")
        
        assert result.success == False
        assert result.error is not None
    
    # ❌ Validation Errors
    def test_send_email_invalid_recipient(self, sender):
        """Test wysłania do nieprawidłowego odbiorcy."""
        result = sender.send("invalid-email", "Subject", "Body")
        
        assert result.success == False
    
    # 📎 Attachments
    def test_send_email_with_attachment(self, sender, mock_smtp):
        """Test wysłania emaila z załącznikiem."""
        result = sender.send(
            "user@example.com",
            "Report",
            "See attachment",
            attachment="report.pdf"
        )
        
        assert result.success == True
        # Verify attachment handling
        call_args = mock_smtp.sendmail.call_args
        assert 'attachment' in str(call_args)
```

#### Wzorzec: Fixture dla Shared Setup

```python
@pytest.fixture
def email_config():
    """Konfiguracja email dla testów."""
    return {
        "sender": "noreply@mailer.com",
        "timeout": 5,
        "retry_count": 3
    }

@pytest.fixture
def test_recipients():
    """Testowe adresy email."""
    return [
        "user1@example.com",
        "user2@example.com",
        "user3@example.com"
    ]

@pytest.fixture
def sample_email():
    """Przykładowa wiadomość."""
    return {
        "subject": "Test Subject",
        "body": "Test body content",
        "html": "<h1>Test</h1>"
    }
```

---

### 3️⃣ Subscribers Management Tests

**Moduł:** `mailer/subscribers.py`

#### Wzorzec: Zarządzanie Subskrybentami

```python
import pytest
from mailer.subscribers import SubscriberManager
from mailer.exceptions import DuplicateSubscriberError

class TestSubscriberManager:
    """Testy zarządzania subskrybentami."""
    
    @pytest.fixture
    def manager(self):
        """SubscriberManager z pustą bazą."""
        return SubscriberManager(db=None)  # In-memory dla testów
    
    # ✅ Add Subscriber
    def test_add_subscriber_success(self, manager):
        """Test dodania nowego subskrybenta."""
        result = manager.add("user@example.com", "John Doe")
        
        assert result.success == True
        assert manager.count() == 1
    
    def test_add_subscriber_invalid_email(self, manager):
        """Test dodania subskrybenta z nieprawidłowym emailem."""
        result = manager.add("invalid-email", "John")
        
        assert result.success == False
    
    def test_add_duplicate_subscriber(self, manager):
        """Test dodania duplikatowego subskrybenta."""
        manager.add("user@example.com", "John")
        
        with pytest.raises(DuplicateSubscriberError):
            manager.add("user@example.com", "John")
    
    # ✅ List Subscribers
    def test_list_subscribers(self, manager):
        """Test wyliczenia wszystkich subskrybentów."""
        manager.add("user1@example.com", "User 1")
        manager.add("user2@example.com", "User 2")
        
        subscribers = manager.list_all()
        
        assert len(subscribers) == 2
    
    # ✅ Remove Subscriber
    def test_remove_subscriber(self, manager):
        """Test usunięcia subskrybenta."""
        manager.add("user@example.com", "User")
        result = manager.remove("user@example.com")
        
        assert result.success == True
        assert manager.count() == 0
    
    def test_remove_nonexistent_subscriber(self, manager):
        """Test usunięcia nieistniejącego subskrybenta."""
        result = manager.remove("nonexistent@example.com")
        
        assert result.success == False
    
    # 🔍 Search/Filter
    def test_search_subscribers_by_name(self, manager):
        """Test wyszukiwania subskrybentów po nazwie."""
        manager.add("john@example.com", "John Doe")
        manager.add("jane@example.com", "Jane Smith")
        
        results = manager.search_by_name("John")
        
        assert len(results) == 1
        assert results[0]["name"] == "John Doe"
```

---

### 4️⃣ Flask Web Interface Tests

**Moduł:** `mailer/web.py`

#### Wzorzec: Testing Flask Routes

```python
import pytest
from mailer.web import create_app

class TestFlaskInterface:
    """Testy interfejsu web Flask."""
    
    @pytest.fixture
    def app(self):
        """Flask aplikacja w trybie testowym."""
        app = create_app()
        app.config['TESTING'] = True
        return app
    
    @pytest.fixture
    def client(self, app):
        """Test client dla aplikacji."""
        return app.test_client()
    
    # ✅ GET Routes
    def test_home_page_loads(self, client):
        """Test czy strona główna się ładuje."""
        response = client.get('/')
        
        assert response.status_code == 200
        assert b'Mailer' in response.data  # Check content
    
    def test_subscribers_page(self, client):
        """Test strony subskrybentów."""
        response = client.get('/subscribers')
        
        assert response.status_code == 200
    
    # ✅ POST Routes
    def test_add_subscriber_form(self, client):
        """Test dodania subskrybenta przez formularz."""
        response = client.post('/subscribers/add', data={
            'email': 'user@example.com',
            'name': 'John Doe'
        })
        
        assert response.status_code == 302  # Redirect po sukcesie
    
    def test_add_subscriber_invalid_email(self, client):
        """Test formularza z nieprawidłowym emailem."""
        response = client.post('/subscribers/add', data={
            'email': 'invalid-email',
            'name': 'John'
        })
        
        assert response.status_code == 400  # Bad request
    
    # ✅ Error Handling
    def test_404_nonexistent_route(self, client):
        """Test 404 dla nieistniejącej ścieżki."""
        response = client.get('/nonexistent')
        
        assert response.status_code == 404
```

---

## 📊 Coverage & Quality Requirements

### Minimalne Wymagania Coverage

| Komponent | Minimum | Target |
|-----------|---------|--------|
| Funkcje | 100% | 100% |
| Gałęzie (branches) | 80% | 90% |
| Linie | 85% | 95% |
| **Projekt ogółem** | **80%** | **90%** |

### Konfiguracja Coverage (`setup.cfg`)

```ini
[coverage:run]
branch = True
source = mailer
omit =
    */tests/*
    */__init__.py
    setup.py

[coverage:report]
precision = 2
show_missing = True
fail_under = 80

[coverage:html]
directory = htmlcov
```

### Polecenia Coverage

```bash
# Uruchom testy z coverage
pytest --cov=mailer --cov-report=html tests/

# Sprawdź report
open htmlcov/index.html
```

---

## 🛠️ Narzędzia & Konfiguracja

### Instalacja Zależności

```bash
pip install pytest
pip install pytest-cov
pip install pytest-mock
pip install pytest-flask  # Dla Flask testów
```

### Plik `requirements-dev.txt`

```
pytest>=7.0
pytest-cov>=4.0
pytest-mock>=3.10
pytest-flask>=1.2
```

### Plik `pytest.ini`

```ini
[pytest]
minversion = 7.0
testpaths = tests
python_files = test_*.py
python_classes = Test*
python_functions = test_*
addopts = -v --tb=short
```

---

## 📝 Checklist Tworzenia Testu

```markdown
Przed napisaniem testu sprawdź:

- [ ] Test ma jasną nazwę opisującą co testuje
- [ ] Używa wzorca Arrange-Act-Assert
- [ ] Testuje SINGLEty jedną rzecz (one assertion rule)
- [ ] Mocks/fixtures są poprawnie skonfigurowane
- [ ] Edge cases są pokryte (empty, None, invalid)
- [ ] Error cases są testowane
- [ ] Parametryzacja dla multiple scenarios
- [ ] Brak twardych zależności od stanu (isolation)
- [ ] Test jest szybki (< 100ms jeśli możliwe)
- [ ] Kod testowy jest czysty i czytełny
```

---

## 🚀 Quick Start

### Krok 1: Struktura Testów
```bash
mkdir -p tests
touch tests/__init__.py
touch tests/conftest.py  # Shared fixtures
```

### Krok 2: Napisz Pierwszy Test
```python
# tests/test_validators.py
import pytest
from mailer.validators import EmailValidator

def test_valid_email():
    assert EmailValidator.validate("user@example.com") == True

def test_invalid_email():
    assert EmailValidator.validate("invalid") == False
```

### Krok 3: Uruchom Testy
```bash
pytest tests/
pytest tests/ -v  # Verbose
pytest tests/ --cov=mailer  # Z coverage
```

---

## 💡 Best Practices

### ✅ Do's

```python
# ✅ Jasna nazwa testu
def test_email_validation_accepts_valid_format():
    pass

# ✅ Jedno assertion na test
def test_subscriber_count_increases():
    assert manager.count() == expected

# ✅ Mockuj external dependencies
@patch('mailer.email_sender.smtplib.SMTP')
def test_with_mocked_smtp(mock_smtp):
    pass

# ✅ Parametryzuj multiple scenarios
@pytest.mark.parametrize("input,expected", [
    ("valid@example.com", True),
    ("invalid", False),
])
def test_scenarios(input, expected):
    pass
```

### ❌ Don'ts

```python
# ❌ Niejasna nazwa
def test_email():
    pass

# ❌ Multiple assertions
def test_everything():
    assert result1
    assert result2
    assert result3

# ❌ Testy zależne od siebie
def test_1_setup():
    pass
def test_2_uses_result_from_1():  # Zależy od test_1
    pass

# ❌ Mailowe testy bez mock'owania
def test_send_real_email():
    sender.send("real@email.com")  # Nie rób tego!
```

---

## 📚 Powiązane Zasoby

| Temat | Link |
|-------|------|
| pytest dokumentacja | https://docs.pytest.org |
| unittest.mock | https://docs.python.org/3/library/unittest.mock.html |
| pytest-flask | https://pytest-flask.readthedocs.io |
| Coverage.py | https://coverage.readthedocs.io |

---

## 🎓 Przykładowe Prompty do Użycia Skill

```
"Write a parametrized test for email validation using mailer-complete-testing skill"

"Create Flask route test with fixtures using mailer-complete-testing"

"Generate mocking pattern for SMTP in email sender test"

"Add comprehensive error handling tests for subscriber manager"
```

---

## ✨ Podsumowanie

Skill **mailer-complete-testing** zapewnia:

- ✅ **4 obszary testowania** (validation, sending, subscribers, web)
- ✅ **Gotowe wzorce** (fixtures, mocking, parametryzacja)
- ✅ **Wytyczne jakości** (coverage, best practices)
- ✅ **Checklist** dla pewności testów
- ✅ **Quick start** dla nowych developerów

Użyj tego skill'u aby pisać **szybko, bezpiecznie i profesjonalnie**.

---

**Ostatnia aktualizacja:** 2026-06-21  
**Wersja:** 1.0  
**Autor:** GitHub Copilot Skill Generator
