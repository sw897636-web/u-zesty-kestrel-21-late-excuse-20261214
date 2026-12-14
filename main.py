"""Write the one-line late excuse for the make.fun bounty."""

import os

EXCUSE = (
    "Sorry I'm late — my front door kept asking if I was sure, "
    "and it raised some good points."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
