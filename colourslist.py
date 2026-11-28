

listofcolours= ['blue', 'green' ,'yellow']

print (listofcolours)

addortakeawayfromlist=input("what color do you want to add to the list")

listofcolours.append(addortakeawayfromlist)

print(listofcolours)

takeawayfromlist=input("what colour do you want to take away from the list?")

listofcolours.remove(takeawayfromlist)

print(listofcolours)

for i in range(len(listofcolours)):
    print (listofcolours[i])
for colours in listofcolours:
    print (colours)

