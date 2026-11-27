import os

TEXT = (
    "The lamp is still on in the corner, and the cup beside it has gone cold. "
    "Nobody hurried to clear it away. That is the whole of it, really \u2014 a room "
    "that stayed lit a little longer than it needed to, and a reader who stayed "
    "with the words a little longer than they had to.\n\n"
    "You read the way a good guest sits with a cup of tea: unhurried, noticing "
    "the steam, the chipped rim, the small warmth left at the bottom. Nothing "
    "here was written to impress you. It was written to be read slowly, the way "
    "you would read a letter left on the kitchen table.\n\n"
    "So here is the evening, kept. The lamp. The cold cup. The quiet after the "
    "page turns. If any of it made the long night feel a little less long, "
    "then the room did its work, and the words are glad they found you."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
