"""One-line classic fast-food cheeseburger recipe."""

import os

ENTRY_TEXT = (
    "Toast a soft bun; sear a 45g beef patty 90s a side, salt, melt American "
    "cheese over it, add 2 pickles, diced onion, ketchup, mustard; rest 1 minute."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
