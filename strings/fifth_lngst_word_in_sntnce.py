a=input().split()
lngst=0
s_lngst=0
t_lngst=0
f_lngst=0
fi_lngst=0
lngst_word=""
s_lngst_word=""
t_lngst_word=""
f_lngst_word=""
fi_lngst_word=""
for i in a:
    count=0
    for j in i:
        if j.isalpha():
            count+=1
    if count>lngst:
        fi_lngst=f_lngst
        f_lngst=t_lngst
        t_lngst=s_lngst
        s_lngst=lngst
        lngst=count
        fi_lngst_word=f_lngst_word
        f_lngst_word=t_lngst_word
        t_lngst_word=s_lngst_word
        s_lngst_word=lngst_word
        lngst_word=i
    elif count>s_lngst and count<lngst:
        fi_lngst=f_lngst
        f_lngst=t_lngst
        t_lngst=s_lngst
        s_lngst=count
        fi_lngst_word=f_lngst_word
        f_lngst_word=t_lngst_word
        t_lngst_word=s_lngst_word
        s_lngst_word=i
    elif count>t_lngst and count<s_lngst and count<lngst:
        fi_lngst=f_lngst
        f_lngst=t_lngst
        t_lngst=count
        fi_lngst_word=f_lngst_word
        f_lngst_word=t_lngst_word
        t_lngst_word=i
    elif count>f_lngst and count<s_lngst and count<lngst and count<t_lngst:
        fi_lngst=f_lngst
        f_lngst=count
        fi_lngst_word-f_lngst_word
        f_lngst_word=i
    elif count>fi_lngst and count<s_lngst and count<lngst and count<t_lngst and count<f_lngst:
        fi_lngst=count
        fi_lngst_word=i
if fi_lngst_word=="":
    print("no fifth largest word in sentence")    
else:
    print(f"fifth_longest word is {fi_lngst_word}:{fi_lngst}")