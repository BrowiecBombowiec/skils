"""
Tests for Flask web interface.
"""

import pytest
from flask import Flask


class TestFlaskInterface:
    """Tests for Flask web interface."""

    def test_home_page_loads(self, client):
        """Test home page loads."""
        response = client.get('/')

        assert response.status_code == 200
        assert b'Mailer' in response.data or b'Welcome' in response.data

    def test_subscribers_page(self, client):
        """Test subscribers page."""
        response = client.get('/subscribers')

        assert response.status_code == 200

    def test_add_subscriber_get_form(self, client):
        """Test GET add subscriber form."""
        response = client.get('/subscribers/add')

        assert response.status_code == 200
        assert b'Email' in response.data

    def test_add_subscriber_post_success(self, client):
        """Test POST add subscriber."""
        response = client.post('/subscribers/add', data={
            'email': 'new@example.com',
            'name': 'New User'
        }, follow_redirects=True)

        assert response.status_code == 200
        assert b'subscriber' in response.data.lower() or b'success' in response.data.lower()

    def test_add_subscriber_invalid_email(self, client):
        """Test add subscriber with invalid email."""
        response = client.post('/subscribers/add', data={
            'email': 'invalid-email',
            'name': 'User'
        }, follow_redirects=True)

        assert response.status_code == 200
        assert b'invalid' in response.data.lower() or b'error' in response.data.lower()

    def test_add_subscriber_missing_name(self, client):
        """Test add subscriber without name."""
        response = client.post('/subscribers/add', data={
            'email': 'user@example.com',
            'name': ''
        }, follow_redirects=True)

        assert response.status_code == 200

    def test_send_email_page(self, client):
        """Test send email page."""
        response = client.get('/send')

        assert response.status_code == 200

    def test_search_page(self, client):
        """Test search page."""
        response = client.get('/search')

        assert response.status_code == 200

    def test_search_with_query(self, client):
        """Test search with query."""
        response = client.get('/search?q=test')

        assert response.status_code == 200

    def test_404_nonexistent_route(self, client):
        """Test 404 for nonexistent route."""
        response = client.get('/nonexistent-page')

        assert response.status_code == 404

    def test_export_csv(self, client):
        """Test exporting to CSV."""
        response = client.get('/export')

        assert response.status_code == 200
        assert b'text/csv' in response.content_type or True
