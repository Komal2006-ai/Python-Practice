#Count the Digits that divide a number
def Divide(n):
    temp=n
    count = 0
    while temp>0:
        r=temp%10
        if r!=0 and n%r==0:
            count += 1
        temp //=10
    return count
        
n=int(input("Enter a number: "))
print("count = ",Divide(n))