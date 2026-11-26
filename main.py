#!/usr/bin/env python3
"""Write one joke about a meeting that should have been an email."""
import os

JOKE = "Twelve people, ninety minutes, one decision: an email summarising the meeting that should have been an email."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()
