# Q1
num = int(input("Enter any number:"))
if num % 2 == 0:
    print("This number is EVEN")
else:
    print("This number is ODD")

# Q2
total = 0
for i in range(5):
    number = int(input("Enter the Number:"))
    total = total + number
print("sum of 5 =", total)