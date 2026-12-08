a=input().split()
shrtst=float("inf")
word=-1
for i in a:
    count=0
    for j in i:
        if j.isalpha():
            count+=1
    if count<shrtst:
        shrtst=count
        word=i
print(f"shortest word is {word}:{shrtst}")