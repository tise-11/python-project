def conversion(cm):
    metre=cm / 100
    return metre
def conversion2(km):
    metre=km * 1000
    return metre
def conversion3(mm):
    metre= mm / 1000
    return metre
def conversion4(cm):
    kilometre=cm / 100000
    return kilometre
def conversion5(mm):
    kilometre=mm / 1000000
    return kilometre

while True:
    options=input("option1=cm to m,option2=km to m,option3=mm to m,option4=cm to km,option5=mm to km,option6=exit") 
    if options == "option1":
        centimetre=int(input("what is the centimetre number?"))
        m=conversion(centimetre)
        print (m)
    elif options == "option2":
        kilometre=int(input("what is the kilometre number?"))
        m=conversion2(kilometre)
        print (m)
    elif options == "option3":
        millimetre=int(input("what is the millimetre number?"))
        m=conversion3(millimetre)
        print (m)
    elif options == "option 4":
        centimetre=int(input("what is the centimeter number?"))
        km=conversion4(centimetre)
        print (km)
    elif options == "option 5":
        millimetre=int(input("what is the millimetre number?"))
        km=conversion5(millimetre)
        print (km)
    elif options == "option 6":
        break

