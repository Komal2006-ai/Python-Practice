words = input().split()
target = input()
count = 0
for i in range(len(words)):
    if words[i] == target:
        count+=1
print(count)
    