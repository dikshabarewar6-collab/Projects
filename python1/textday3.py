# Patterns, Loop Mastery
# concept1: Nested Loop
for i in range(3):
    for j in range(5):
        print("diksha", end=" ")
    print()

# single loop, 5 times print
for i in range(1):
    for j in range(5):
        print("*")
    print()

# square pattern
for i in range(5):
    for j in range(5):
        print("*", end=" ")
    print()
    
# right angle triangle
for i in range(1, 6):
    for j in range(i):
        print("*", end=" ")
    print()    


# number pattern
for i in range(1, 6):
    for j in range(1, i+1):
        print(j, end=" ")
    print()