# Character Collector - Program do Zbierania Znaków

Program w Pythonie do zbierania znaków wprowadzanych przez użytkownika z klawiatury.

## Funkcje

- ✅ Zbieranie znaków w czasie rzeczywistym
- ✅ Pełna obsługa polskich znaków (ą, ć, ę, ł, ń, ó, ś, ź, ż)
- ✅ Obsługa emoji i znaków Unicode
- ✅ Wyświetlanie statystyk zebranych znaków
- ✅ Pokazywanie kodów Unicode dla każdego znaku
- ✅ Zapis do pliku z timestampem

## Wymagania

- Python 3.6+
- System Linux/Unix (dla modułów `tty` i `termios`)

## Uruchomienie

```bash
python3 character_collector.py
```

## Użycie

1. Uruchom program
2. Wpisuj dowolne znaki z klawiatury
3. Program wyświetla każdy wprowadzony znak
4. Naciśnij **Ctrl+C** aby zakończyć i zobaczyć statystyki
5. Naciśnij **Ctrl+D** aby zakończyć bez statystyk

## Przykładowe wyjście

```
==================================================
PROGRAM DO ZBIERANIA ZNAKÓW Z KLAWIATURY
==================================================
Instrukcja:
- Wpisuj dowolne znaki (polskie znaki, emoji, itd.)
- Ctrl+C aby zakończyć i wyświetlić statystyki
- Ctrl+D aby zakończyć bez statystyk
==================================================

Rozpoczynam zbieranie znaków...

Cześć! 🎉 Zażółć gęślą jaźń
```

Po zakończeniu (Ctrl+C):

```
==================================================
STATYSTYKI ZEBRANYCH ZNAKÓW
==================================================
Łącznie zebranych znaków: 28
Zebrane znaki: Cześć! 🎉 Zażółć gęślą jaźń

Szczegóły zebranych znaków:
1. 'C' - Unicode: U+0043 (kod: 67)
2. 'z' - Unicode: U+007A (kod: 122)
3. 'e' - Unicode: U+0065 (kod: 101)
4. 'ś' - Unicode: U+015B (kod: 347)
5. 'ć' - Unicode: U+0107 (kod: 263)
...
==================================================
```

## Zapisywanie do pliku

Po zakończeniu zbierania znaków, program zapyta czy chcesz zapisać wyniki do pliku. Pliki są zapisywane z timestampem w formacie:
```
collected_chars_YYYYMMDD_HHMMSS.txt
```

## Autor

Stworzony przez Claude Code
