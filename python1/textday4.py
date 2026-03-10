# # strings
# text = "Python"
# print(text[0])

# # string slicing
# word = "Programming"
# print(word[0:4])    #prog
# print(word[3:7])    #gram
# print(word[:6])     #progra
# print(word[6:])     #ming


# #loop on string
# for ch in "AI":
#     print(ch)

# text = input("Enter a string: ")
# print("Length of string is:", len(text))

# print("REVERSE PROGRAM RUNNING")
# text = input("Enter a string:")
# for i in range(len(text)-1, -1, -1):
#     print(text[i], end=" ")


# text = input("Enter a string: ")
# print(text[::-1])    


text = input("Enter a string:")
count = 0
text = text.lower()

for ch in text :
    if ch in "aeiou":
        count += 1
print("Vowels count:", count)         

text = input("Enter a string: ")
count = 0
alphabets = 0
digits = 0
special = 0

for ch in text:
    if ch.isalpha():
        alphabets += 1
    elif ch.isdigit():
        digits += 1 
    else :
        special += 1 
print("Alphabets: ",alphabets,";", "Digits:", digits, ";","Special characters:", special)             