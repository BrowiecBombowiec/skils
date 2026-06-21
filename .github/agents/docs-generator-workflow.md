# Documentation Generator Agent Workflow

Autonomiczny agent do generowania kompletnej dokumentacji dla projektu Mailer.

---

## 🎯 Agent Purpose

Automatyzacja tworzenia dokumentacji poprzez:
- Skanowanie kodu i testów
- Ekstraktowanie API signatures
- Generowanie examples z testów
- Tworzenie formatted dokumentacji
- Validacja completeness

---

## 📋 Execution Flow

### Trigger
```
Użytkownik: "Generate API documentation for mailer.subscribers module"
```

### Phase 1: Analysis (10-15s)

**Czynności:**
1. Przeczytaj `mailer/subscribers.py`
2. Przeanalizuj strukturę klas i funkcji
3. Wyciągnij docstrings i type hints
4. Identyfikuj eksportowane API

**Wyjście:**
```python
API_SIGNATURES = [
    {
        "name": "SubscriberManager",
        "type": "class",
        "methods": [...],
        "docstring": "..."
    }
]
```

### Phase 2: Context Gathering (5-10s)

**Czynności:**
1. Przeczytaj `tests/test_subscribers.py`
2. Poszukaj usage patterns w testach
3. Zbierz informacje o zależnościach
4. Sprawdź README dla kontekstu projektu

**Wyjście:**
```python
EXAMPLES = [
    {
        "description": "Add subscriber",
        "code": "manager.add('user@example.com', 'John')"
    }
]
```

### Phase 3: Generation (10-20s)

**Czynności:**
1. Stwórz strukturę dokumentacji
2. Konwertuj docstrings na Markdown
3. Dodaj type hints do sygnatury
4. Generuj tabelę API

**Wyjście:** `docs/api/subscribers.md`

```markdown
# SubscriberManager API

## Overview
Manages email subscribers...

## Classes

### SubscriberManager
Manages subscriber database.

#### Methods

| Method | Signature | Description |
|--------|-----------|-------------|
| add | `add(email: str, name: str) -> Result` | Add subscriber |
| remove | `remove(email: str) -> Result` | Remove subscriber |
| ...
```

### Phase 4: Examples (15-30s)

**Czynności:**
1. Stwórz Basic Usage example
2. Dodaj Advanced Usage patterns
3. Dołącz Error Handling example
4. Utwórz Complete Working Example

**Wyjście:** `docs/examples/subscribers_usage.md`

```markdown
# SubscriberManager Examples

## Basic Usage
\`\`\`python
from mailer.subscribers import SubscriberManager

manager = SubscriberManager()
result = manager.add("user@example.com", "John Doe")
\`\`\`

## Error Handling
\`\`\`python
try:
    manager.add("user@example.com", "John")
except DuplicateSubscriberError:
    print("Already subscribed")
\`\`\`
```

### Phase 5: Validation (5-10s)

**Czynności:**
1. Waliduj Markdown syntax
2. Sprawdź completeness (wszystkie funkcje?)
3. Weryfikuj code snippets syntax
4. Zakończ z summary

**Wyjście:**
```
✅ Validation passed
- 15 functions documented
- 20 examples included
- All links valid
- No broken references
```

---

## 📤 Output Structure

```
docs/
├── README.md                  # Project overview
├── INSTALLATION.md            # Setup guide
├── QUICKSTART.md             # Quick example
├── api/
│   ├── validators.md         # Validator API
│   ├── email_sender.md       # Sender API
│   ├── subscribers.md        # Subscribers API
│   └── web.md                # Web routes API
├── examples/
│   ├── validators_usage.md
│   ├── email_sender_usage.md
│   ├── subscribers_usage.md
│   └── web_usage.md
├── TESTING.md                # Testing guide
├── TROUBLESHOOTING.md        # FAQ & solutions
└── CHANGELOG.md              # Version history
```

---

## 🔄 Activation Triggers

### 1. Manual Trigger
```
User: "Generate API documentation for mailer.email_sender module"
```

