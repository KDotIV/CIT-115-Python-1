"""
Name: Kyle Small
Assignment: Planetary Weights
Reflections:
1. I liked this assignment helped understand formatting with f-strings.
2. :< allowed me to left align and keep a 10-char padding, and not shift the results
while :> allowed me to keep the numbers aligned to the right, so numbers are uniformed.
3.
 a. Learned that python has a way to use var expressions like in other languages; Like C# $, SQL @, etc.
 b. Once you treat padding/alignment like a graph, it makes it easier to visualize how the output will look
 c. Casting/Converting datatypes is more straight forward compared to other languages.
"""


FMERCURY = 0.38;
FVENUS = 0.91;
FMOON = 0.165;
FMARS = 0.38;
FJUPITER = 2.34;
FSATURN = 0.93;
FURANUS = 0.92;
FNEPTUNE = 1.12;
FPLUTO = 0.066;

sEarthName = input("What is your name? ")
fEarthWeight = float(input("What is your current weight? "))

print(f"Hi {sEarthName}, your weight on other planets would be:")
print(f"{'Mercury:':<10}{fEarthWeight * FMERCURY:>10.2f}")
print(f"{'Venus:':<10}{fEarthWeight * FVENUS:>10.2f}")
print(f"{'Moon:':<10}{fEarthWeight * FMOON:>10.2f}")
print(f"{'Mars:':<10}{fEarthWeight * FMARS:>10.2f}")
print(f"{'Jupiter:':<10}{fEarthWeight * FJUPITER:>10.2f}")
print(f"{'Saturn:':<10}{fEarthWeight * FSATURN:>10.2f}")
print(f"{'Uranus:':<10}{fEarthWeight * FURANUS:>10.2f}")
print(f"{'Neptune:':<10}{fEarthWeight * FNEPTUNE:>10.2f}")
print(f"{'Pluto:':<10}{fEarthWeight * FPLUTO:>10.2f}")
