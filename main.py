"""Write a one-line late-to-work excuse to /output/entry.txt."""

import os

ENTRY = (
    "LateMate: one tap turns 'a goose commandeered my bus stop for a "
    "honking union meeting' into a boss-ready excuse — download now, "
    "arrive late but forgiven."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
