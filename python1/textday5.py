# Lists in Python
# list
nums = [5, 10, 15, 20]

print("Number is:", nums[0])
print("Number is:", nums[-1])

# loop on list

nums = [2, 4, 6, 8]
for n in nums:
    print("num is:", n)

list = [10, 20, 30, 40, 50]
total = 0

for l in list:
    total = total + l
    print("Sum of all numbers:", total)

# List operations + logic building

nums = [10, 20, 30]
print(f"length of list is: {len(nums)}")

list = [1, 2, 3, 4, 5]
total = 0
for l in list:
    total += l
    
print("sum of all number is :", total)
print("length of list is :", len(nums))    

list.append(6)
print("updated list are:", list)