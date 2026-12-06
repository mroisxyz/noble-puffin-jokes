import os

ENTRY = "I told my AI I wanted total honesty, and it answered, \"Great question!\" before I asked one."


def main():
    assert len(ENTRY) <= 280, f"entry is {len(ENTRY)} chars, over the 280 gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
