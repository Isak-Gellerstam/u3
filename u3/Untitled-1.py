try:
    hight = float(input(f"skrin in din längd i centimerter :"))
    if hight >=150:
        print(f"du är tilräkligt lån för att åka")
    else :
        print (f"du är inte lång nog för att åka") 
except: 
    print (f"du måste skriv en sifra")

try:
    hight = float(input(f"skriv din längd i meter:"))
    wight = float(input(f"skriv din vikt i kg:"))
    bmi = wight / (hight**2)
    print(f"din BMI är :{bmi}")
except: 
    print ("du måste skriv en sifra")

try:
    r = float(input(f"skriv radien av cirken :"))
    arean = r*r*3.14 
    print(f"arean på cirken är {arean}")
except:
    print(f"skriv sifror")

import random
die = random.randint(1,6)
print(f"{die}")

import random
try:
    dice =int(input(f"skriv antalet täning kast :"))
    for i in range(1, dice+1):
        number = random.randint(1,6)
        print(f"täning kast {i}fick {number}")
except:
    print(f"skriv en FACKING sifra din IDIOT")