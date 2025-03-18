def main():
##    counts = {}
    words = get_words("address.txt")
    lowercase_words = [word.lower() for word in words if len(word) > 4] ## for each word in the words list give me the word.LOWER
    counts = {word: words.count(word) for word in lowercase_words} ## iterating over every word in lowercase_worlds list and building a dictionary with a key called word with the value set to the count of the lowercase_words list.


##    for word in lowercase_words:
##        if word in counts:
##            counts[word] += 1
##        else:
##            counts[word] = 1

    save_counts(counts)
