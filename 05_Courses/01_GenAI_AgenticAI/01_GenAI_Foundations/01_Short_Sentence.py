#Training and sampling a word-count model

import math                                   # Provides math functions, including log(), used to calculate the model's loss.
import random                                 # Lets us make random choices when generating the next word.
from collections import Counter, defaultdict  # Counter counts items; defaultdict creates a Counter automatically when needed.

text = "the cat sat on the mat . the dog sat on the rug . the cat saw the dog ."  # A tiny set of example sentences.
words = text.split()                          # Splits the text into a list of words and punctuation marks.

follows = defaultdict(Counter)                # For each word, keeps counts of which word came right after it.
for current, nxt in zip(words, words[1:]):    # Walks through each word and the word immediately following it.
    follows[current][nxt] += 1                # Adds one to the count for this word-to-next-word pair.

total = sum(follows["the"].values())          # Counts how many times "the" is followed by another word.
print({w: round(c / total, 2) for w, c in follows["the"].items()})  # Shows each possible next word after "the" and its share of the total.

pairs = list(zip(words, words[1:]))           # Makes a list of every actual neighboring word pair in the text.
loss = -sum(math.log(follows[a][b] / sum(follows[a].values())) for a, b in pairs) / len(pairs)  # Measures how surprised the model is by the real next words; lower is better.
print("loss", round(loss, 3), "vs", round(math.log(len(set(words))), 3), "for random guessing")  # Prints the model's average loss beside a rough random-guessing benchmark.

random.seed(7)                                # Fixes the random starting point so the example generates the same words each time.
word, generated = "the", ["the"]              # Starts the generated sequence with the word "the".
for _ in range(8):                            # Repeats the next-word choice eight times.
    options = follows[word]                   # Gets the words that appeared after the current word, along with their counts.
    word = random.choices(list(options), weights=list(options.values()))[0]  # Picks one of those words randomly, favoring words seen more often.
    generated.append(word)                    # Adds the chosen word to the generated sequence.
print(" ".join(generated))                    # Joins the generated words with spaces and prints the result.

