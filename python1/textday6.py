# lists
# num = []
# for i in range(5):

# print("List is:", num)

# nums = [1, 2, 3, 4, 5, 6]
# odd_nums = []
# for n in nums:
#     if n % 2 != 0:
#         odd_nums.append(n)   
#     print("odd number:", odd_nums)

# nums = [1, 8, 5, 7, 4]
# min_num = nums[0]
# for n in nums:
#     if n < min_num:
#         min_num = n
# print("Minimum number is:", min_num)        

# for n in range(1, 11):
#     print(n)

# for n in range(0, 21):
#     if n % 2 == 0:
#         print(n)
total = 0
for i in range(1, 11):
    
    total += i
print("Sum is: ", total)    

num = int(input("Enter a number:"))
for i in range(1, 11):
    print(num, "x", i, "=", num * i)