s="()[]{}"
list_a=[]
for i in range(len(s)):
    if list_a==[]:
        list_a.append(s[i])
    elif (list_a[-1]=="[" and s[i]=="]") or  (list_a[-1]=="{" and s[i]=="}") or ( list_a[-1]=="(" and s[i]==")"):
        list_a.pop()
    else:
        list_a.append(s[i])
print(list_a==[])