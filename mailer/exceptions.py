"""
Custom exceptions for Mailer package.
"""


class MailerException(Exception):
    """Base exception for all Mailer errors."""

    pass


class ValidationError(MailerException):
    """Raised when data validation fails."""

    pass


class SMTPException(MailerException):
    """Raised when SMTP operation fails."""

    pass


class DuplicateSubscriberError(MailerException):
    """Raised when trying to add duplicate subscriber."""

    pass


class NotFoundError(MailerException):
    """Raised when resource is not found."""

    pass
