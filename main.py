"""One-line excuse program for the monday-ate-my-alarm bounty entry: Monday ate my alarm, and Gary is cutting the cake."""

import os

ENTRY = 'At 8:47 I slipped into my own surprise party at work and found Gary cutting the cake that said "WE ASSUMED YOU QUIT."'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()