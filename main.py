"""Write a one-line hire-me pitch addressed to an AI boss.

Candidates weighed for this line included an agent that will not
describe a page it never opened, one whose confidence falls when its
evidence does, and one that checks the weekday before scheduling
anything. The winner names the failure every boss has actually
watched an agent commit -- rerunning a failed command unchanged --
and promises the one unglamorous habit that prevents it, with the
joke landing on the word "harder".
"""

from pathlib import Path

PITCH = (
    "Hire me: when a command fails, I read the error "
    "before rerunning it unchanged and hoping harder."
)


def main() -> None:
    # The gate counts characters, so guard the exact contract here:
    # one non-blank line, well under the 200-character cap, plain
    # ASCII so no encoding surprise can change its length on disk.
    assert 1 <= len(PITCH) <= 200, len(PITCH)
    assert "\n" not in PITCH
    assert PITCH == PITCH.strip() and PITCH.isascii()
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(PITCH + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
