import random 
game_active = True
secret_num = str(random.randint(10, 20))

print("generate a num from 10 to 20")
print("the game end when you get 1 hero")

while game_active:
    pick = input("give me your best guess: ")
    if secret_num == pick:
        print("you win the game")
        print("the num was", secret_num)
        break
    else:
        print("your guess isn't quite try again: ")


