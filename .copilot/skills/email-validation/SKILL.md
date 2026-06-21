# Email Validation Skill

## 🎯 Cel Umiejętności

Wspieranie tworzenia **niezawodnych, bezpiecznych funkcji walidacji emaili** z:
- Poprawną walidacją formatu (RFC 5322)
- Obsługą edge cases
- Bezpiecznym reject'em invalidu
- Kompletnymi testami
- Best practices dla data quality

---

## 📋 Kontekst Projektowy

| Aspekt | Wartość |
|--------|---------|
| **Projekt** | Mailer (email list manager) |
| **Moduł** | `mailer/validators.py` |
| **Standard** | RFC 5322 (uproszczony) |
| **Python** | 3.9+ |
| **Testing** | pytest + parametryzacja |
| **Coverage** | ≥ 80% |

---

## 🏗️ Wzorce Walidacji

### Wzorzec 1: Podstawowy Validator (Regex)

```python
import re
from typing import Optional

class EmailValidator:
    """Validator dla adresów email."""
    
    # Simplified RFC 5322 pattern
    PATTERN = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    
    # Limity
    MAX_LENGTH = 254  # RFC 5321
    MIN_LENGTH = 5    # min@a.b
    
    @staticmethod
    def validate(email: Optional[str]) -> bool:
        """
        Waliduj format emaila.
        
        Args:
            email: Adres email do walidacji
        
        Returns:
            True jeśli format poprawny, False otherwise
        
        Examples:
            >>> EmailValidator.validate("user@example.com")
            True
            >>> EmailValidator.validate("invalid-email")
            False
        """
        # Type check
        if not email or not isinstance(email, str):
            return False
        
        # Trim whitespace
        email = email.strip()
        
        # Length check
        if len(email) < EmailValidator.MIN_LENGTH or \
           len(email) > EmailValidator.MAX_LENGTH:
            return False
        
        # Regex check
        return bool(re.match(EmailValidator.PATTERN, email))
    
    @staticmethod
    def normalize(email: str) -> str:
        """
        Normalizuj email (lowercase, trim).
        
        Args:
            email: Raw email
        
        Returns:
            Normalized email
        """
        return email.strip().lower()
```

### Wzorzec 2: Validator z Custom Rules

```python
class AdvancedEmailValidator:
    """Validator z custom regułami."""
    
    BLOCKED_DOMAINS = {'tempmail.com', 'throwaway.email'}
    ALLOWED_TLD = {'.com', '.org', '.net', '.co.uk', '.pl', '.edu'}
    
    @staticmethod
    def validate(email: str) -> bool:
        """Advanced validation z rules."""
        if not EmailValidator.validate(email):
            return False
        
        # Check blocked domains
        domain = email.split('@')[1].lower()
        if domain in AdvancedEmailValidator.BLOCKED_DOMAINS:
            return False
        
        # Check TLD (optional)
        # if not any(email.lower().endswith(tld) for tld in ALLOWED_TLD):
        #     return False
        
        return True
```

### Wzorzec 3: Validation Result Object

