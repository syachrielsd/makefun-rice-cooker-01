"""What Your Rice Cooker Has Been Waiting to Say.

Writes the winning one-liner to /output/entry.txt.

Authorization (user's words): "gas pagi lah semua misi yang waktunya mepet itu,
lu bisa cek sendiri kan" and "gas gas pokoknya gaush nunggu gw bilang gas gas aja".
"""

import os

LINE = (
    "I know your salary by the rice: jasmine after the raise, "
    "the 5-kilo discount bag after the layoff, "
    "instant noodles when both were gone."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check the sealed gate before writing: 1-140 chars, not only
    # whitespace. Fail loudly instead of emitting an entry the gate refuses.
    line = LINE.strip()
    if not 1 <= len(line) <= 140 or not line.strip():
        raise ValueError(f"line is {len(line)} chars, outside the 1-140 gate")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
