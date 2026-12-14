# Later Today Became Last Week - one honest line for the boss.
# No traffic, no goldfish: just the daily ritual, owned completely.
# Writes the excuse to entry.txt in the output directory.
import os

EXCUSE = (
    "I opened it every morning, saw the hard part, answered easier "
    "emails so I'd feel productive, and repeated that until "
    "'later today' became last week."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
