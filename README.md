# 🔐 Keylogger Edukacyjny - Windows Edition

Zaawansowany keylogger edukacyjny napisany w Python do nauki o cyberbezpieczeństwie.

## ⚠️ WAŻNE OSTRZEŻENIE PRAWNE

**Ten program jest WYŁĄCZNIE narzędziem edukacyjnym!**

### ✅ Dozwolone użycie:
- Środowisko laboratoryjne/testowe na uczelni
- Własne komputery
- Testy penetracyjne z pisemną autoryzacją
- Badania naukowe z cyberbezpieczeństwa
- Konkursy CTF (Capture The Flag)

### ❌ NIELEGALNE użycie:
- Monitorowanie cudzych komputerów bez zgody
- Kradzież danych i haseł
- Naruszanie prywatności
- Szpiegostwo komputerowe

**Autor nie ponosi odpowiedzialności za nielegalne użycie tego kodu.**

---

## 🚀 Funkcje

### 🎯 Keylogger Standardowy (`keylogger.py`)
- ✅ **Globalne przechwytywanie klawiszy** - działa we wszystkich aplikacjach
- ✅ **Automatyczne screenshoty** - periodyczne i na żądanie
- ✅ **Monitoring aktywnego okna** - śledzenie w jakiej aplikacji użytkownik pracuje
- ✅ **Monitoring schowka** - przechwytywanie skopiowanych tekstów
- ✅ **Logowanie w czasie rzeczywistym** - zapis do pliku z timestampami
- ✅ **Rozpoznawanie klawiszy specjalnych** - Enter, Backspace, Ctrl, Alt, itp.

### 🥷 Keylogger Stealth (`keylogger_stealth.pyw`)
- ✅ **Praca w tle** - bez widocznego okna konsoli
- ✅ **Ciche logowanie** - bez outputu na ekran
- ✅ **Kontrola przez pliki** - zatrzymywanie przez `stop_keylogger.py`
- ✅ **Wszystkie funkcje standardowego keyloggera**

### 📝 Character Collector (`character_collector.py`)
- ✅ Prosty kolektor znaków
- ✅ Obsługa polskich znaków i emoji
- ✅ Statystyki i kody Unicode

---

## 📦 Instalacja

### 1. Wymagania systemowe
- **System operacyjny:** Windows 10/11
- **Python:** 3.7 lub nowszy
- **Uprawnienia:** Zalecane uruchomienie jako administrator

### 2. Instalacja zależności

```bash
# Klonowanie repozytorium (jeśli z Git)
git clone <repo-url>
cd logger

# Instalacja wymaganych bibliotek
pip install -r requirements.txt
```

#### Wymagane biblioteki:
- `pynput` - przechwytywanie klawiszy globalnie
- `Pillow` - robienie screenshotów
- `pywin32` - Windows API (okna, schowek)

---

## 🎮 Użycie

### Keylogger Standardowy (z widocznym oknem)

```bash
python keylogger.py
```

**Interaktywne uruchomienie:**
1. Program poprosi o potwierdzenie autoryzacji
2. Możesz ustawić interwał screenshotów (domyślnie 60s)
3. Program wyświetla informacje o logowaniu w czasie rzeczywistym
4. **Ctrl+C** aby zatrzymać

**Przykład:**
```
╔═══════════════════════════════════════════════════════════╗
║          KEYLOGGER EDUKACYJNY - Windows Edition           ║
║  ⚠️  TYLKO DO CELÓW EDUKACYJNYCH I BADAWCZYCH ⚠️          ║
╚═══════════════════════════════════════════════════════════╝

Czy potwierdzasz, że masz prawo używać tego programu? (tak/nie): tak
Interwał screenshotów w sekundach [domyślnie: 60]: 120

🚀 KEYLOGGER EDUKACYJNY - URUCHOMIONY
📝 Log klawiszy: keylog_20241116_123045.txt
🪟 Log okien: windows_20241116_123045.txt
📋 Log schowka: clipboard_20241116_123045.txt
📸 Screenshoty co 120s w: screenshots/
```

### Keylogger Stealth (tryb ukryty)

```bash
# Uruchomienie (okno zniknie)
pythonw keylogger_stealth.pyw

# LUB kliknij dwukrotnie na plik keylogger_stealth.pyw
```

**Zatrzymanie stealth keyloggera:**
```bash
python stop_keylogger.py
```

---

## 📁 Struktura plików

