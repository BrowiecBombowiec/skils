# Mailer Complete Testing Skill

**Lokalizacja:** `.copilot/skills/mailer-complete-testing/`

## 📦 Zawartość Pakietu

```
mailer-complete-testing/
├── .promptyaml                              # Konfiguracja skill
├── SKILL.md                                 # Główna dokumentacja (6000+ słów)
├── README.md                                # Ten plik
└── resources/
    ├── templates/
    │   └── test_template.md                # Szablony testów (gotowe do adapt.)
    └── examples/
        └── complete_test_examples.md        # 4 pełne przykłady (300+ linii kodu)
```

## 🎯 Co Zawiera Skill?

| Sekcja | Zawartość |
|--------|-----------|
| **SKILL.md** | Kompletny przewodnik (6000 słów) |
| **4 Komponenty** | Email Validation, Sending, Subscribers, Flask Web |
| **Wzorce Testowe** | Arrange-Act-Assert, parametryzacja, mocking |
| **Fixture'y** | Gotowe szablony dla każdego komponentu |
| **Coverage** | Wytyczne (80% minimum, 90% target) |
| **Best Practices** | Checklist, do's & don'ts |
| **Szablony** | Gotowe do skopiowania i adaptacji |
| **Przykłady** | 4 pełne, działające przykłady testów |

## ✨ Cechy Skill

✅ **Pragmatyczny** - Gotowe do użytku w projekcie Mailer  
✅ **Kompletny** - Od setups po advanced patterns  
✅ **Ilustrowany** - 300+ linii kodu przykładów  
✅ **Best Practices** - Sprawdzone wzorce, checklist'y  
✅ **Coverage Guidelines** - Jasne wymagania jakości  
✅ **Quick Start** - Krótka ścieżka dla nowych developerów  

## 🚀 Szybki Start

1. **Przeczytaj SKILL.md** (10 min)
2. **Skopiuj template z `resources/templates/`** (2 min)
3. **Adaptuj do swojego komponentu** (5 min)
4. **Patrz na `resources/examples/`** jeśli potrzebujesz inspiracji

## 📖 Wspierane Komponenty

- ✅ **Email Validation** - walidacja formatów i edge cases
- ✅ **Email Sending** - mocking SMTP, retry, attachments
- ✅ **Subscribers Management** - CRUD operations, bulk import
- ✅ **Flask Web Routes** - GET/POST, forms, error handling

## 🛠️ Wymagane Narzędzia

```
pytest >= 7.0
pytest-cov >= 4.0
pytest-mock >= 3.10
pytest-flask >= 1.2  (dla Flask testów)
```

## 📊 Poziom Zaawansowania

- **Początkujący**: Przeczytaj sekcje "Wzorce Testowe" i "Quick Start"
- **Średniozaawansowany**: Patrz "4 Komponenty do Testowania" + templates
- **Zaawansowany**: Best Practices, Coverage requirements, Custom patterns

## 💬 Przykładowe Prompty do Użycia

```
"Write email validation test using mailer-complete-testing skill"

"Create Flask route test with fixtures following mailer-complete-testing"

"Generate SMTP mocking pattern for email sender tests"

"Add parametrized tests for subscriber validation"

"Create pytest conftest.py with mailer-complete-testing fixtures"
```

## 🔗 Powiązane Dokumenty

- `copilot-instructions.md` - Globalne standardy projektu
- `email-validation/SKILL.md` - Dedykowany skill do walidacji
- `.github/agents/` - Agenci do automatyzacji

## 📝 Notatki dla Developerów

- Wszystkie kody testowe używają **Arrange-Act-Assert** wzorca
- Mock SMTP serwer w testach - nigdy nie wysyłaj realnych emaili!
- Minimum 80% code coverage - obserwuj `--cov-report=html`
- Testy powinny być **niezależne** od siebie (no test order dependency)

## ❓ FAQ

**P: Gdzie znaleźć więcej wzorów?**  
O: W `resources/templates/test_template.md` i `resources/examples/`

**P: Jak zwiększyć coverage z 75% do 85%?**  
O: Dodaj testy dla edge cases (empty, None, invalid) - zobacz checklist w SKILL.md

**P: Czy mogę adaptować skill dla innych projektów?**  
O: Tak! Struktura jest generyczna - zmień tylko nazwy komponentów

**P: Jak testować bez integracji z bazą?**  
O: Patrz fixture'y - używaj in-memory DB lub mock'uj zapytania

---

**Versja**: 1.0  
**Ostatnia aktualizacja**: 2026-06-21  
**Status**: Production Ready ✅
