#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Narzędzie do zatrzymywania keyloggera w trybie stealth
"""

import os
import sys
from pathlib import Path

def main():
    print("="*60)
    print("ZATRZYMYWANIE KEYLOGGERA STEALTH")
    print("="*60)

    # Sprawdź plik PID
    pid_file = Path("keylogger.pid")
    stop_file = Path("keylogger.stop")

    if pid_file.exists():
        try:
            with open(pid_file, 'r') as f:
                pid = int(f.read().strip())

            print(f"📍 Znaleziono keylogger PID: {pid}")

            # Stwórz plik stop
            stop_file.touch()
            print("✅ Wysłano sygnał zatrzymania")

            # Opcjonalnie: wymuś zabicie procesu
            response = input("\nCzy chcesz wymusić zakończenie procesu? (tak/nie): ")
            if response.lower() in ['tak', 't', 'yes', 'y']:
                try:
                    if sys.platform == 'win32':
                        os.system(f'taskkill /F /PID {pid}')
                    else:
                        os.kill(pid, 9)
                    print("✅ Proces zakończony")
                except Exception as e:
                    print(f"❌ Błąd: {e}")

            # Cleanup
            if pid_file.exists():
                pid_file.unlink()
            if stop_file.exists():
                stop_file.unlink()

        except Exception as e:
            print(f"❌ Błąd: {e}")
    else:
        print("⚠️  Nie znaleziono działającego keyloggera")
        print("   (brak pliku keylogger.pid)")

    print("="*60)


if __name__ == "__main__":
    main()
