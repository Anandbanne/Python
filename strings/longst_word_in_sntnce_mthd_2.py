a=input().split()
longest=0
word=-1
for i in a:
    count=0
    for j in i:
        if j.isalpha():
            count+=1
    if count>longest:
        longest=count
        word=i
print(f"longest word is {word}:{longest}")