def conversion(h):
    minute=h * 60
    return minute
def conversion2(m):
    second=m * 60
    return second
def conversion3(s):
    hour=s / 3600
    return hour
while True:
    options=input("option1= hours to minutes, option2= minutes to seconds, option3= seconds to hours, option4= end: ")
    if options == "option1":
        hour=int(input("what is the number of hours? "))
        m=conversion(hour)
        print (m)
    elif options == "option2":
        minute=int(input("what is the number of minutes? "))
        s=conversion2(minute)
        print (s)
    elif options == "option3":
        second=int(input("what is the numnber of seconds? "))
        h=conversion3(second)
        print (h)
    elif options == "option4":
        break
    else:
        print ("not available") 