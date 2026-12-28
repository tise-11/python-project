def squared(number):
    newnumber=number * number
    return newnumber
number=int(input("what is the number?"))
area=3.14 * squared(number)
print (area)
side=int(input("what is the side length?"))
area=squared(side)
print (area)
def power(number,exponent):
    newnumber=(number ** exponent)
    return newnumber
number=int(input("what is the number?"))
volume=power(number,3)
print (volume)
