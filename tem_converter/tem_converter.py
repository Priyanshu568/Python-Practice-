def celsius_to_fehrenheit(Value):
    try:
        val= float(Value)
        return (val * 9/5)+32
    except ValueError:
        raise ValueError("Input Must Be A Valid Number.")


while True:
    try:
        temp = input (" Celsius : ")
        fahrenheit = celsius_to_fehrenheit(temp)
        print(f"{fahrenheit:.1f}\u00b0F")
        break
    except ValueError:
        print("Invalid input. Please enter a number.")


