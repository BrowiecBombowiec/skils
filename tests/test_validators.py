"""
Tests for email validators.
"""

import pytest
from mailer.validators import EmailValidator, ValidationResult


class TestEmailValidator:
    """Tests for EmailValidator."""

    @pytest.mark.parametrize("email", [
        "simple@example.com",
        "user+tag@example.co.uk",
        "first.last@subdomain.example.com",
        "user_123@company-name.org",
        "numbers123@numbers456.io",
    ])
    def test_accept_valid_emails(self, email):
        """Test that valid emails are accepted."""
        result = EmailValidator.validate(email)
        assert result is True, f"Expected {email} to be valid"

    @pytest.mark.parametrize("email,reason", [
        ("invalid@", "Missing domain"),
        ("@example.com", "Missing local part"),
        ("user@.com", "Domain without name"),
        ("user", "No @ symbol"),
        ("user @example.com", "Space in email"),
        ("user@domain", "Missing TLD"),
        ("user@@example.com", "Double @"),
        ("", "Empty string"),
        (None, "None value"),
    ])
    def test_reject_invalid_emails(self, email, reason):
        """Test that invalid emails are rejected."""
        result = EmailValidator.validate(email)
        assert result is False, f"{reason}: {email} should be invalid"

    def test_email_with_whitespace_trimmed(self):
        """Test that whitespace is trimmed."""
        assert EmailValidator.validate("  user@example.com") is True
        assert EmailValidator.validate("user@example.com  ") is True
        assert EmailValidator.validate("  user@example.com  ") is True

    def test_very_long_email_rejected(self):
        """Test that emails exceeding max length are rejected."""
        long_email = "a" * 200 + "@example.com"
        result = EmailValidator.validate(long_email)
        assert result is False

    def test_special_characters_in_local_part(self):
        """Test special characters in local part."""
        valid_emails = [
            "user+newsletter@example.com",
            "user.name@example.com",
            "user_name@example.com",
            "user-name@example.com",
        ]
        for email in valid_emails:
            assert EmailValidator.validate(email) is True

    def test_multiple_dots_in_domain(self):
        """Test multiple dots in domain."""
        email = "user@mail.company.co.uk"
        result = EmailValidator.validate(email)
        assert result is True

    def test_email_normalization(self):
        """Test email normalization."""
        normalized = EmailValidator.normalize("  User@EXAMPLE.COM  ")
        assert normalized == "user@example.com"

    def test_detailed_validation_valid(self):
        """Test detailed validation for valid email."""
        result = EmailValidator.validate_detailed("user@example.com")
        assert result.is_valid is True
        assert result.error is None

    def test_detailed_validation_invalid(self):
        """Test detailed validation for invalid email."""
        result = EmailValidator.validate_detailed("invalid")
        assert result.is_valid is False
        assert result.error is not None

    def test_detailed_validation_missing_at(self):
        """Test detailed validation missing @ symbol."""
        result = EmailValidator.validate_detailed("invalid")
        assert result.is_valid is False
        assert "Missing @" in result.error or "@" in str(result)
