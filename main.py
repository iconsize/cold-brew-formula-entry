# Cold Brew Formula: writes the entry line to /output/entry.txt.
import os
LINE = '60g coarse coffee + 500g cold water in a jar, stir, steep 16h, strain twice; dilute 1:1 over ice. Secret: never squeeze the grounds—bitterness lives there.'
def main():
    out = os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    print(LINE)
if __name__ == "__main__":
    main()
