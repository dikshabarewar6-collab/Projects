# Q1
num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even num:", num)
else:
    print("Odd num:", num)

# Q2
num = int(input("Enter a marks:"))
if 90 <= num <= 100 :
    print("Grade A")
elif 75 <= num <= 89 :
    print("Grade B")
elif 50 <= num <= 74 :
    print("Grade C")
else :
    print("Fail")

#Q3
a = int(input("Enter first number:"))
b = int(input("Enter second number:"))
c = int(input("Enter third number:"))

if a>b and a>c :
    print("Largest number is: ", a)
elif b>a and b>c :
    print("Largest number is: ", b)
else :
    print("Largest number is :", c)