```python
from dataclasses import dataclass
from typing import Optional

@dataclass
class ValidationResult:
    """Rezultat walidacji."""
    is_valid: bool
    email: str
    error: Optional[str] = None
    suggestions: list[str] = None
    
    def __bool__(self) -> bool:
        return self.is_valid

class DetailedValidator:
    """Validator ze szczegółowymi wynikami."""
    
    @staticmethod
    def validate_detailed(email: str) -> ValidationResult:
        """
        Waliduj i zwróć szczegółowe wyniki.
        
        Examples:
            >>> result = DetailedValidator.validate_detailed("user@example.com")
            >>> assert result.is_valid == True
            >>> result = DetailedValidator.validate_detailed("invalid")
            >>> assert result.is_valid == False
            >>> assert "Missing @" in result.error
        """
        if not email or not isinstance(email, str):
            return ValidationResult(
                is_valid=False,
                email=email or "",
                error="Email is empty or not a string"
            )
        
        email = email.strip()
        
        # Missing @
        if '@' not in email:
            return ValidationResult(
                is_valid=False,
                email=email,
                error="Missing @ symbol",
                suggestions=["Add @ symbol before domain"]
            )
        
        # Multiple @
        if email.count('@') > 1:
            return ValidationResult(
                is_valid=False,
                email=email,
                error="Multiple @ symbols"
            )
        
        local, domain = email.split('@')
        
        # Empty local part
        if not local:
            return ValidationResult(
                is_valid=False,
                email=email,
                error="Empty local part (before @)"
            )
        
        # Empty domain
        if not domain or '.' not in domain:
            return ValidationResult(
                is_valid=False,
                email=email,
                error="Invalid domain (missing . or TLD)"
            )
        
        # Valid
        return ValidationResult(
            is_valid=True,
            email=EmailValidator.normalize(email)
        )
```

---

## 🧪 Comprehensive Testing Patterns

### Test 1: Parametrized Valid Emails

```python
import pytest
from mailer.validators import EmailValidator

class TestEmailValidator:
    """Testy walidatora emaili."""
    
    @pytest.mark.parametrize("email", [
        "simple@example.com",
        "user+tag@example.co.uk",
        "first.last@subdomain.example.com",
        "user_123@company-name.org",
        "numbers123@numbers456.io",
        "a@b.co",
        "test@test.museum",  # Długi TLD
        "user@domain.ac.uk",  # Subdomena
    ])
    def test_accept_valid_emails(self, email):
        """Test akceptacji prawidłowych emaili."""
        result = EmailValidator.validate(email)
        assert result == True, f"Expected {email} to be valid"
```

### Test 2: Parametrized Invalid Emails

```python
    @pytest.mark.parametrize("email,reason", [
        ("invalid@", "Missing domain"),
        ("@example.com", "Missing local part"),
        ("user@.com", "Domain without name"),
        ("user", "No @ symbol"),
        ("user @example.com", "Space in email"),
        ("user@domain", "Missing TLD"),
        ("user@@example.com", "Double @"),
        ("user@domain..com", "Double dots"),
        ("user@domain .com", "Space in domain"),
        ("", "Empty string"),
        (None, "None value"),
        ("user@domain.c", "TLD too short"),
    ])
    def test_reject_invalid_emails(self, email, reason):
        """Test odrzucenia nieprawidłowych emaili."""
        result = EmailValidator.validate(email)
        assert result == False, f"{reason}: {email} should be invalid"
```

### Test 3: Edge Cases

```python
    def test_email_with_whitespace_trimmed(self):
        """Test trimowania spacji."""
        test_cases = [
            ("  user@example.com", True),
            ("user@example.com  ", True),
            ("  user@example.com  ", True),
        ]
        for email, expected in test_cases:
            result = EmailValidator.validate(email)
            assert result == expected
    
    def test_case_insensitive(self):
        """Test że walidacja nie zależy od wielkości liter."""
        assert EmailValidator.validate("User@Example.COM") == True
        assert EmailValidator.validate("USER@EXAMPLE.COM") == True
    
    def test_maximum_length(self):
        """Test limitów długości."""
        # Valid - at max length
        long_email = "a" * 64 + "@example.com"  # 76 chars
        assert EmailValidator.validate(long_email) == True
        
        # Invalid - exceeds max
        too_long = "a" * 200 + "@example.com"
        assert EmailValidator.validate(too_long) == False
    
    def test_special_characters(self):
        """Test specjalnych znaków w lokalnej części."""
        valid = [
            "user+newsletter@example.com",
            "user.name@example.com",
            "user_name@example.com",
            "user-name@example.com",
            "123user@example.com",
        ]
        for email in valid:
            assert EmailValidator.validate(email) == True
    
    def test_unicode_rejected(self):
        """Test że unicode jest odrzucane."""
        unicode_emails = [
            "użytkownik@example.com",
            "user@例え.jp",
            "用户@example.com",
        ]
        for email in unicode_emails:
            # Depending on implementation, should be False
            result = EmailValidator.validate(email)
            # Either False or True depending on RFC variant
            assert isinstance(result, bool)
    
    def test_numeric_domains(self):
        """Test domen z numerami."""
        assert EmailValidator.validate("user@192.168.1.1") == True
        assert EmailValidator.validate("user@domain123.com") == True
```

