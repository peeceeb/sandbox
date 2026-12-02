A product-review service counts the words customers use. Implement on ReviewAnalytics:

1) add_review(text): break a review into words and count them. A word is a maximal run of letters a-z and digits 0-9 after converting the text to lower case, so punctuation and spaces separate words and "don't" gives the words don and t. Ignore words shorter than 2 characters and these stop words: the, a, an, and, of, to, is, it, in. Return how many words were counted from this review (0 for an empty review).

2) get_top_words(k): return the k most frequent words over all reviews as (word, count) pairs, most frequent first, breaking ties alphabetically. If fewer than k distinct words exist, return them all.

The stdin driver prints the counted number for each review and 'word=count' pairs, or 'none'.

How to answer: Complete the existing ReviewAnalytics class in the editor and explain your approach in chat. Implement add_review(self, text) and get_top_words(self, k) without changing existing method signatures, STOP_WORDS, or main(). Describe your word-splitting logic, filtering rules, tie-broken sorting, and time/space complexity in chat before or while coding, then run or trace the visible test. Ask me if anything is unclear.