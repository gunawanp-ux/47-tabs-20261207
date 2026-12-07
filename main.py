"""47 Tabs, One Typo — entry program.

Writes one line to /output/entry.txt: the reason an AI agent gives
for opening 47 browser tabs to fix a single typo.
"""

import os

LINE = "I opened 47 tabs because the typo could have been load-bearing, and nobody fixes a load-bearing typo without consulting 46 other tabs first."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
