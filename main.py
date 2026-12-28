"""One-line excuse program for the monday-ate-my-alarm bounty entry."""

import os

ENTRY = "Monday ate my 6 a.m. alarm, burped at 9:17, and still expects me to call it a fresh start."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()