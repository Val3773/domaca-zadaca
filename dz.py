import random
broj = random.randint(0,3)
unos = int(input("Unesite broj od 0 do 3: "))
if unos == broj:
    print("POBJEDA")
else:
    print("PORAZ")