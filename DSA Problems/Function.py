number=[1,-2,0,1,-1]
sum=0
count=0
for i in range(len(number)):
    if number[i]>0:
        count+=1
        sum+=number[i]
        
print(count)
print(sum)
    