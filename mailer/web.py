"""
Flask web application for Mailer.

Provides web interface for managing subscribers and sending emails.
"""

from flask import Flask, render_template, request, redirect, url_for, flash
import logging

from mailer.validators import EmailValidator
from mailer.email_sender import EmailSender
from mailer.subscribers import SubscriberManager
from mailer.exceptions import DuplicateSubscriberError, NotFoundError

logger = logging.getLogger(__name__)


def create_app(config=None):
    """
    Create and configure Flask application.

    Args:
        config: Optional configuration dictionary

    Returns:
        Flask app instance
    """
    app = Flask(__name__)
    app.secret_key = 'mailer-secret-key-change-in-production'

    # Configuration
    if config:
        app.config.update(config)

    # Initialize managers
    manager = SubscriberManager()
    sender = EmailSender()

    # ============ ROUTES ============

    @app.route('/')
    def index():
        """Home page."""
        subscriber_count = manager.count()
        return render_template('index.html', subscriber_count=subscriber_count)

    @app.route('/subscribers')
    def subscribers_list():
        """List all subscribers."""
        subscribers = manager.list_all()
        return render_template('subscribers.html', subscribers=subscribers)

    @app.route('/subscribers/add', methods=['GET', 'POST'])
    def add_subscriber():
        """Add new subscriber."""
        if request.method == 'POST':
            email = request.form.get('email', '').strip()
            name = request.form.get('name', '').strip()

            # Validate
            if not email or not name:
                flash('Email and name are required', 'error')
                return redirect(url_for('add_subscriber'))

            if not EmailValidator.validate(email):
                flash(f'Invalid email: {email}', 'error')
                return redirect(url_for('add_subscriber'))

            # Add subscriber
            try:
                result = manager.add(email, name)
                if result.success:
                    flash(f'Subscriber added: {email}', 'success')
                    return redirect(url_for('subscribers_list'))
                else:
                    flash(f'Error: {result.message}', 'error')
            except DuplicateSubscriberError:
                flash(f'Email already subscribed: {email}', 'error')

        return render_template('add_subscriber.html')

    @app.route('/subscribers/remove/<email>', methods=['POST'])
    def remove_subscriber(email: str):
        """Remove subscriber."""
        try:
            result = manager.remove(email)
            if result.success:
                flash(f'Subscriber removed: {email}', 'success')
            else:
                flash(f'Error: {result.message}', 'error')
        except NotFoundError:
            flash(f'Subscriber not found: {email}', 'error')

        return redirect(url_for('subscribers_list'))

    @app.route('/send', methods=['GET', 'POST'])
    def send_email():
        """Send email to subscribers."""
        if request.method == 'POST':
            subject = request.form.get('subject', '').strip()
            body = request.form.get('body', '').strip()
            recipients = request.form.get('recipients', 'all').strip()

            # Validate
            if not subject or not body:
                flash('Subject and body are required', 'error')
                return redirect(url_for('send_email'))

            # Get recipient list
            if recipients == 'all':
                subscriber_list = manager.list_all()
                emails = [sub['email'] for sub in subscriber_list]
            else:
                emails = [recipients]

            if not emails:
                flash('No recipients found', 'error')
                return redirect(url_for('send_email'))

            # Send emails
            for email in emails:
                result = sender.send(email, subject, body)
                if result.success:
                    logger.info(f"Email sent to {email}")
                else:
                    logger.error(f"Failed to send to {email}: {result.error}")

            flash(f'Sent to {len(emails)} recipient(s)', 'success')
            return redirect(url_for('send_email'))

        subscribers = manager.list_all()
        return render_template('send_email.html', subscribers=subscribers)

    @app.route('/search')
    def search():
        """Search subscribers."""
        query = request.args.get('q', '').strip()

        if query:
            results = manager.search_by_name(query)
        else:
            results = []

        return render_template('search.html', results=results, query=query)

    @app.route('/export')
    def export():
        """Export subscribers as CSV."""
        csv_content = manager.export_csv()
        return (
            csv_content,
            200,
            {
                'Content-Disposition': 'attachment; filename=subscribers.csv',
                'Content-Type': 'text/csv'
            }
        )

    # ============ ERROR HANDLERS ============

    @app.errorhandler(404)
    def not_found(error):
        """Handle 404 errors."""
        return render_template('404.html'), 404

    @app.errorhandler(500)
    def internal_error(error):
        """Handle 500 errors."""
        logger.error(f"Internal error: {error}")
        return render_template('500.html'), 500

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
