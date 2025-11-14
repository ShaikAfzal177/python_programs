
title="AA"
value=0
for i,j in enumerate(reversed(title)):
    digit=ord(j)-64
    value+=digit*26**i
print(value)
