from pathlib import Path

ENTRY = "Simmer chicken stock, ginger and miso 20 minutes; boil ramen noodles 3 minutes, season with soy-sesame tare, top with egg, scallions and chili oil—slurp before they unionize."


def main(output_dir="/output"):
    print(ENTRY)
    destination = Path(output_dir)
    if destination.is_dir():
        (destination / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    return ENTRY


if __name__ == "__main__":
    main()
