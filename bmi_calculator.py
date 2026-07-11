"""
🧮 BMI Calculator

Author: Kaushik Mohanty
Language: Python 3

Description:
A beginner-friendly Python console application that calculates
Body Mass Index (BMI) using a user's weight (kg) and height (feet).
The program converts height from feet to meters, calculates BMI
using the standard formula, and classifies the result into one
of the following categories:
- Underweight
- Healthy Weight
- Overweight
- Obese
"""

name = input("Enter your name: ")

weight = float(input("Enter your weight (kg): "))
height = float(input("Enter your height (feet): "))

BMI = weight / ((height * 0.3048)*(0.3048 * height))

print(BMI)
if BMI < 18.5:
  print(name,", you are underweight")
elif BMI < 24.9:
  print(name,", you are healthy Weight")
elif BMI < 29.9:
  print(name,", you are overweight")
else:
  print(name,", you are obese")

