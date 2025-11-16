#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import platform
from datetime import datetime

if platform.system() == 'Windows':
    import msvcrt
else:
    import tty
    import termios


class CharacterCollector:

    def __init__(self):
        self.collected_chars = []
        self.running = True
        self.is_windows = platform.system() == 'Windows'

    def get_char(self):
        if self.is_windows:
            char = msvcrt.getwch()
            return char
        else:
            fd = sys.stdin.fileno()
            old_settings = termios.tcgetattr(fd)
            try:
                tty.setraw(sys.stdin.fileno())
                char = sys.stdin.read(1)
                return char
            finally:
                termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)

    def display_stats(self):
        print("\n" + "="*50)
        print("STATYSTYKI ZEBRANYCH ZNAKÓW")
        print("="*50)
        print(f"Łącznie zebranych znaków: {len(self.collected_chars)}")
        print(f"Zebrane znaki: {''.join(self.collected_chars)}")

        unique_chars = set(self.collected_chars)
        print(f"Unikalne znaki: {len(unique_chars)}")

        print("\nSzczegóły zebranych znaków:")
        for i, char in enumerate(self.collected_chars, 1):
            print(f"{i}. '{char}' - Unicode: U+{ord(char):04X} (kod: {ord(char)})")
        print("="*50)

    def save_to_file(self, filename=None):
        if not filename:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"collected_chars_{timestamp}.txt"

        with open(filename, 'w', encoding='utf-8') as f:
            f.write("ZEBRANE ZNAKI\n")
            f.write("="*50 + "\n")
            f.write(f"Data: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"Łącznie znaków: {len(self.collected_chars)}\n")
            f.write("="*50 + "\n\n")
            f.write("Zebrane znaki:\n")
            f.write(''.join(self.collected_chars) + "\n\n")
            f.write("Szczegóły:\n")
            for i, char in enumerate(self.collected_chars, 1):
                f.write(f"{i}. '{char}' - Unicode: U+{ord(char):04X} (kod: {ord(char)})\n")

        print(f"\n✓ Zapisano do pliku: {filename}")
        return filename

    def run(self):
        print("="*50)
        print("PROGRAM DO ZBIERANIA ZNAKÓW Z KLAWIATURY")
        print("="*50)
        print("Instrukcja:")
        print("- Wpisuj dowolne znaki (polskie znaki, emoji, itd.)")
        print("- Ctrl+C aby zakończyć i wyświetlić statystyki")
        if not self.is_windows:
            print("- Ctrl+D aby zakończyć bez statystyk")
        print("="*50)
        print("\nRozpoczynam zbieranie znaków...\n")

        try:
            while self.running:
                try:
                    char = self.get_char()

                    if ord(char) == 3:
                        raise KeyboardInterrupt

                    if ord(char) == 4:
                        print("\n\nZakończono (Ctrl+D)")
                        break

                    self.collected_chars.append(char)

                    if ord(char) == 13 or ord(char) == 10:
                        print("\n[ENTER]")
                    elif ord(char) == 9:
                        print("[TAB]", end='')
                    elif ord(char) == 27:
                        print("[ESC]", end='')
                    elif ord(char) < 32:
                        print(f"[CTRL+{chr(ord(char)+64)}]", end='')
                    else:
                        print(char, end='', flush=True)

                except KeyboardInterrupt:
                    raise
                except Exception as e:
                    print(f"\nBłąd podczas zbierania znaku: {e}")
                    continue

        except KeyboardInterrupt:
            print("\n\nPrzerwano przez użytkownika (Ctrl+C)")

        finally:
            if self.collected_chars:
                self.display_stats()

                try:
                    print("\nCzy chcesz zapisać zebrane znaki do pliku? (t/n): ", end='', flush=True)
                    response = input().strip().lower()
                    if response in ['t', 'tak', 'y', 'yes']:
                        self.save_to_file()
                except:
                    pass
            else:
                print("\nNie zebrano żadnych znaków.")


def main():
    collector = CharacterCollector()
    collector.run()


if __name__ == "__main__":
    main()
