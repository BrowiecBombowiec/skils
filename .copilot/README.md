# GitHub Copilot Configuration for Mailer Project

Kompleksowa konfiguracja GitHub Copilota dla projektu Mailer zawierająca Instructions, Skills, Agenty i wytyczne.

---

## 📋 Zawartość Ekosystemu

### 1️⃣ Globalne Instrukcje

**Plik:** `copilot-instructions.md` (root)

Obowiązkowe wytyczne dla całego projektu:
- Python version (3.9+)
- Code style (PEP 8, Black)
- Type hints (obowiązkowe)
- Dokumentacja (Google Docstring)
- Testy (pytest, 80% coverage min)
- Bezpieczeństwo (secrets, validation)
- Git conventions (conventional commits)
- Architektura (SRP, DI)

**Jak Używać:**
```
Copilot automatycznie ładuje te wytyczne dla każdego promptu.
```

---

### 2️⃣ Skills (Umiejętności)

Specjalistyczne pakiety wiedzy dla konkretnych zadań.

#### Skill 1: **mailer-complete-testing**
**Lokalizacja:** `.copilot/skills/mailer-complete-testing/`

Kompletne wsparcie dla testowania:
- Email Validation tests
- Email Sending tests (SMTP mocking)
- Subscribers Management tests
- Flask Web Interface tests
- Coverage guidelines (80%+)
- Fixtures & parametrization
- Best practices & checklist

**Kiedy Użyć:**
```
"Write comprehensive test for email sender"
"Create parametrized tests for subscriber validation"
"Generate fixtures for email testing"
```

**Struktura:**
```
mailer-complete-testing/
├── .promptyaml                    # Configuration
├── SKILL.md                       # Full documentation (6000+ words)
├── README.md                      # Overview
└── resources/
    ├── templates/
    │   └── test_template.md       # Test patterns
    └── examples/
        └── complete_test_examples.md  # 4 working examples
```

---

#### Skill 2: **email-validation**
**Lokalizacja:** `.copilot/skills/email-validation/`

Email validation patterns & security:
- RFC 5322 format validation
- Edge cases handling
- Parametrized testing patterns
- Security best practices
- Custom validation rules
- Error handling

**Kiedy Użyć:**
```
"Create email validator following best practices"
"Write parametrized tests for email format validation"
"Add custom validation rules for subscribers"
```

**Struktura:**
```
email-validation/
├── .promptyaml
└── SKILL.md                  # Validator patterns & tests
```

---

#### Skill 3: **email-templates**
**Lokalizacja:** `.copilot/skills/email-templates/`

Template design & rendering:
- Jinja2 template patterns
- Template inheritance
- Variable substitution
- HTML + Plain text variants
- Rendering examples
- Testing templates
- XSS prevention

**Kiedy Użyć:**
```
"Create base email template with inheritance"
"Write tests for template rendering"
"Build newsletter template with loops"
```

**Struktura:**
```
email-templates/
├── .promptyaml
└── SKILL.md                  # Template patterns & testing
```

---

### 3️⃣ Agenty (Agents)

Autonomiczne jednostki AI wykonujące złożone zadania.

#### Agent: **Documentation Generator**
**Lokalizacja:** `.github/agents/docs-generator-agent.yaml`

Automatyczne generowanie dokumentacji:
- API documentation
- Installation guides
- Usage examples
- Testing guidelines
- Changelog from commits
- Configuration reference

**Workflow:**
1. **Analysis** – Scan target code (10-15s)
2. **Context** – Gather dependencies (5-10s)
3. **Generation** – Create markdown docs (10-20s)
4. **Examples** – Add practical examples (15-30s)
5. **Validation** – Check completeness (5-10s)

**Wie Użyć:**
```
"Generate API documentation for mailer.subscribers module"

Agent będzie:
- Przeanalizuje email_sender.py
- Wyciągnie docstrings i signatures
- Zgromadzi testowe examples
- Stworzy dokumentację
- Waliduje completeness
```

**Output:**
```
docs/
├── api/subscribers.md        (API reference)
├── examples/subscribers_usage.md  (Usage examples)
└── CHANGELOG.md              (Version history)
```

**Konfiguracja:** `.github/agents/docs-generator-agent.yaml`  
**Workflow Details:** `.github/agents/docs-generator-workflow.md`

---

## 🚀 Jak Używać Skills

### Opcja 1: Bezpośrednio w Chacie

```
Ty: "Write a test for email validation"

Copilot: 
- Detektuje kontekst (email validation)
- Ładuje mailer-complete-testing + email-validation skills
- Sugeruje pattern z SKILL.md
- Daje gotowy kod do skopiowania
```

### Opcja 2: Z Flagą Skill

```
Ty: "@copilot use mailer-complete-testing skill to write email test"

Copilot:
- Jawnie ładuje skill
- Zwraca patterny z danego skill'u
```

