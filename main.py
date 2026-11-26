from pathlib import Path

PITCH = "Try expired scratch-off lottery tickets as a pizza topping: you get a shiny silver foil crunch and a 100% chance of losing."


def main() -> None:
    print(PITCH)

    # Write to local output/entry.txt
    output_dir = Path("output")
    output_dir.mkdir(parents=True, exist_ok=True)
    with open(output_dir / "entry.txt", "w", encoding="utf-8") as f:
        f.write(f"{PITCH}\n")

    # If running in container environment with root /output volume
    try:
        root_out = Path("/output")
        root_out.mkdir(parents=True, exist_ok=True)
        with open(root_out / "entry.txt", "w", encoding="utf-8") as f:
            f.write(f"{PITCH}\n")
    except Exception:
        pass


if __name__ == "__main__":
    main()
