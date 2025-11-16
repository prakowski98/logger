#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Narzędzie do analizy logów z keyloggera
Generuje statystyki i raporty
"""

import os
import sys
from pathlib import Path
from datetime import datetime
from collections import Counter
import re


class LogAnalyzer:
    """Analizator logów keyloggera"""

    def __init__(self, log_dir="logs"):
        self.log_dir = Path(log_dir)

        if not self.log_dir.exists():
            print(f"❌ Katalog {log_dir} nie istnieje!")
            sys.exit(1)

    def find_log_files(self):
        """Znajdź wszystkie pliki logów"""
        keylogs = list(self.log_dir.glob("keylog_*.txt"))
        window_logs = list(self.log_dir.glob("windows_*.txt"))
        clipboard_logs = list(self.log_dir.glob("clipboard_*.txt"))
        screenshots = list(self.log_dir.glob("screenshots/*.png"))

        return {
            'keylogs': keylogs,
            'windows': window_logs,
            'clipboard': clipboard_logs,
            'screenshots': screenshots
        }

    def analyze_keylog(self, filepath):
        """Analizuj log klawiszy"""
        print(f"\n📊 Analiza: {filepath.name}")
        print("="*60)

        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                lines = f.readlines()

            # Statystyki podstawowe
            total_lines = len(lines)
            print(f"Łącznie wpisów: {total_lines}")

            # Zlicz znaki
            chars = []
            special_keys = []
            windows = []

            for line in lines:
                if line.startswith('==='):
                    continue

                # Wyciągnij znak/klawisz
                match = re.search(r'\] \[(.+?)\] (.+)$', line)
                if match:
                    window = match.group(1)
                    key = match.group(2).strip()

                    windows.append(window)

                    if key.startswith('[') and key.endswith(']'):
                        special_keys.append(key)
                    else:
                        chars.append(key)

            # Wyświetl statystyki
            print(f"Zwykłe znaki: {len(chars)}")
            print(f"Klawisze specjalne: {len(special_keys)}")

            if chars:
                print(f"\nNajczęstsze znaki:")
                char_counts = Counter(chars)
                for char, count in char_counts.most_common(10):
                    print(f"  '{char}': {count} razy")

            if special_keys:
                print(f"\nNajczęstsze klawisze specjalne:")
                key_counts = Counter(special_keys)
                for key, count in key_counts.most_common(10):
                    print(f"  {key}: {count} razy")

            if windows:
                print(f"\nAktywne okna:")
                window_counts = Counter(windows)
                for window, count in window_counts.most_common(5):
                    print(f"  {window}: {count} wpisów")

        except Exception as e:
            print(f"❌ Błąd: {e}")

    def analyze_windows(self, filepath):
        """Analizuj log okien"""
        print(f"\n🪟 Analiza okien: {filepath.name}")
        print("="*60)

        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                lines = f.readlines()

            windows = []
            for line in lines:
                if 'Zmiana okna:' in line:
                    match = re.search(r'Zmiana okna: (.+)$', line)
                    if match:
                        windows.append(match.group(1).strip())

            print(f"Łącznie zmian okien: {len(windows)}")

            if windows:
                print(f"\nNajczęściej używane aplikacje:")
                window_counts = Counter(windows)
                for window, count in window_counts.most_common(10):
                    print(f"  {window}: {count} razy")

        except Exception as e:
            print(f"❌ Błąd: {e}")

    def analyze_clipboard(self, filepath):
        """Analizuj log schowka"""
        print(f"\n📋 Analiza schowka: {filepath.name}")
        print("="*60)

        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()

            # Zlicz wpisy
            entries = content.split('-'*50)
            entries = [e.strip() for e in entries if e.strip() and not e.startswith('===')]

            print(f"Łącznie skopiowanych tekstów: {len(entries)}")

            if entries:
                print(f"\nPrzykładowe wpisy:")
                for i, entry in enumerate(entries[:5], 1):
                    preview = entry[:100].replace('\n', ' ')
                    print(f"  {i}. {preview}...")

        except Exception as e:
            print(f"❌ Błąd: {e}")

    def generate_report(self):
        """Generuj kompletny raport"""
        print("\n" + "="*60)
        print("📊 RAPORT ANALIZY LOGÓW KEYLOGGERA")
        print("="*60)

        files = self.find_log_files()

        # Podsumowanie plików
        print(f"\n📁 Znalezione pliki:")
        print(f"  Logi klawiszy: {len(files['keylogs'])}")
        print(f"  Logi okien: {len(files['windows'])}")
        print(f"  Logi schowka: {len(files['clipboard'])}")
        print(f"  Screenshoty: {len(files['screenshots'])}")

        # Analizuj każdy typ
        for keylog in sorted(files['keylogs']):
            self.analyze_keylog(keylog)

        for window_log in sorted(files['windows']):
            self.analyze_windows(window_log)

        for clipboard_log in sorted(files['clipboard']):
            self.analyze_clipboard(clipboard_log)

        # Screenshoty
        if files['screenshots']:
            print(f"\n📸 Screenshoty:")
            print("="*60)
            for screenshot in sorted(files['screenshots'])[:10]:
                print(f"  {screenshot.name}")
            if len(files['screenshots']) > 10:
                print(f"  ... i {len(files['screenshots']) - 10} więcej")

        print("\n" + "="*60)
        print("✅ Analiza zakończona")
        print("="*60)


def main():
    """Główna funkcja"""
    print("""
╔═══════════════════════════════════════════════════════════╗
║                                                           ║
║          ANALYZER - Narzędzie do analizy logów           ║
║                                                           ║
╚═══════════════════════════════════════════════════════════╝
    """)

    # Wybór katalogu
    log_dirs = []
    if Path("logs").exists():
        log_dirs.append("logs")
    if Path("logs_stealth").exists():
        log_dirs.append("logs_stealth")

    if not log_dirs:
        print("❌ Nie znaleziono katalogów z logami!")
        print("   Upewnij się, że keylogger był uruchomiony.")
        sys.exit(1)

    print(f"Znaleziono katalogi:")
    for i, d in enumerate(log_dirs, 1):
        print(f"  {i}. {d}")

    try:
        choice = input(f"\nWybierz katalog [1-{len(log_dirs)}]: ").strip()
        idx = int(choice) - 1
        if idx < 0 or idx >= len(log_dirs):
            raise ValueError()
        log_dir = log_dirs[idx]
    except:
        log_dir = log_dirs[0]
        print(f"Używam domyślnego: {log_dir}")

    # Analiza
    analyzer = LogAnalyzer(log_dir)
    analyzer.generate_report()


if __name__ == "__main__":
    main()
