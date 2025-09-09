print("Welcome to the BMI Calculator")
h=float(input("Enter your height in cm: "))
w=float(input("Enter your weight in kilogram: "))
BMI=w/(h/100)**2

print("Your BMI is", BMI)

if BMI<=18.84:
    print("You are underweight")
elif BMI<=24.9:
    print("You are healthy")
elif BMI<=29.9:
    print("You are overweight")
elif BMI<=34.9:
    print("You are severly overweight")
elif BMI<=39.9:
    print("You are obese")
else:
    print("You are severly obese")


