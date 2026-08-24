secret = 32
a = 1

print("Guess A Number Between 1-50")

while a == 1:
    guess = int(input("Type A Number And See If You Get It Right:  "))
    b = guess - secret

    if guess <= 10 or guess >= 45:
        print("Ice Cold")
    elif guess <= 20 and guess > 10:
        print("Cold")
    elif guess >= 40 and guess < 45:
        print("Room Temp")
    elif guess <= 25 and guess > 20:
        print("Room Temp")
    elif guess >= 35 and guess < 40:
        print("Warm")
    elif guess < 30 and guess > 25:
        print("Warm")
    elif guess > 32 and guess < 35:
        print("Hot")
    elif guess == 30:
        print("Hot")
    a + 1

    if a == 5:
        break
