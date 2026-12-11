import random
import time

from draw import draw_d6

# This prints the words one letter at a time
def print_dramatic_text(text: str, delay=0.1):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()


# This class keeps track of the player
class Player:
    def __init__(self, name):
        self.name = name
        self.stars = 0

    # Rolls a dice with the number of sides chosen
    def roll_dice(self, sides):
        return random.randint(1, sides)


# Start the game
print_dramatic_text("WELCOME TO THE PIZZA SHOP!")
print_dramatic_text("You are the owner of a pizza shop.")
print("Complete 3 challenges to earn a 5-star review!")

name = input("What is your name? ")

player = Player(name)

# Challenge 1: Take the order
print_dramatic_text("\nCHALLENGE 1: TAKE THE ORDER")
print_dramatic_text("A customer wants to order pizza.")
print("1. Cheese")
print("2. Pepperoni")
print("3. Pineapple")

order = input("Choose 1, 2, or 3: ")

if order == "1":
    print_dramatic_text("The customer loves cheese pizza!")
elif order == "2":
    print_dramatic_text("The customer is happy with pepperoni!")
elif order == "3":
    print_dramatic_text("The customer is surprised by pineapple!")
else:
    print_dramatic_text("The customer is confused by your order!")


# Challenge 2: Cook the pizza
print_dramatic_text("\nCHALLENGE 2: COOK THE PIZZA")
input("Press Enter to roll the dice to see how your pizza turns out!")

roll = player.roll_dice(6)
draw_d6(roll)

if roll <= 2:
    print_dramatic_text("The pizza is burnt!")
elif roll <= 4:
    print_dramatic_text("The pizza is okay!")
else:
    print_dramatic_text("The pizza is perfect!")


# Challenge 3: Customer review
print_dramatic_text("\nCHALLENGE 3: CUSTOMER REVIEW")
print_dramatic_text("The customer is rating your pizza shop!")

customer_rating = random.randint(0, 5)
player.stars += customer_rating

print_dramatic_text("Your customer gave you " + str(player.stars) + " stars!")

if player.stars <= 2:
    print_dramatic_text("Bad review! Better luck next time.")
elif player.stars <= 4:
    print_dramatic_text("Good job! The customer liked your shop!")
else:
    print_dramatic_text("5 STARS! You have the best pizza shop!")


# End of the game
print_dramatic_text("\nTHANK YOU FOR PLAYING!!")
print_dramatic_text("Goodbye " + player.name + "!")
