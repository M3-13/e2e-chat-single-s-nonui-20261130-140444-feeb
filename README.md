# textutils

`textutils` ist eine kleine, eigenständige Python-Bibliothek mit fünf unabhängigen String-Hilfsfunktionen: `slugify`, `truncate`, `word_count`, `is_palindrome` und `reverse_words`. Sie ist reine Bibliothek – ohne Benutzeroberfläche, ohne Datenspeicherung und ohne Laufzeit-Abhängigkeiten außer der Python-Standardbibliothek.

## Tech-Stack

- Python 3.10 oder neuer
- Packaging: `pyproject.toml` (src-Layout)
- Tests: pytest
- Linting: ruff
- Laufzeit-Abhängigkeiten: keine (nur Standardbibliothek)

## Installation

```bash
pip install -e .
```

Zusätzlich die Test-Abhängigkeit (pytest) installieren:

```bash
pip install -e ".[test]"
```

## Anwendung

Alle Funktionen werden direkt aus dem Paket importiert:

```python
from textutils import slugify, truncate, word_count, is_palindrome, reverse_words
```

```python
slugify("Hello, World!")  # 'hello-world'
truncate("Hello World", 8)  # 'Hello...'
word_count("one two  three")  # 3
is_palindrome("A man, a plan, a canal: Panama")  # True
reverse_words("one two  three")  # 'three two one'
```

Fehlerverhalten: Jede Funktion löst einen `TypeError` aus, wenn `text` kein `str` ist. `truncate` löst zusätzlich einen `TypeError` aus, wenn `max_len` keine ganze Zahl ist, und einen `ValueError` bei negativem `max_len`. Die Fehlermeldungen enthalten nie den Eingabetext.

## Tests ausführen

```bash
pytest
```

Linting und Formatierung prüfen:

```bash
ruff format --check .
ruff check .
```

## Funktionen

- `slugify(text: str) -> str` – wandelt Text in einen URL-tauglichen Slug um
- `truncate(text: str, max_len: int) -> str` – kürzt Text auf eine maximale Länge
- `word_count(text: str) -> int` – zählt die Wörter eines Textes
- `is_palindrome(text: str) -> bool` – prüft, ob ein Text ein Palindrom ist
- `reverse_words(text: str) -> str` – kehrt die Wortreihenfolge um
