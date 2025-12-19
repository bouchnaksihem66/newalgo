
sentence = input("Enter a sentence ending with a point: ")
length = 0
words = 0
vowels = 0
in_word = False
vowel_set = set('aeiouAEIOU')
i = 0
while i < len(sentence):
    char = sentence[i]
    length += 1
    if char == '.':
        break
    if char != ' ' and not in_word:
        words += 1
        in_word = True
    elif char == ' ':
        in_word = False
    if char in vowel_set:
        vowels += 1
    i += 1
print(f"Length of the sentence: {length}")
print(f"Number of words: {words}")
print(f"Number of vowels: {vowels}")
