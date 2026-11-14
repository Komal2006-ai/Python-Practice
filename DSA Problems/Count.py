#How many number are smaller then the Current number
def CountList(list):
    L=[]
    for i in list:
        count=0
        for j in list:
            if(i>j):
                count +=1
        L.append(count)
    
    return L

n = int(input("Enter size: "))

list = []

for i in range(n):
    x = int(input("Enter number: "))
    list.append(x)

print(CountList(list))

        

            
            