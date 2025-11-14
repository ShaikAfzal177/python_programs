number=28
result=[]
capital=[chr(i) for i in range(ord("A"),ord("Z")+1)]
while number>0:
    result.append(capital[(number-1)%26])
    number=number//26
result=result[::-1]
result="".join(result)
print(result)