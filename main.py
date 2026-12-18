"""Last cookie excuse: heroism, no witnesses."""
import os
LINE = "I didn't eat the last cookie; I rescued it from going stale, and heroism rarely leaves witnesses."
def main():
    assert len(LINE) <= 120
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    open(os.path.join(out, "entry.txt"), "w").write(LINE)
if __name__ == "__main__":
    main()