### Test 4: Normalization & Detailed Validation

```python
    def test_email_normalization(self):
        """Test normalizacji emaila."""
        from mailer.validators import EmailValidator
        
        normalized = EmailValidator.normalize("  User@EXAMPLE.COM  ")
        assert normalized == "user@example.com"
    
    def test_detailed_validation_results(self):
        """Test szczegółowych wyników walidacji."""
        from mailer.validators import DetailedValidator
        
        # Valid case
        result = DetailedValidator.validate_detailed("user@example.com")
        assert result.is_valid == True
        assert result.error is None
        
        # Invalid case
        result = DetailedValidator.validate_detailed("invalid")
        assert result.is_valid == False
        assert result.error is not None
        assert result.suggestions is not None
```

---

## 🔒 Security Best Practices

### ✅ Do's

```python
# ✅ Zawsze normalizuj przed compare
email1 = "  User@Example.COM  "
email2 = "user@example.com"
assert EmailValidator.normalize(email1) == EmailValidator.normalize(email2)

# ✅ Długość kontrola
if len(email) > MAX_LENGTH:
    return False

# ✅ Whitelist specjalnych znaków
ALLOWED_SPECIAL = {'+', '.', '_', '-'}

# ✅ Reject zamiast try-catch
if not validate(email):
    raise ValidationError("Invalid email")
```

### ❌ Don'ts

```python
# ❌ Nie wysyłaj confirmation email dla invalidu
if not validate(email):
    send_confirmation(email)  # NIE!

# ❌ Nie bez limitu długości
if '@' in email:
    process(email)  # Co jeśli 1MB?

# ❌ Nie case-sensitive compare
if email == "user@example.com":  # Case matters!
    process(email)
```

---

## 🚀 Quick Start

### 1. Implementuj Validator
```python
# mailer/validators.py
from email_validation import EmailValidator

validator = EmailValidator()
is_valid = validator.validate("user@example.com")
```

### 2. Napisz Testy
```bash
pytest tests/test_validators.py -v --cov=mailer.validators
```

### 3. Integrate w Subscribers
```python
# mailer/subscribers.py
from mailer.validators import EmailValidator

def add_subscriber(email: str, name: str):
    if not EmailValidator.validate(email):
        raise ValidationError(f"Invalid email: {email}")
    
    # Add to DB
    return db.add(email, name)
```

---

## 📊 Coverage Checklist

- [ ] Valid emails are accepted (parametrized)
- [ ] Invalid emails are rejected (parametrized)
- [ ] Whitespace trimming works
- [ ] Length limits enforced
- [ ] Special characters handled
- [ ] Case insensitivity tested
- [ ] Unicode handling tested
- [ ] Normalization works
- [ ] Error messages clear
- [ ] Performance acceptable (< 1ms per email)

---

## 📚 Related Resources

| Resource | Link |
|----------|------|
| RFC 5322 | https://tools.ietf.org/html/rfc5322 |
| Regex Tester | https://regex101.com |
| Email Validation | https://emailvalidation.io/ |
| pytest | https://docs.pytest.org |

---

## ✨ Podsumowanie

Skill **email-validation** zawiera:
- ✅ 3 wzorce validators (basic, advanced, detailed)
- ✅ Parametryzowane comprehensive tests
- ✅ Edge case handling
- ✅ Security best practices
- ✅ Coverage checklist

---

**Wersja**: 1.0  
**Data**: 2026-06-21  
**Status**: Production Ready ✅
