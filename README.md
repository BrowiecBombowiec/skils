# Mailer - Email List Management System

Python Flask application for managing email subscribers and sending batch emails.

## Features

- ✅ Email validation (RFC 5322)
- ✅ Subscriber management (add, remove, list, search)
- ✅ Email sending with retry logic
- ✅ Flask web interface
- ✅ CSV export
- ✅ 80%+ test coverage

## Quick Start

### 1. Install Dependencies

```bash
python3.9 -m venv venv
source venv/bin/activate  # Linux/Mac
# or
venv\Scripts\activate  # Windows

pip install -r requirements.txt
pip install -r requirements-dev.txt
```

### 2. Run Tests

```bash
# All tests
pytest tests/

# With coverage report
pytest tests/ --cov=mailer --cov-report=html

# Specific test
pytest tests/test_validators.py -v
```

### 3. Run Flask App

```bash
python -m flask --app mailer.web run
```

Visit: http://localhost:5000

### 4. Code Quality

```bash
# Format code
black mailer/ tests/

# Lint code
flake8 mailer/ tests/

# Check coverage
open htmlcov/index.html
```

## Project Structure

```
mailer/
├── __init__.py              # Package init
├── exceptions.py            # Custom exceptions
├── validators.py            # Email validation
├── email_sender.py          # SMTP email sending
├── subscribers.py           # Subscriber management
├── web.py                   # Flask application
└── templates/               # HTML templates
    ├── base.html
    ├── index.html
    ├── subscribers.html
    ├── add_subscriber.html
    ├── send_email.html
    ├── search.html
    ├── 404.html
    └── 500.html

tests/
├── conftest.py              # Shared fixtures
├── test_validators.py       # Validator tests
├── test_email_sender.py     # Sender tests
├── test_subscribers.py      # Subscriber tests
└── test_web.py              # Web interface tests
```

## API Usage

### Email Validation

```python
from mailer.validators import EmailValidator

# Simple validation
is_valid = EmailValidator.validate("user@example.com")

# Detailed validation
result = EmailValidator.validate_detailed("user@example.com")
if result.is_valid:
    print(f"Email: {result.email}")
else:
    print(f"Error: {result.error}")
    if result.suggestions:
        print(f"Suggestions: {result.suggestions}")
```

### Subscriber Management

```python
from mailer.subscribers import SubscriberManager

manager = SubscriberManager()

# Add subscriber
result = manager.add("user@example.com", "John Doe")

# List all
subscribers = manager.list_all()

# Search
results = manager.search_by_name("John")

# Export
csv = manager.export_csv()
```

### Email Sending

```python
from mailer.email_sender import EmailSender

sender = EmailSender(
    smtp_host="smtp.example.com",
    smtp_port=587,
    sender="noreply@mailer.com"
)

# Send email
result = sender.send(
    recipient="user@example.com",
    subject="Hello",
    body="This is a test email"
)

if result.success:
    print(f"Email sent: {result.message_id}")
else:
    print(f"Failed: {result.error}")
```

## Testing

### Running Tests

```bash
# All tests
pytest tests/

# Verbose output
pytest tests/ -v

# With coverage
pytest tests/ --cov=mailer

# Specific test file
pytest tests/test_validators.py

# Specific test
pytest tests/test_validators.py::TestEmailValidator::test_accept_valid_emails -v
```

### Coverage Report

```bash
# Generate HTML report
pytest tests/ --cov=mailer --cov-report=html

# View report
open htmlcov/index.html
```

## Code Standards

- Python 3.9+
- PEP 8 (enforced by Black & flake8)
- Type hints (mandatory)
- Google-style docstrings
- 80% minimum test coverage
- Conventional commits

## GitHub Copilot Skills

This project includes three production-ready Copilot skills:

1. **mailer-complete-testing** – Testing patterns & guidelines
2. **email-validation** – Validation patterns & security
3. **email-templates** – Template design & rendering

Use in VS Code Copilot Chat:
```
"Use mailer-complete-testing skill to write test for..."
```

## Security

- All emails validated before sending
- No credentials in code (use environment variables)
- SMTP password never stored or logged
- Input validation on all routes
- XSS protection in templates

## Development Workflow

1. Create feature branch: `git checkout -b feature/my-feature`
2. Make changes with type hints & docstrings
3. Write tests (80%+ coverage)
4. Format code: `black mailer/ tests/`
5. Lint: `flake8 mailer/ tests/`
6. Run tests: `pytest tests/`
7. Commit: `git commit -m "feat: description"`
8. Push and create PR

## Contributing

Follow `copilot-instructions.md` for coding standards and guidelines.

## License

MIT

## Version

1.0.0 (2026-06-21)
