n="1010"
digit=0
for i,j in enumerate(reversed(n)):
    digit+=int(j)*2**i
print(digit)