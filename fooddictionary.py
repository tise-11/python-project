foods={}
while True:
    options=input("option 1= see dictionary, option 2= add something to dictionary, option 3=remove something from dictionary, option 4=change something in dictionary, option 5=exit")
    if options == "option 1":
        for key,value in foods.items():
            print(key,value)
    elif options == "option 2":
        addingkey=input("what key are you adding? ")
        addingvalue=input("what value are you adding? ")
        foods.update({addingkey:addingvalue})
    elif options == "option 3":
        removal=input("what are you removing?")
        print (foods.pop(removal))
    elif options == "option 4":
        change=input("what key's value are you changing?")
        replacement=input("what are you changing it to?")
        print (foods.update({change:replacement}))
    elif options == "option 5":
        break
    else:
        print("not available")
        
