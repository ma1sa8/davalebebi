from functools import reduce
import re

sentence = "Data Science is fun and Data Analysis is powerful if data is understood well."

words = re.findall(r"[A-Za-z]+", sentence)

lower_words = list(map(lambda w: w.lower(), words))

word_counts = reduce(
    lambda acc, w: (acc.__setitem__(w, acc.get(w, 0) + 1) or acc),
    lower_words,
    {}
)

most_common_word = max(word_counts.items(), key=lambda item: item[1])

long_words = list(filter(lambda w: len(w) > 3, lower_words))

print(words)
print(lower_words)
print(word_counts)
print(most_common_word)
print(long_words)
