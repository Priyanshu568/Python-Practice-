def check_password(password):
    has_digit = False
    has_upper = True
    for char in password :
        if char.isdigit():
            has_digit=True
        if char.isupper():
            has_upper= True

    if len(password)<8:
        print("Password Must Be 8 Characters Long")
    if not has_digit :
        print("Password Must Contain At Least One Digit")
    if not has_upper :
        print("Password Must Contain At Least One Upper Case")

while True :
    user_Input = input("Enter a Password:")
    if user_Input.lower() == "exit":
        break
    check_password(user_Input)
    print("PassWord is Saved Successfully !")