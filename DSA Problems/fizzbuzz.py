def fizzbuzz(n):
    Answer=[]
    for i in range(1,n+1):
        if i%3==0 and i%5 == 0:
          Answer.append("Fizzbuzz")
        elif i%3==0:
         Answer.append("Fizz")
        elif i%5 == 0:
            Answer.append("Buzz")
        else:
            Answer.append(str(i))
    return Answer
            
n = int(input("Enter a number: "))
print(fizzbuzz(n))