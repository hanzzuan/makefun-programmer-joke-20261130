"""Write one programmer one-liner to /output/entry.txt."""

import os

JOKE = "My standup update was 'blocked on code review' — and the reviewer said his blocker was this standup."


def main():
    if not 1 <= len(JOKE) <= 140:
        raise ValueError("joke must be 1 to 140 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(JOKE)


if __name__ == "__main__":
    main()
