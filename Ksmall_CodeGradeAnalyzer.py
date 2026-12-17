'''
Name: Kyle Small
Assignment: Code Grade Analyzer
Reflection:
    # Liked more simplicity of executing conditional statements
    # I didn't struggle with this assignment :(
    # You do a long compare between the scores. Using <= you can find out if firstTestScoreKS is the lowest score out
    # of the four scores. You then copy this logic for the other three scores.
    # AKA: I did what a for loop would do. 
    1. Python has try-catch blocks! Hooray!! Lets me handle 4 inputs at once instead of creating more if statements!
    2. Cool that there is a quick function to exit the program.
    3. The syntax is more readable and intuitive
'''
sNameKS = input("What is your name? ")

try:
    firstTestScoreKS = int(input("Enter test score 1 (whole number): "))
    secondTestScoreKS = int(input("Enter test score 2 (whole number): "))
    thirdTestScoreKS = int(input("Enter test score 3 (whole number): "))
    fourthTestScoreKS = int(input("Enter test score 4 (whole number): "))
except ValueError:
    print("Test scores must be whole numbers.")
    exit()

sDropLowestKS = input("Drop the lowest grade? (Y or N): ").upper()

if firstTestScoreKS < 0 or secondTestScoreKS < 0 or thirdTestScoreKS < 0 or fourthTestScoreKS < 0:
    print("Test scores must be greater than 0.")
    exit()

if sDropLowestKS != "Y" and sDropLowestKS != "N":
    print("Enter Y or N to Drop the Lowest Grade.")
    exit()

if sDropLowestKS == "Y":
    if firstTestScoreKS <= secondTestScoreKS and firstTestScoreKS <= thirdTestScoreKS and firstTestScoreKS <= fourthTestScoreKS:
        fAverageKS = (secondTestScoreKS + thirdTestScoreKS + fourthTestScoreKS) / 3
        
    elif secondTestScoreKS <= firstTestScoreKS and secondTestScoreKS <= thirdTestScoreKS and secondTestScoreKS <= fourthTestScoreKS:
        fAverageKS = (firstTestScoreKS + thirdTestScoreKS + fourthTestScoreKS) / 3
        
    elif thirdTestScoreKS <= firstTestScoreKS and thirdTestScoreKS <= secondTestScoreKS and thirdTestScoreKS <= fourthTestScoreKS:
        fAverageKS = (firstTestScoreKS + secondTestScoreKS + fourthTestScoreKS) / 3
        
    else:
        fAverageKS = (firstTestScoreKS + secondTestScoreKS + thirdTestScoreKS) / 3
else:
    fAverageKS = (firstTestScoreKS + secondTestScoreKS + thirdTestScoreKS + fourthTestScoreKS) / 4

if fAverageKS >= 90:
    sLetterGradeKS = "A"
elif fAverageKS >= 80:
    sLetterGradeKS = "B"
elif fAverageKS >= 70:
    sLetterGradeKS = "C"
elif fAverageKS >= 60:
    sLetterGradeKS = "D"
else:
    sLetterGradeKS = "F"

print(f"Name: {sNameKS}")
print(f"Average: {fAverageKS:.1f}")
print(f"Letter Grade: {sLetterGradeKS}")
