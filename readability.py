def count_letters(s):
    letters = 0
    for i in range(len(s)):
        if s[i].isalpha():
            letters += 1
    return letters


def count_sentences(s):
    sentences = 0
    for i in range(len(s)):
        if s[i] == "." or s[i] == "?" or s[i] == "!":
            sentences += 1
    return sentences


def count_words(s):
    words = 1
    for i in range(len(s)):
        if s[i].isspace():
            words += 1
    return words


while True:
    text = input("Text: ")
    if not text == ("", " "):
        break
    else:
        print("Error")

num_letters = count_letters(text)
num_sentences = count_sentences(text)
num_words = count_words(text)

avg_letters = (num_letters / num_words) * 100
avg_sentences = (num_sentences / num_words) * 100

index = int(round(0.0588 * avg_letters - 0.296 * avg_sentences - 15.8))

if index > 0 and index < 16:
    print(f"Grade {index}")
elif index >= 16:
    print(f"Grade 16+")
elif index <= 0:
    print("Before Grade 1")
