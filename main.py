import os

ENTRY = "★★☆☆☆ Loyal customer, terrible manager: he renewed a $12.99 meditation app he's never opened, bought crypto at the peak, then asked why I'm so thin."

assert "\n" not in ENTRY
assert len(ENTRY) <= 199

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
