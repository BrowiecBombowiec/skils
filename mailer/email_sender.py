"""
Email sending functionality.

Provides EmailSender class for sending emails via SMTP.
"""

import smtplib
import logging
from typing import Optional, List, Union
from dataclasses import dataclass
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

from mailer.validators import EmailValidator
from mailer.exceptions import ValidationError, SMTPException

logger = logging.getLogger(__name__)


@dataclass
class SendResult:
    """Result of email send operation."""

    success: bool
    message_id: Optional[str] = None
    error: Optional[str] = None
    attempts: int = 1


class EmailSender:
    """Sends emails via SMTP."""

    def __init__(
        self,
        smtp_host: str = "localhost",
        smtp_port: int = 587,
        sender: str = "noreply@mailer.local",
        smtp_client=None,
        max_retries: int = 3
    ):
        """
        Initialize EmailSender.

        Args:
            smtp_host: SMTP server hostname
            smtp_port: SMTP server port
            sender: Default sender email address
            smtp_client: Mock SMTP client (for testing)
            max_retries: Maximum retry attempts
        """
        self.smtp_host = smtp_host
        self.smtp_port = smtp_port
        self.sender = sender
        self.smtp_client = smtp_client
        self.max_retries = max_retries

    def send(
        self,
        recipient: Union[str, List[str]],
        subject: str,
        body: str,
        html: Optional[str] = None,
        attachments: Optional[List[str]] = None
    ) -> SendResult:
        """
        Send email to recipient(s).

        Args:
            recipient: Email address or list of addresses
            subject: Email subject
            body: Plain text body
            html: HTML body (optional)
            attachments: List of file paths to attach

        Returns:
            SendResult with success status and details

        Examples:
            >>> sender = EmailSender()
            >>> result = sender.send(
            ...     "user@example.com",
            ...     "Hello",
            ...     "This is a test"
            ... )
            >>> assert result.success == True
        """
        # Normalize recipients
        if isinstance(recipient, str):
            recipients = [recipient]
        else:
            recipients = recipient

        # Validate recipients
        for email in recipients:
            if not EmailValidator.validate(email):
                return SendResult(
                    success=False,
                    error=f"Invalid email: {email}"
                )

        # Normalize sender
        sender = EmailValidator.normalize(self.sender)

        # Create message
        msg = self._create_message(
            sender,
            recipients,
            subject,
            body,
            html
        )

        # Send with retries
        return self._send_with_retry(sender, recipients, msg)

    def _create_message(
        self,
        sender: str,
        recipients: List[str],
        subject: str,
        body: str,
        html: Optional[str] = None
    ) -> MIMEMultipart:
        """Create MIME message."""
        msg = MIMEMultipart('alternative')
        msg['Subject'] = subject
        msg['From'] = sender
        msg['To'] = ', '.join(recipients)

        # Plain text part
        text_part = MIMEText(body, 'plain')
        msg.attach(text_part)

        # HTML part (if provided)
        if html:
            html_part = MIMEText(html, 'html')
            msg.attach(html_part)

        return msg

    def _send_with_retry(
        self,
        sender: str,
        recipients: List[str],
        msg: MIMEMultipart
    ) -> SendResult:
        """Send message with retry logic."""
        for attempt in range(1, self.max_retries + 1):
            try:
                if self.smtp_client:
                    # Use provided client (for testing)
                    self.smtp_client.sendmail(sender, recipients, msg.as_string())
                else:
                    # Real SMTP send
                    with smtplib.SMTP(self.smtp_host, self.smtp_port) as server:
                        server.starttls()
                        server.sendmail(sender, recipients, msg.as_string())

                message_id = msg.get('Message-ID', msg.as_string()[:20])
                logger.info(f"Email sent successfully to {recipients}")
                return SendResult(
                    success=True,
                    message_id=message_id,
                    attempts=attempt
                )

            except smtplib.SMTPException as e:
                error_msg = f"SMTP error (attempt {attempt}/{self.max_retries}): {str(e)}"
                logger.warning(error_msg)

                if attempt == self.max_retries:
                    return SendResult(
                        success=False,
                        error=str(e),
                        attempts=attempt
                    )

            except Exception as e:
                error_msg = f"Unexpected error (attempt {attempt}/{self.max_retries}): {str(e)}"
                logger.error(error_msg)

                if attempt == self.max_retries:
                    return SendResult(
                        success=False,
                        error=str(e),
                        attempts=attempt
                    )

        return SendResult(
            success=False,
            error="Failed after max retries",
            attempts=self.max_retries
        )
