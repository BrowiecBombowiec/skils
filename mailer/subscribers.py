"""
Subscriber management.

Manages email subscriber database and operations.
"""

import logging
from typing import List, Optional, Dict, Any
from dataclasses import dataclass
import json
from pathlib import Path

from mailer.validators import EmailValidator
from mailer.exceptions import DuplicateSubscriberError, NotFoundError, ValidationError
import re

logger = logging.getLogger(__name__)


@dataclass
class Subscriber:
    """Represents a subscriber."""

    email: str
    name: str
    status: str = "active"  # active, unsubscribed, bounced

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary."""
        return {
            'email': self.email,
            'name': self.name,
            'status': self.status
        }


@dataclass
class Result:
    """Operation result."""

    success: bool
    message: Optional[str] = None
    data: Optional[Any] = None


class SubscriberManager:
    """Manages subscriber database."""

    def __init__(self, db_path: Optional[str] = None):
        """
        Initialize SubscriberManager.

        Args:
            db_path: Path to JSON database file
        """
        self.db_path = db_path or "subscribers.json"
        self.subscribers: Dict[str, Subscriber] = {}
        self._load_from_file()

    def add(self, email: str, name: str) -> Result:
        """
        Add subscriber.

        Args:
            email: Email address
            name: Subscriber name

        Returns:
            Result with success status

        Raises:
            DuplicateSubscriberError: If email already exists
            ValidationError: If email is invalid

        Examples:
            >>> manager = SubscriberManager()
            >>> result = manager.add("user@example.com", "John")
            >>> assert result.success == True
        """
        # Validate email
        if not EmailValidator.validate(email):
            return Result(
                success=False,
                message=f"Invalid email: {email}"
            )

        email = EmailValidator.normalize(email)

        # Check duplicate
        if email in self.subscribers:
            raise DuplicateSubscriberError(f"Email already exists: {email}")

        # Add subscriber
        self.subscribers[email] = Subscriber(email=email, name=name)
        self._save_to_file()

        logger.info(f"Added subscriber: {email}")
        return Result(
            success=True,
            message=f"Subscriber added: {email}",
            data=self.subscribers[email].to_dict()
        )

    def remove(self, email: str) -> Result:
        """
        Remove subscriber.

        Args:
            email: Email address

        Returns:
            Result with success status

        Raises:
            NotFoundError: If email not found
        """
        email = EmailValidator.normalize(email)

        if email not in self.subscribers:
            raise NotFoundError(f"Subscriber not found: {email}")

        del self.subscribers[email]
        self._save_to_file()

        logger.info(f"Removed subscriber: {email}")
        return Result(
            success=True,
            message=f"Subscriber removed: {email}"
        )

    def get_by_email(self, email: str) -> Optional[Dict[str, Any]]:
        """
        Get subscriber by email.

        Args:
            email: Email address

        Returns:
            Subscriber data or None
        """
        email = EmailValidator.normalize(email)
        subscriber = self.subscribers.get(email)
        return subscriber.to_dict() if subscriber else None

    def list_all(self) -> List[Dict[str, Any]]:
        """
        Get all subscribers.

        Returns:
            List of subscriber dictionaries
        """
        return [sub.to_dict() for sub in self.subscribers.values()]

    def count(self) -> int:
        """Get total number of subscribers."""
        return len(self.subscribers)

    def search_by_name(self, query: str) -> List[Dict[str, Any]]:
        """
        Search subscribers by name.

        Args:
            query: Name search query

        Returns:
            List of matching subscribers
        """
        # Match on tokenized name parts to avoid partial matches
        if not query:
            return []
        q = query.strip().lower()
        results = []
        for sub in self.subscribers.values():
            # split into word tokens (letters/numbers/underscore)
            tokens = re.findall(r"\\w+", sub.name.lower())
            if any(tok == q for tok in tokens):
                results.append(sub.to_dict())
        return results

    def bulk_add(self, subscribers_data: List[Dict[str, str]]) -> Result:
        """
        Add multiple subscribers.

        Args:
            subscribers_data: List of dicts with 'email' and 'name'

        Returns:
            Result with success status and count
        """
        added = 0
        errors = []

        for item in subscribers_data:
            email = item.get('email', '')
            name = item.get('name', '')

            try:
                self.add(email, name)
                added += 1
            except (DuplicateSubscriberError, ValidationError) as e:
                errors.append(f"{email}: {str(e)}")

        self._save_to_file()

        return Result(
            success=len(errors) == 0,
            message=f"Added {added}/{len(subscribers_data)} subscribers",
            data={'added': added, 'errors': errors}
        )

    def export_csv(self) -> str:
        """
        Export subscribers as CSV.

        Returns:
            CSV string
        """
        lines = ["email,name,status"]
        for sub in self.subscribers.values():
            lines.append(f"{sub.email},{sub.name},{sub.status}")
        return '\n'.join(lines)

    def _save_to_file(self) -> None:
        """Save subscribers to JSON file."""
        if self.db_path != ':memory:':
            data = {email: sub.to_dict() for email, sub in self.subscribers.items()}
            try:
                Path(self.db_path).write_text(json.dumps(data, indent=2))
            except Exception as e:
                logger.error(f"Failed to save to file: {e}")

    def _load_from_file(self) -> None:
        """Load subscribers from JSON file."""
        if self.db_path != ':memory:':
            try:
                if Path(self.db_path).exists():
                    data = json.loads(Path(self.db_path).read_text())
                    for email, sub_data in data.items():
                        self.subscribers[email] = Subscriber(
                            email=sub_data['email'],
                            name=sub_data['name'],
                            status=sub_data.get('status', 'active')
                        )
            except Exception as e:
                logger.warning(f"Failed to load from file: {e}")
