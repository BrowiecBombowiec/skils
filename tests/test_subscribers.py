"""
Tests for subscriber manager.
"""

import pytest
from mailer.subscribers import SubscriberManager
from mailer.exceptions import DuplicateSubscriberError, NotFoundError


class TestSubscriberManager:
    """Tests for SubscriberManager."""

    def test_add_subscriber_success(self, manager):
        """Test adding subscriber."""
        result = manager.add("user@example.com", "John Doe")

        assert result.success is True
        assert manager.count() == 1

    def test_add_duplicate_subscriber_raises_error(self, manager):
        """Test adding duplicate subscriber raises error."""
        manager.add("user@example.com", "John")

        with pytest.raises(DuplicateSubscriberError):
            manager.add("user@example.com", "John")

    def test_add_invalid_email(self, manager):
        """Test adding subscriber with invalid email."""
        result = manager.add("invalid-email", "John")

        assert result.success is False

    def test_list_all_subscribers(self, manager, sample_subscribers):
        """Test listing all subscribers."""
        for sub in sample_subscribers:
            manager.add(sub["email"], sub["name"])

        result = manager.list_all()

        assert len(result) == 3

    def test_search_by_name(self, manager, sample_subscribers):
        """Test searching by name."""
        for sub in sample_subscribers:
            manager.add(sub["email"], sub["name"])

        results = manager.search_by_name("John")

        assert len(results) == 1
        assert results[0]["name"] == "John Doe"

    def test_get_by_email(self, manager):
        """Test getting subscriber by email."""
        manager.add("john@example.com", "John")

        result = manager.get_by_email("john@example.com")

        assert result is not None
        assert result["name"] == "John"

    def test_remove_subscriber_success(self, manager):
        """Test removing subscriber."""
        manager.add("user@example.com", "John")

        result = manager.remove("user@example.com")

        assert result.success is True
        assert manager.count() == 0

    def test_remove_nonexistent_subscriber(self, manager):
        """Test removing nonexistent subscriber."""
        with pytest.raises(NotFoundError):
            manager.remove("nonexistent@example.com")

    def test_bulk_add_subscribers(self, manager, sample_subscribers):
        """Test bulk adding subscribers."""
        result = manager.bulk_add(sample_subscribers)

        assert result.success is True
        assert manager.count() == 3

    def test_export_csv(self, manager):
        """Test exporting to CSV."""
        manager.add("john@example.com", "John Doe")
        manager.add("jane@example.com", "Jane Smith")

        csv_content = manager.export_csv()

        assert "email,name,status" in csv_content
        assert "john@example.com" in csv_content
        assert "jane@example.com" in csv_content

    def test_subscriber_count(self, manager):
        """Test counting subscribers."""
        assert manager.count() == 0

        manager.add("user1@example.com", "User 1")
        assert manager.count() == 1

        manager.add("user2@example.com", "User 2")
        assert manager.count() == 2
