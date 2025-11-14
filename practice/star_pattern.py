n=5
for i in range(1,n+1):
    space=" "*(n-i)
    print(space+"*"*i)

rows = 5
# space = 0  # Only one space variable used
#
# Format 1: Left-Aligned Triangle
print("Format 1: Left-Aligned Triangle")
for i in range(1, rows + 1):
    print('* ' * i)
print()
#
# # Format 2: Right-Aligned Triangle
# print("Format 2: Right-Aligned Triangle")
for i in range(1, rows + 1):
    space = (rows - i)*2
    print(' ' * space + '* ' * i)
print()
#
# # Format 3: Centered Pyramid
# print("Format 3: Centered Pyramid")
for i in range(1, rows + 1):
    space = (rows - i)*2
    # print(' ' * space + '* ' * (i))
    print(" "*space+"* "*(2*i-1))
for j in range(rows,0,-1):
    space=(rows-(j-1))*2
    print(" "*space+"* "*(2*(j-1)-1))
#
# print("*******\n *****\n  ***\n   *")
# print(int("9+9"))