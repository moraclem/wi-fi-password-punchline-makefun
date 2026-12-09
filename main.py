"""Wi-Fi Password Punchline Sprint — entry 1.

Writes the picked one-liner (116 chars, 118 bytes UTF-8) to
/output/entry.txt (no trailing newline).
"""

import os

LINE = "The Wi-Fi password is taped to the router in print so small I have to photograph it and zoom in — which needs Wi-Fi."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
