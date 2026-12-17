'''
Name: Kyle Small
Assignment: Temp Converter
Reflection:
    # Liked more simplicity of executing conditional statements
    # I didn't struggle with this assignment :(
    # If else statements involve 1 condition and 1 default condition, while
    # elif statements involve multiple conditions and 1 default condition. I used both
    1. No need to import math to round things out! Hooray f strings!
    2. We love indenting instead of using brackets
    3. The syntax is more readable and intuitive
'''

fTempKS = float(input("What is the temperature?"))
sDegreeKS = input("What is the degree? (C or F): ").upper()

if sDegreeKS == "C":
    if fTempKS > 100:
        print("Temperature is too high!!")
    fTempKS = (fTempKS * 9/5) + 32
    print(f"The temperature is {fTempKS:.1f} degrees Fahrenheit.")
elif sDegreeKS == "F":
    if fTempKS > 212:
        print("Temperature is too high!!")
    fTempKS = (fTempKS - 32) * 5/9
    print(f"The temperature is {fTempKS:.1f} degrees Celsius.")
else:
    print("Invalid input. Please enter 'C' or 'F'.")