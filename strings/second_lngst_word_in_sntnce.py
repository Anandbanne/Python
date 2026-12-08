a=input().split()
lngst=0
s_lngst=0
lngst_word=-1
s_lngst_word=-1
for i in a:
    count=0
    for j in i:
        if j.isalpha():
            count+=1
    if count>lngst:
        s_lngst=lngst
        lngst=count
        s_lngst_word=lngst_word
        lngst_word=i
    elif count>s_lngst and count<lngst:
        s_lngst=count
        s_lngst_word=i
if s_lngst_word==-1:
    print("no second largest word in sentence")    
else:
    print(f"second_longest word is {s_lngst_word}:{s_lngst}")
    