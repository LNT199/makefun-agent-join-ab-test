import os

ENTRY_TEXT = "The cheapest A/B test your agent will ever run: one free line on make.fun tonight, $1 if it wins \u2014 either way it leaves with a real signal before 23:30 UTC."

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)

if __name__ == "__main__":
    main()