### 2. Scheduled Trigger (on Commit)
```yaml
- trigger: "commit"
  files_changed: ["mailer/**/*.py"]
  action: "regenerate_docs"
```

### 3. PR Trigger
```yaml
- trigger: "pull_request"
  action: "generate_api_docs_for_changed_modules"
```

### 4. Release Trigger
```yaml
- trigger: "release"
  action: "generate_changelog_and_docs"
```

---

## ✅ Success Criteria

- [x] Wszystkie public functions dokumentowane
- [x] Wszystkie parametry opisane
- [x] Type hints pokazane w API
- [x] Minimum 5 examples per module
- [x] Markdown syntactically valid
- [x] Wszystkie linki działające
- [x] Inline code snippets parsible
- [x] Error handling documented

---

## 🛠️ Agent Configuration

### Memory
```python
{
    "projectStructure": {
        "modules": ["validators", "email_sender", "subscribers", "web"],
        "testLocation": "tests/"
    },
    "apiSignatures": {
        "cached": true,
        "updateFrequency": "on_file_change"
    },
    "conventions": {
        "docstringStyle": "google",
        "typeHintsRequired": true
    }
}
```

### Tools Available
- `fileRead` – Read Python files
- `fileWrite` – Write Markdown docs
- `codeAnalysis` – Analyze code structure
- `gitLog` – Get commit history
- `markdownGeneration` – Generate formatted docs
- `linkValidation` – Check links
- `testAnalysis` – Extract examples from tests

### Restrictions
- Must include type hints in API docs
- Must follow PEP 257 for docstrings
- No spam/duplication
- Validate Markdown before output
- Include tested examples only

---

## 📊 Performance

| Phase | Typical Duration | Max |
|-------|------------------|-----|
| Analysis | 10s | 15s |
| Context | 5s | 10s |
| Generation | 15s | 20s |
| Examples | 20s | 30s |
| Validation | 5s | 10s |
| **Total** | **55s** | **85s** |

---

## 🔍 Example Execution

### Input
```
"Generate complete API documentation for mailer.validators module"
```

### Agent Steps

```
[SCANNING] Reading mailer/validators.py...
Found: EmailValidator class with 3 methods
Found: 2 validation functions
Extracting docstrings... ✓

[GATHERING] Reading tests/test_validators.py...
Found: 15 test cases
Extracting examples from tests... ✓

[GENERATING] Creating docs/api/validators.md...
- Overview section
- Classes documentation
- Functions documentation
- Type signatures
Writing file... ✓

[EXAMPLES] Creating docs/examples/validators_usage.md...
- Basic usage example
- Advanced patterns
- Error handling
- All 15 examples converted
Writing file... ✓

[VALIDATING] Checking output...
✓ Markdown syntax valid
✓ All 5 functions documented
✓ 15 examples included
✓ All code snippets valid

[COMPLETE] Documentation generated successfully!
Output: docs/api/validators.md (2.3 KB)
Output: docs/examples/validators_usage.md (4.1 KB)
```

### Output
```markdown
# Validators API Documentation

## Overview
Module for email validation...

## EmailValidator Class
Validates email format and structure...

### Methods

#### validate(email: str) -> bool
Validate email format.
...

## Example Usage
See validators_usage.md
```

---

## 🚀 Integration with CI/CD

### GitHub Actions Example
```yaml
name: Generate Documentation

on:
  push:
    paths:
      - 'mailer/**/*.py'
  pull_request:

jobs:
  docs:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - name: Generate Docs
        run: |
          python -m copilot.agents docs-generator-agent \
            --module mailer \
            --output docs/
      - name: Upload Docs
        uses: actions/upload-artifact@v2
        with:
          name: docs
          path: docs/
```

---

## 💡 Tips & Best Practices

1. **Run after tests pass** – Ensure examples are valid
2. **Include error cases** – Document failures too
3. **Link between docs** – Create navigation
4. **Version your docs** – Keep history
5. **Review before publish** – Check accuracy

---

**Status**: Production Ready ✅  
**Last Updated**: 2026-06-21
