import random

def game_win(user,computer):
    if(user == computer):
        return None
    
    #snake vs gun
    if user == "s" and computer == "g":
        return True
    if user == "g" and computer == "s":
        return False

    #water vs gun
    if user == "w" and computer == "g":
        return True
    if user == "g" and computer == "w":
        return False

    #water vs snake
    if user == "w" and computer == "s":
        return True
    if user == "s" and computer == "w":
        return False


rand_no = random.randint(1,3)
print("Computer's turn: Snake(s), Water(w), Gun(g)")

if rand_no == 1:
    computer = "s"
elif rand_no == 2:
    computer = "w"
else:
    computer ="g"

user = input("Your turn: Snake(s), Water(w), Gun(g)").lower()

result = game_win(user,computer) #returns True if u win , false for loose, None for draw
print(f"\n You choose:{user}")
print(f"\n Computer choose:{computer}")

if result is None:
    print("It is draw")

elif result:
    print('You win')

else:
    print("you loose")

