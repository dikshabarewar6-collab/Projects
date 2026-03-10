# Name input + greeting program
name = input("Enter your name: ")
print("Hello", name, "Welcome!")


# Even/Odd program
num = int(input("Enter a number: "))
if num % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

# Age Eligibility Program
age = int(input("Enter a number: "))
if age >= 18:
    print("You can vote")
else :
    print("You cannot vote")


# Addition of two number    
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
sum = (a + b)
print("Sum is:", sum)