"""
Pytest configuration and shared fixtures.
"""

import pytest
from unittest.mock import Mock, patch
from mailer.web import create_app
from mailer.subscribers import SubscriberManager
from mailer.email_sender import EmailSender


@pytest.fixture
def app():
    """Flask app for testing."""
    app = create_app({'TESTING': True})
    return app


@pytest.fixture
def client(app):
    """Flask test client."""
    return app.test_client()


@pytest.fixture
def manager():
    """SubscriberManager with in-memory database."""
    return SubscriberManager(db_path=':memory:')


@pytest.fixture
def mock_smtp():
    """Mock SMTP client."""
    with patch('mailer.email_sender.smtplib.SMTP') as mock:
        instance = Mock()
        mock.return_value = instance
        yield instance


@pytest.fixture
def sender(mock_smtp):
    """EmailSender with mocked SMTP."""
    return EmailSender(smtp_client=mock_smtp)


@pytest.fixture
def sample_subscribers():
    """Sample subscriber data."""
    return [
        {"email": "john@example.com", "name": "John Doe"},
        {"email": "jane@example.com", "name": "Jane Smith"},
        {"email": "bob@example.com", "name": "Bob Johnson"},
    ]
