a=input()
seen=""
found=False
for i in a:
    if i ==" " or i in seen:
        continue
    freq=0
    for j in a:
        if j ==i:
            freq+=1
    seen+=i
    if freq==1:
        print(f"first non repeated char is {i}")
        found=True
        break
if not found:
    print("no non repeated character")