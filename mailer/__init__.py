"""
Mailer - Email Management System

A Python package for managing email subscribers and sending batch emails.
"""

__version__ = "1.0.0"
__author__ = "GitHub Copilot"

from mailer.validators import EmailValidator
from mailer.email_sender import EmailSender
from mailer.subscribers import SubscriberManager
from mailer.exceptions import (
    ValidationError,
    SMTPException,
    DuplicateSubscriberError,
    NotFoundError
)

__all__ = [
    'EmailValidator',
    'EmailSender',
    'SubscriberManager',
    'ValidationError',
    'SMTPException',
    'DuplicateSubscriberError',
    'NotFoundError'
]
