def OddCount(low,high):
    return (high+1)//2 - (low//2)
    
low = int(input("Enter low value: "))
high = int(input("Enter high value: "))
print("Count = ",OddCount(low,high))

        