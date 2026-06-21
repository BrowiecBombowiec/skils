"""
Email validation utilities.

Provides email format validation following RFC 5322 (simplified).
"""

import re
from typing import Optional
from dataclasses import dataclass


@dataclass
class ValidationResult:
    """Result of email validation."""

    is_valid: bool
    email: str
    error: Optional[str] = None
    suggestions: Optional[list] = None

    def __bool__(self) -> bool:
        """Allow result to be used in boolean context."""
        return self.is_valid


class EmailValidator:
    """Validates email addresses."""

    # Simplified RFC 5322 pattern
    PATTERN = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'

    # Length limits per RFC 5321
    MAX_LENGTH = 254
    MIN_LENGTH = 5

    @staticmethod
    def validate(email: Optional[str]) -> bool:
        """
        Validate email format.

        Args:
            email: Email address to validate

        Returns:
            True if valid, False otherwise

        Examples:
            >>> EmailValidator.validate("user@example.com")
            True
            >>> EmailValidator.validate("invalid")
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
        Normalize email (lowercase, trim).

        Args:
            email: Raw email address

        Returns:
            Normalized email address

        Examples:
            >>> EmailValidator.normalize("  USER@EXAMPLE.COM  ")
            'user@example.com'
        """
        return email.strip().lower()

    @staticmethod
    def validate_detailed(email: str) -> ValidationResult:
        """
        Validate and return detailed results.

        Args:
            email: Email address to validate

        Returns:
            ValidationResult with details and suggestions

        Examples:
            >>> result = EmailValidator.validate_detailed("user@example.com")
            >>> assert result.is_valid == True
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

        # Empty domain or missing TLD
        if not domain or '.' not in domain:
            return ValidationResult(
                is_valid=False,
                email=email,
                error="Invalid domain (missing . or TLD)"
            )

        # Length check
        if len(email) > EmailValidator.MAX_LENGTH:
            return ValidationResult(
                is_valid=False,
                email=email,
                error="Email exceeds maximum length"
            )

        # Valid
        return ValidationResult(
            is_valid=True,
            email=EmailValidator.normalize(email)
        )