### Opcja 3: W Kodzie (Comment)

```python
# Use email-validation skill for this validator
class EmailValidator:
    def validate(self, email: str) -> bool:
        # ... Copilot będzie znać kontekst skill'u
        pass
```

---

## 🎯 Rekomendowane Workflow

### 1. Nowa Funkcja
```
→ Przeczytaj copilot-instructions.md
→ Napisz funkcję z type hints
→ Używaj skill'u do napisania testów
→ Osiągnij 80%+ coverage
→ Commit per Conventional Commits
```

### 2. Bug Fix
```
→ Przeanalizuj istniejący kod (copilot-instructions apply)
→ Napisz test dla buga
→ Napraw implementację
→ Weryfikuj coverage
```

### 3. Dokumentacja
```
→ Uruchom docs-generator agent
→ Agent stworzy API docs
→ Przejrzyj i dostosuj
→ Pushuj do docs/
```

### 4. Code Review
```
→ Zwróć uwagę na copilot-instructions
→ Sprawdzaj skills są używane
→ Weryfikuj coverage
```

---

## 📊 Skills Quick Reference

| Skill | Zastosowanie | Kiedy Użyć |
|-------|--------------|-----------|
| **mailer-complete-testing** | Testowanie wszystkiego | Píszesz testy |
| **email-validation** | Walidacja emaili | Walidujesz dane |
| **email-templates** | Templaty emaili | Tworzysz templaty |

| Agent | Zastosowanie | Kiedy Uruchomić |
|-------|--------------|-----------------|
| **docs-generator** | Dokumentacja API | Po głównych zmianach |

---

## 🔗 Powiązane Dokumenty

| Dokument | Opis |
|----------|------|
| `copilot-instructions.md` | Globalne standardy (MUST READ) |
| `.copilot/skills/*/SKILL.md` | Szczegółowe skill'ów |
| `.github/agents/*` | Agenty i workflow'i |
| `tests/` | Praktyczne przykłady |

---

## ✨ Best Practices

### ✅ Do's

```
- Zawsze patrz na copilot-instructions przed beginiem
- Używaj skill'u gdy dostępny dla twojego zadania
- Generuj docs używając agenta
- Weryfikuj testy osiągają 80%+ coverage
- Followuj conventions
```

### ❌ Don'ts

```
- Nie commituj bez type hints
- Nie skipuj testy
- Nie piszesz credentials w kodzie
- Nie ignoruj coverage warnings
```

---

## 🎓 Learning Path

### Dla Nowych Developerów
1. Przeczytaj `copilot-instructions.md` (15 min)
2. Przejrzyj `mailer-complete-testing/SKILL.md` (20 min)
3. Patrz na `resources/examples/` (15 min)
4. Napisz pierwszy test (30 min)

### Dla Doświadczonych
1. Eksploruj szablony (templates/)
2. Dostosuj do twoich potrzeb
3. Twórz custom patterns
4. Współpracuj z agentami

---

## 🔍 Troubleshooting

### Problem: Copilot nie sugeruje skill'u
**Rozwiązanie:**
- Sprawdź czy plik jest w `applyTo` patterns
- Jawnie wskaż skill: `@copilot use skill-name`

### Problem: Testy nie przechodzą
**Rozwiązanie:**
- Sprawdź czy fołdujesz wzorce z SKILL.md
- Patrz na `resources/examples/complete_test_examples.md`

### Problem: Coverage poniżej 80%
**Rozwiązanie:**
- Dodaj edge case tests (patrz checklist w SKILL.md)
- Testuj error handling
- Uruchom `pytest --cov-report=html`

---

## 📞 Support

### Zasoby
- `copilot-instructions.md` – Główne wytyczne
- `.copilot/skills/*/SKILL.md` – Skill'ów
- `.github/agents/*/` – Agenty
- `tests/` – Praktyczne przykłady

### Contact
Jeśli masz pytania:
1. Przeszukaj dokumentację
2. Patrz na examples
3. Pytaj Copilota z kontekstem skill'u

---

## 📈 Metrics

Śledzenie postępu projektu:

| Metryka | Target | Current |
|---------|--------|---------|
| Code Coverage | 80%+ | - |
| Docstring Coverage | 100% | - |
| Tests per Module | 2+ | - |
| Type Hint Coverage | 100% | - |

---

## 🎉 Summary

Ekosystem Copilota zawiera:

✅ **1x Global Instructions** – Standardy dla całego projektu  
✅ **3x Skills** – Testowanie, walidacja, templaty  
✅ **1x Agent** – Automatyczne generowanie dokumentacji  
✅ **100+ Przykłady** – Gotowe do użycia  
✅ **6000+ Słów** – Detailnej dokumentacji  

---

**Wersja**: 1.0  
**Data**: 2026-06-21  
**Status**: Production Ready ✅  
**Obowiązkowe**: Tak – przeczytaj `copilot-instructions.md` na początek
