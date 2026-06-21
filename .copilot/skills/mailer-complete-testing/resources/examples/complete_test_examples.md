# Pełne Przykłady Testów - Mailer Project

## Przykład 1: Email Validator Tests (Kompletny)

```python
# tests/test_validators.py
import pytest
from mailer.validators import EmailValidator, EmailValidationError

class TestEmailValidator:
    """Kompletne testy walidatora emaili."""
    
    # === VALID EMAILS ===
    @pytest.mark.parametrize("email", [
        "simple@example.com",
        "user+tag@example.co.uk",
        "first.last@subdomain.example.com",
        "user_123@company-name.org",
        "numbers123@numbers456.io",
    ])
    def test_accept_valid_emails(self, email):
        """Test akceptacji prawidłowych emaili."""
        result = EmailValidator.validate(email)
        assert result == True
    
    # === INVALID EMAILS ===
    @pytest.mark.parametrize("email", [
        "invalid@",              # Brak domeny
        "@example.com",          # Brak lokalnej części
        "user@.com",            # Domena bez nazwy
        "user",                 # Brak @ i domeny
        "user @example.com",    # Spacja
        "user@domain",          # Brak TLD
        "user@@example.com",    # Podwójne @
        "",                     # Pusty string
        None,                   # None
    ])
    def test_reject_invalid_emails(self, email):
        """Test odrzucenia nieprawidłowych emaili."""
        result = EmailValidator.validate(email)
        assert result == False
    
    # === EDGE CASES ===
    def test_email_with_spaces_trimmed(self):
        """Test trimowania spacji."""
        email = "  user@example.com  "
        result = EmailValidator.validate(email)
        assert result == True
    
    def test_very_long_email_rejected(self):
        """Test odrzucenia za długiego emaila."""
        email = "a" * 200 + "@example.com"
        result = EmailValidator.validate(email)
        assert result == False
    
    def test_special_chars_in_local_part(self):
        """Test specjalnych znaków w części lokalnej."""
        valid_emails = [
            "user+newsletter@example.com",
            "user.name@example.com",
            "user_name@example.com",
            "user-name@example.com",
        ]
        for email in valid_emails:
            assert EmailValidator.validate(email) == True
    
    # === EDGE CASE: Multiple dots ===
    def test_multiple_dots_in_domain(self):
        """Test wielu kropek w domenie."""
        email = "user@mail.company.co.uk"
        result = EmailValidator.validate(email)
        assert result == True
```

---

## Przykład 2: Email Sender Tests (z Mocking)

```python
# tests/test_email_sender.py
import pytest
from unittest.mock import Mock, patch, MagicMock, call
from mailer.email_sender import EmailSender
from mailer.exceptions import SMTPException, ValidationError

class TestEmailSender:
    """Kompletne testy wysyłania emaili."""
    
    @pytest.fixture
    def mock_smtp(self):
        """Mock SMTP serwera."""
        with patch('mailer.email_sender.smtplib.SMTP') as mock:
            instance = MagicMock()
            mock.return_value = instance
            yield instance
    
    @pytest.fixture
    def sender(self, mock_smtp):
        """EmailSender z mockiem."""
        return EmailSender(smtp_client=mock_smtp)
    
    @pytest.fixture
    def email_config(self):
        """Konfiguracja testowa."""
        return {
            'sender': 'noreply@mailer.com',
            'timeout': 5,
            'retries': 2
        }
    
    # === SUCCESSFUL SENDS ===
    def test_send_single_email_success(self, sender, mock_smtp):
        """Test wysłania emaila do jednego odbiorcy."""
        # Arrange
        recipient = "user@example.com"
        subject = "Welcome"
        body = "Welcome to Mailer"
        
        # Act
        result = sender.send(recipient, subject, body)
        
        # Assert
        assert result.success == True
        assert result.message_id is not None
        mock_smtp.sendmail.assert_called_once()
    
    def test_send_multiple_recipients(self, sender, mock_smtp):
        """Test wysłania emaila do wielu odbiorców."""
        # Arrange
        recipients = ["user1@example.com", "user2@example.com"]
        
        # Act
        result = sender.send(recipients, "Subject", "Body")
        
        # Assert
        assert result.success == True
        # Verify sendmail called with all recipients
        args, kwargs = mock_smtp.sendmail.call_args
        assert len(args[1]) == 2  # recipients list
    
    # === ERROR CASES ===
    def test_send_with_invalid_recipient(self, sender):
        """Test wysłania do nieprawidłowego odbiorcy."""
        # Act
        result = sender.send("invalid-email", "Subject", "Body")
        
        # Assert
        assert result.success == False
        assert "invalid" in result.error.lower()
    
    def test_send_smtp_connection_failure(self, sender, mock_smtp):
        """Test obsługi błędu połączenia SMTP."""
        # Arrange
        mock_smtp.sendmail.side_effect = SMTPException("Connection refused")
        
        # Act
        result = sender.send("user@example.com", "Subject", "Body")
        
        # Assert
        assert result.success == False
        assert "Connection" in result.error
    
    def test_send_with_timeout_retry(self, sender, mock_smtp, email_config):
        """Test retry'a przy timeout."""
        # Arrange
        mock_smtp.sendmail.side_effect = [
            TimeoutError("First attempt"),
            None  # Success on second attempt
        ]
        
        # Act
        result = sender.send("user@example.com", "Subject", "Body")
        
        # Assert
        assert result.success == True
        assert mock_smtp.sendmail.call_count == 2
    
    # === WITH ATTACHMENTS ===
    def test_send_with_attachment(self, sender, mock_smtp):
        """Test wysłania z załącznikiem."""
        # Act
        result = sender.send(
            "user@example.com",
            "Report",
            "See attached report",
            attachments=["report.pdf"]
        )
        
        # Assert
        assert result.success == True
        # Verify attachment was processed
        call_args = mock_smtp.sendmail.call_args[0][2]
        assert b'Content-Disposition: attachment' in call_args
```

