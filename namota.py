import random

secret = random.randint(1, 20)
attempts = 0

print("1 theke 20 er moddhe ekti gopon songkha dhora hoyeche!")

while True:
    guess = int(input("Apnar onuman likhun: "))
    attempts += 1

    if guess < secret:
        print("Choto hoyeche! Arektu boro songkha din.")
    elif guess > secret:
        print("Boro hoyeche! Arektu choto songkha din.")
    else:
        print(f"Ovinondon! Apni {attempts} bare sothik songkha ({secret}) dhorechen!")
        break

