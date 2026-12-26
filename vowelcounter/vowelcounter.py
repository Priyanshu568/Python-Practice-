def count_letters(word):
    vowels = "aeiouAEIOU"
    vowel_count = 0
    consonants_count = 0
    for char in word :
        if char in vowels :
            vowel_count += 1
        else:
            consonants_count += 1
    print(f"vowels : {vowel_count}, consonants : {consonants_count}")

while True:
    user_input = input("Enter a sentence :")
    if user_input.lower()== "exit" :
        break
    count_letters(user_input)