---

## Przykład 3: Subscriber Manager Tests

```python
# tests/test_subscribers.py
import pytest
from mailer.subscribers import SubscriberManager
from mailer.exceptions import DuplicateSubscriberError, NotFoundError

class TestSubscriberManager:
    """Kompletne testy zarządzania subskrybentami."""
    
    @pytest.fixture
    def manager(self):
        """Manager z pustą bazą."""
        return SubscriberManager(db_path=':memory:')  # SQLite in-memory
    
    @pytest.fixture
    def sample_subscribers(self):
        """Przykładowe dane."""
        return [
            {"email": "john@example.com", "name": "John Doe"},
            {"email": "jane@example.com", "name": "Jane Smith"},
            {"email": "bob@example.com", "name": "Bob Johnson"},
        ]
    
    # === ADD OPERATIONS ===
    def test_add_subscriber_success(self, manager):
        """Test dodania subskrybenta."""
        # Act
        result = manager.add("user@example.com", "John Doe")
        
        # Assert
        assert result.success == True
        assert manager.count() == 1
    
    def test_add_duplicate_subscriber_raises_error(self, manager):
        """Test dodania duplikata."""
        # Arrange
        manager.add("user@example.com", "John")
        
        # Act & Assert
        with pytest.raises(DuplicateSubscriberError):
            manager.add("user@example.com", "John")
    
    def test_add_invalid_email(self, manager):
        """Test dodania z nieprawidłowym emailem."""
        # Act
        result = manager.add("invalid-email", "John")
        
        # Assert
        assert result.success == False
    
    # === LIST/QUERY OPERATIONS ===
    def test_list_all_subscribers(self, manager, sample_subscribers):
        """Test wyliczenia wszystkich."""
        # Arrange
        for sub in sample_subscribers:
            manager.add(sub["email"], sub["name"])
        
        # Act
        result = manager.list_all()
        
        # Assert
        assert len(result) == 3
    
    def test_search_by_name(self, manager, sample_subscribers):
        """Test wyszukiwania po nazwie."""
        # Arrange
        for sub in sample_subscribers:
            manager.add(sub["email"], sub["name"])
        
        # Act
        results = manager.search_by_name("John")
        
        # Assert
        assert len(results) == 1
        assert results[0]["name"] == "John Doe"
    
    def test_search_by_email(self, manager):
        """Test wyszukiwania po emailu."""
        # Arrange
        manager.add("john@example.com", "John")
        
        # Act
        result = manager.get_by_email("john@example.com")
        
        # Assert
        assert result is not None
        assert result["name"] == "John"
    
    # === REMOVE OPERATIONS ===
    def test_remove_subscriber_success(self, manager):
        """Test usunięcia subskrybenta."""
        # Arrange
        manager.add("user@example.com", "John")
        
        # Act
        result = manager.remove("user@example.com")
        
        # Assert
        assert result.success == True
        assert manager.count() == 0
    
    def test_remove_nonexistent_subscriber(self, manager):
        """Test usunięcia nieistniejącego."""
        # Act & Assert
        with pytest.raises(NotFoundError):
            manager.remove("nonexistent@example.com")
    
    # === BULK OPERATIONS ===
    def test_import_subscribers_bulk(self, manager, sample_subscribers):
        """Test importu wielu subskrybentów."""
        # Act
        result = manager.bulk_add(sample_subscribers)
        
        # Assert
        assert result.success == True
        assert manager.count() == 3
    
    def test_export_subscribers_csv(self, manager, sample_subscribers):
        """Test exportu do CSV."""
        # Arrange
        for sub in sample_subscribers:
            manager.add(sub["email"], sub["name"])
        
        # Act
        csv_content = manager.export_csv()
        
        # Assert
        assert "email" in csv_content.lower()
        assert "john@example.com" in csv_content
```

