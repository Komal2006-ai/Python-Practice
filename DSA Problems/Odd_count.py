def OddCount(low,high):
    count = 0
    for i in range(low,high+1):
        if i%2==0:
            continue
        else:
            count +=1 
    return count
    
low = int(input("Enter low value: "))
high = int(input("Enter high value: "))
print("Count = ",OddCount(low,high))

        