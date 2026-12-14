words = ["python", "sql", "python", "java", "sql", "python"]

expected_output={
    "python": 3,
    "sql": 2,
    "java": 1
}

def count_words(words):
    freq={}
    for word in words:
        if word in freq:
            freq[word]+=1
        else:
            freq[word]=1
    return freq


print(count_words(words))