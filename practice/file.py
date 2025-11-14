with open("example.txt","w") as f:
    f.write("Hello world \n")
    f.write("Good Morning")
with open("example.txt", "r") as f:
    print(f.read())
    f.seek(0)
    a=f.readlines()
    print(a)
    for i in a:
        print(i)

with open("example.txt", "a+") as f:
    f.write("\nwhats up")
    f.seek(0)
    print(f.read())
