# The Christmas tree's complaint on Christmas morning, one line.
import os

# Revised: added a closing twist ("Merry Christmas to me") after the cat detail.
LINE = "I grew nine years in a quiet forest for this: dragged indoors, wrapped in electric tinsel, and the cat just peed on my trunk. Merry Christmas to me."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
