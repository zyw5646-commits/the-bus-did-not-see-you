"""One-sentence excuse, spoken by the bus itself."""

SENTENCE = (
    "I saw you waving, I swear, but the lady in seat 3B had just pulled my cord "
    "for the next stop, and if I brake twice in one block my transmission "
    "files a grievance and the depot makes me sleep outside."
)


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
