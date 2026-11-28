
listofitems=[]

while True:
    options=input("option1=add,option2=remove,option3=view,option4=change,option5=stop")

    if options == "option1":
        add=input("what are you adding? ")
        listofitems.append(add)
    elif options == "option2":
        remove=input("what is being removed? ")
        listofitems.remove(remove)
    elif options == "option3":
        for items in (listofitems):
            print(items)
    elif options == "option4":
        change=input("what is being changed? ")
        listofitems.remove(change)
        replace=input("what is the replacement? ")
        listofitems.append(replace)
    elif options == "option5":
        break
    else:
        print ("unavailable")


