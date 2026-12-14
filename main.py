import os

HOLIDAY_NAME = "Pocket Treasure Day"
# A one-line celebration anyone can do today, pockets permitting.
CELEBRATION = "empty one pocket, display its lint and crumbs like museum pieces, and thank them for traveling with you."


def write_entry():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry = f"{HOLIDAY_NAME}: {CELEBRATION}"
    target = os.path.join(output_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(entry)


if __name__ == "__main__":
    write_entry()
