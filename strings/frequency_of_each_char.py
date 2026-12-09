a=input().lower()
seen=""
for i in a:
    if i ==" " or i in seen:
        continue
    count=0
    for j in a:
        if j == i:
            count+=1
    print(i,count)
    seen+=i