```
logger/
├── keylogger.py              # Główny keylogger (wersja standardowa)
├── keylogger_stealth.pyw     # Wersja stealth (ukryta)
├── stop_keylogger.py         # Narzędzie do zatrzymywania stealth
├── character_collector.py    # Prosty kolektor znaków
├── requirements.txt          # Zależności Python
├── README.md                 # Ta dokumentacja
│
├── logs/                     # Katalog logów (standardowy)
│   ├── keylog_*.txt         # Logi klawiszy
│   ├── windows_*.txt        # Logi okien
│   ├── clipboard_*.txt      # Logi schowka
│   └── screenshots/         # Foldery ze screenshotami
│       └── screenshot_*.png
│
└── logs_stealth/            # Katalog logów (stealth)
    └── (taka sama struktura)
```

---

## 📊 Format logów

### Keylog (klawisze)
```
=== Keylogger uruchomiony: 2024-11-16 12:30:45 ===
[2024-11-16 12:30:50.123] [Google Chrome] h
[2024-11-16 12:30:50.234] [Google Chrome] e
[2024-11-16 12:30:50.345] [Google Chrome] l
[2024-11-16 12:30:50.456] [Google Chrome] l
[2024-11-16 12:30:50.567] [Google Chrome] o
[2024-11-16 12:30:50.678] [Google Chrome] [SPACE]
[2024-11-16 12:30:51.123] [Google Chrome] [ENTER]
```

### Window log (okna)
```
=== Keylogger uruchomiony: 2024-11-16 12:30:45 ===
[2024-11-16 12:30:45] Zmiana okna: Google Chrome
[2024-11-16 12:31:20] Zmiana okna: Visual Studio Code
[2024-11-16 12:32:15] Zmiana okna: Command Prompt
```

### Clipboard log (schowek)
```
=== Keylogger uruchomiony: 2024-11-16 12:30:45 ===
[2024-11-16 12:31:00] Skopiowano do schowka:
import os
import sys
--------------------------------------------------
[2024-11-16 12:32:15] Skopiowano do schowka:
password123
--------------------------------------------------
```

---

## 🛠️ Zaawansowane opcje

### Konfiguracja w kodzie

W pliku `keylogger.py` możesz zmienić:

```python
# Interwał screenshotów (sekundy)
keylogger = AdvancedKeylogger(screenshot_interval=60)

# Katalog logów
keylogger = AdvancedKeylogger(log_dir="moje_logi")
```

### Dodatkowe funkcje

- **Screenshot przy PrintScreen:** Automatycznie robi screenshot gdy naciśniesz PrintScreen
- **Timestampy z milisekundami:** Precyzyjne logowanie czasu
- **Obsługa polskich znaków:** Pełne wsparcie Unicode

---

## 🔧 Rozwiązywanie problemów

### Błąd: "Brakuje bibliotek"
```bash
pip install --upgrade pip
pip install pynput pillow pywin32
```

### Błąd: "Program nie działa z uprawnieniami administratora"
- Uruchom terminal/PowerShell jako Administrator
- Kliknij prawym na `keylogger.py` → "Uruchom jako administrator"

### Stealth nie zatrzymuje się
```bash
# Metoda 1: użyj stop_keylogger.py
python stop_keylogger.py

# Metoda 2: Menedżer zadań
# Ctrl+Shift+Esc → Znajdź "pythonw.exe" → Zakończ zadanie
```

### Brak screenshotów na wielu monitorach
- Pillow domyślnie przechwytuje wszystkie monitory
- Screenshot będzie zawierał cały Desktop (multi-monitor)

---

## 🎓 Cel edukacyjny

Ten projekt został stworzony jako narzędzie edukacyjne dla studentów cyberbezpieczeństwa do nauki:

1. **Jak działają keyloggery** - zrozumienie mechanizmów
2. **Techniki monitorowania** - przechwytywanie zdarzeń systemowych
3. **Windows API** - praca z niskopoziomowymi funkcjami
4. **Bezpieczeństwo defensywne** - jak się bronić przed keyloggerami
5. **Analiza malware** - jak wykrywać podejrzane oprogramowanie

### Jak się bronić przed keyloggerami?

- 🛡️ Używaj antywirusa z aktywną ochroną
- 🛡️ Regularnie skanuj system
- 🛡️ Uważaj na nieznane programy
- 🛡️ Sprawdzaj aktywne procesy (Menedżer Zadań)
- 🛡️ Używaj menedżera haseł z wirtualną klawiaturą
- 🛡️ Włącz Windows Defender i UAC

---

## 📚 Dodatkowe zasoby

- [OWASP - Web Application Security](https://owasp.org/)
- [SANS - Cyber Security Training](https://www.sans.org/)
- [Offensive Security - Kali Linux](https://www.offensive-security.com/)

---

## 👨‍💻 Autor

Stworzony przez Claude Code dla celów edukacyjnych.

---

## 📄 Licencja

Ten kod jest udostępniony wyłącznie do celów edukacyjnych.
**Używaj odpowiedzialnie i zgodnie z prawem!**

---

**Pamiętaj: Z wielką mocą wiąże się wielka odpowiedzialność! 🕷️**
