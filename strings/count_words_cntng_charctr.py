a=input().lower().split()
trgt=input().lower()
count=0
for i in a:
    found =False
    
    for j in i:
        if j==trgt:
            found=True
            break
    if found:
        count+=1
print(f"count of words {count}")