"""Write the excuse the Wi-Fi gave for dropping, in the router's voice."""

import os

EXCUSE = (
    "Forgive the faint: at 9:41 your neighbour's microwave was screaming "
    "on my channel, 23 devices were hanging off me, and my blinking green "
    "light just needed a lie-down."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE)


if __name__ == "__main__":
    main()
