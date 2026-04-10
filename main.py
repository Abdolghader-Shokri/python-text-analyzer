def get_text():
    text = input("Enter a text: ")
    return text


def count_characters(text):
    return len(text)


def get_words(text):
    text = text.lower()
    words = text.split()
    return words


def count_words(words):
    return len(words)


def count_sentences(text):

    count = 0

    for char in text:
        if char in ".!?":
            count += 1

    return count


def count_unique_words(words):
    unique_words = set(words)
    return len(unique_words)


def most_common_word(words):

    word_count = {}

    for word in words:

        if word in word_count:
            word_count[word] += 1
        else:
            word_count[word] = 1

    most_common = max(word_count, key=word_count.get)

    return most_common, word_count[most_common]


def analyze_text():

    text = get_text()

    words = get_words(text)

    char_count = count_characters(text)
    word_count = count_words(words)
    sentence_count = count_sentences(text)
    unique_words = count_unique_words(words)
    common_word, frequency = most_common_word(words)

    print("\nText Analysis Results")
    print("----------------------")

    print(f"Characters: {char_count}")
    print(f"Words: {word_count}")
    print(f"Sentences: {sentence_count}")
    print(f"Unique words: {unique_words}")
    print(f"Most common word: '{common_word}' ({frequency} times)")


def main():
    analyze_text()


if __name__ == "__main__":
    main()