---

## Przykład 4: Flask Web Interface Tests

```python
# tests/test_web.py
import pytest
from flask import Flask
from mailer.web import create_app
from mailer.subscribers import SubscriberManager

@pytest.fixture
def app():
    """Flask app w trybie testowym."""
    app = create_app()
    app.config['TESTING'] = True
    return app

@pytest.fixture
def client(app):
    """Test client."""
    return app.test_client()

@pytest.fixture
def runner(app):
    """CLI runner dla komend."""
    return app.test_cli_runner()

class TestWebInterface:
    """Testy interfejsu web."""
    
    # === HOME PAGE ===
    def test_home_page_loads(self, client):
        """Test czy strona główna się ładuje."""
        response = client.get('/')
        assert response.status_code == 200
        assert b'Mailer' in response.data
    
    # === SUBSCRIBERS PAGE ===
    def test_subscribers_list_page(self, client):
        """Test strony listy subskrybentów."""
        response = client.get('/subscribers')
        assert response.status_code == 200
    
    # === ADD SUBSCRIBER FORM ===
    def test_add_subscriber_get_form(self, client):
        """Test GET formularza dodawania."""
        response = client.get('/subscribers/add')
        assert response.status_code == 200
        assert b'Email' in response.data
    
    def test_add_subscriber_post_success(self, client):
        """Test POST dodania subskrybenta."""
        response = client.post('/subscribers/add', data={
            'email': 'new@example.com',
            'name': 'New User'
        })
        assert response.status_code == 302  # Redirect
    
    def test_add_subscriber_invalid_email(self, client):
        """Test POST z nieprawidłowym emailem."""
        response = client.post('/subscribers/add', data={
            'email': 'invalid-email',
            'name': 'User'
        }, follow_redirects=True)
        assert response.status_code == 200
        assert b'Invalid email' in response.data
    
    # === REMOVE SUBSCRIBER ===
    def test_remove_subscriber(self, client):
        """Test usunięcia subskrybenta."""
        # Najpierw dodaj
        client.post('/subscribers/add', data={
            'email': 'user@example.com',
            'name': 'User'
        })
        
        # Potem usuń
        response = client.post('/subscribers/remove', data={
            'email': 'user@example.com'
        })
        assert response.status_code == 302
    
    # === ERROR HANDLING ===
    def test_404_nonexistent_page(self, client):
        """Test 404."""
        response = client.get('/nonexistent-page')
        assert response.status_code == 404
    
    def test_500_internal_error_handling(self, client):
        """Test obsługi 500."""
        # Simulate error by sending invalid request
        response = client.get('/api/invalid')
        assert response.status_code in [400, 404, 500]
```

---

## Jak Uruchomić Przykłady?

```bash
# Zainstaluj zależności
pip install -r requirements-dev.txt

# Uruchom wszystkie testy
pytest tests/

# Uruchom konkretny plik
pytest tests/test_validators.py -v

# Uruchom konkretny test
pytest tests/test_email_sender.py::TestEmailSender::test_send_single_email_success -v

# Z coverage
pytest tests/ --cov=mailer --cov-report=html

# Verbose + pokazuj printy
pytest tests/ -vvs
```
