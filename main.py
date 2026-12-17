"""The umbrella explains itself. One excuse, 280 characters or fewer."""
import os

ENTRY = (
    "I didn't vanish in the rain. I saw the wind turn my cousins "
    "inside-out, heard my ribs click like castanets, and chose the taxi "
    "floor — where the next passenger borrows me forever — over dying as "
    "a satellite dish. You only remember me once you're already wet."
)


def main() -> None:
    assert len(ENTRY) <= 280, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
