import string

def count_words(text):

    words = text.split()

    return len(words)

def count_sentences(text):

    return text.count(".") + text.count("!") + text.count("?")

def count_characters(text):

    return len(text)

def count_letters(text):

    count = 0

    for symbol in text:

        if symbol.isalpha():

            count += 1

    return count

def count_digits(text):

    count = 0

    for symbol in text:

        if symbol.isdigit():

            count += 1

    return count

def most_common_word(text):

    translator = str.maketrans("", "", string.punctuation)

    cleaned_text = text.translate(translator).lower()

    words = cleaned_text.split()

    if not words:

        return None

    frequency={}

    for word in words:

        frequency[word] = frequency.get(word, 0) + 1

    return max(frequency, key=frequency.get)

def main():

    text = input("Введите текст: ")

    print("Статистика текста:")

    print(f"Количество слов: {count_words(text)}")

    print(f"Количество предложений: {count_sentences(text)}")

    print(f"Количество символов: {count_characters(text)}")

    print(f"Количество букв: {count_letters(text)}")

    print(f"Количество цифр: {count_digits(text)}")

    common_word=most_common_word(text)

    if common_word:

        print(f"Самое частое слово: {common_word}")

    else:

        print("Текст не содержит слов")

if __name__ == "__main__":

    main()
