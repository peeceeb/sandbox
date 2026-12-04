import sys


import re

STOP_WORDS = {"the", "a", "an", "and", "of", "to", "is", "it", "in"}


class ReviewAnalytics:
    def __init__(self):
        self.word_counts = {}

    def add_review(self, text):
        """Count the words in a review. Return how many words were counted."""
        words = re.findall(r"[a-z0-9]+", text.lower())
        counted = 0
        for word in words:
            if len(word) < 2 or word in STOP_WORDS:
                continue
            self.word_counts[word] = self.word_counts.get(word, 0) + 1
            counted += 1
        return counted

    def get_top_words(self, k):
        """Return a list of (word, count) for the k most frequent words."""
        return sorted(
            self.word_counts.items(),
            key=lambda item: (-item[1], item[0]),
        )[:max(k, 0)]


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
