n="153"
m=int(n)
digit=[int(i) for i in n]
length=len(digit)
total=sum(j** length for j in digit)
if total ==m:
    print("arm")
else:
    print("no")
