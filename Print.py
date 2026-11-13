nums = [1,4,9,16,25,36,49,64,81,100]
i = 0
x = int(input("Enter number to search: "))
while i < len(nums):
    if(nums[i] == x):
        print("Found at intex: ", i)
        break
    i += 1
    
else:
    print("Not found")
