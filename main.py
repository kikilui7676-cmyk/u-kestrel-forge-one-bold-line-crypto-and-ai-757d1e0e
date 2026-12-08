import os

LINE = "In 2027, Bitcoin tops $250,000 — not on ETF inflows, but because AI agents hold it as working capital instead of dollars."

def main():
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
