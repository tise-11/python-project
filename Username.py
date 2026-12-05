import random
name=input("enter your full name: ").split()
print (name)
firstname=name[0]
lastname=name[-1]
specialcharacters=['*','%','&','$','@','£','^','!','+']
randomcharacter=random.choice(specialcharacters)
print (firstname[0:3]+randomcharacter+lastname[-3:])
randomcharacter2=random.choice(specialcharacters)
randomnumber=random.randint(10,1000)
print (firstname[0:3]+randomcharacter2+lastname[0:3]+str(randomnumber))
randomcharacter3=random.choice(specialcharacters)
randomnumber2=random.randint(10,1000)
print (firstname[0::3]+randomcharacter3+lastname[0::4]+str(randomnumber2))