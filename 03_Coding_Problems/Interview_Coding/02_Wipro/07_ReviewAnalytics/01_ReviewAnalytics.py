import sys


import re

STOP_WORDS = {"the", "a", "an", "and", "of", "to", "is", "it", "in"}


class ReviewAnalytics:
    def __init__(self):
        pass

    def add_review(self, text):
        """Count the words in a review. Return how many words were counted."""
        for word in text:
            print(word)
            

    def get_top_words(self, k):
        """Return a list of (word, count) for the k most frequent words."""
        pass


def main():
    ra = ReviewAnalytics()
    for raw_line in sys.stdin:
        line = raw_line.rstrip("\n")
        if not line.strip():
            continue
        cmd, _, rest = line.partition(" ")
        
        if cmd == "REVIEW":
            print(ra.add_review(rest))
        elif cmd == "TOP":
            top = ra.get_top_words(int(rest))
            print(" ".join(f"{w}={c}" for w, c in top) if top else "none")


if __name__ == "__main__":
    main()
