
import random

number1=random.randint(1,100)
number2=random.randint(1,100)
number3=random.randint(1,100)
number4=random.randint(1,100)
number5=random.randint(1,100)
number6=random.randint(1,100)
number7=random.randint(1,100)
number8=random.randint(1,100)
number9=random.randint(1,100)
number10=random.randint(1,100)

numbers=[number1,number2,number3,number4,number5,number6,number7,number8,number9,number10]
score=0
print (numbers)
for num in numbers:
    if num > 50:
        score=score+1
print (score)
    