with open("abc.txt","r") as file:
    data=file.read()
    print (data)
with open("abc.txt","w") as file:
    file.write("green")
with open("abc.txt","a") as file:
    file.write("red")

