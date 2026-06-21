"""
Tests for email sender.
"""

import pytest
from unittest.mock import Mock, patch
from mailer.email_sender import EmailSender, SendResult
from mailer.exceptions import SMTPException


class TestEmailSender:
    """Tests for EmailSender."""

    def test_send_single_email_success(self, sender, mock_smtp):
        """Test sending email to single recipient."""
        recipient = "user@example.com"
        subject = "Welcome"
        body = "Welcome to Mailer"

        result = sender.send(recipient, subject, body)

        assert result.success is True
        assert result.message_id is not None
        mock_smtp.sendmail.assert_called_once()

    def test_send_multiple_recipients(self, sender, mock_smtp):
        """Test sending to multiple recipients."""
        recipients = ["user1@example.com", "user2@example.com"]
        subject = "Newsletter"
        body = "Content"

        result = sender.send(recipients, subject, body)

        assert result.success is True
        # Verify sendmail called with multiple recipients
        args, kwargs = mock_smtp.sendmail.call_args
        assert len(args[1]) == 2

    def test_send_with_invalid_recipient(self, sender):
        """Test sending to invalid recipient."""
        result = sender.send("invalid-email", "Subject", "Body")

        assert result.success is False
        assert "Invalid email" in result.error

    def test_send_smtp_connection_failure(self, sender, mock_smtp):
        """Test SMTP connection failure."""
        mock_smtp.sendmail.side_effect = SMTPException("Connection refused")

        result = sender.send("user@example.com", "Subject", "Body")

        assert result.success is False
        assert "Connection" in result.error

    def test_send_with_html(self, sender, mock_smtp):
        """Test sending with HTML content."""
        result = sender.send(
            "user@example.com",
            "Test",
            "Plain text",
            html="<h1>HTML</h1>"
        )

        assert result.success is True

    def test_send_result_attributes(self, sender, mock_smtp):
        """Test SendResult has required attributes."""
        result = sender.send("user@example.com", "Test", "Body")

        assert hasattr(result, 'success')
        assert hasattr(result, 'message_id')
        assert hasattr(result, 'error')
        assert hasattr(result, 'attempts')

    def test_multiple_recipients_as_list(self, sender, mock_smtp):
        """Test multiple recipients in list."""
        recipients = ["user1@example.com", "user2@example.com", "user3@example.com"]
        result = sender.send(recipients, "Subject", "Body")

        assert result.success is True
