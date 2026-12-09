a=input().lower()
seen=""
found=False
for i in a:
    if i == " ":
        continue
    if i in seen:
        print(f"first repeated character {i}")
        found=True
        break
    seen+=i
if not found:
    print("no repeated character")