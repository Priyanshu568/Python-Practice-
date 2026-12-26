def is_palindrome(word):
    word=word.replace(" ","").lower()
    return word == word [ ::-1]

while True :
    word = input ("Enter a word:")
    if word.lower()== "exist":
        break
    if is_palindrome(word):
        print("It's a Palindrome !")
    else:
        print("It's not a Palindrome !")