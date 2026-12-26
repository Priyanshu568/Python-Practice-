def convert(fraction):
    x,y = fraction.split("/")
    percentage = round(int(x)/int(y)*100)
    if percentage>100:
        raise ValueError
    return percentage


while True :
    try:
        sample = input("Fraction: ")
        percentage = convert(sample)
        print (f"{percentage}%")
        break
    except (ValueError,ZeroDivisionError):
        pass 

    