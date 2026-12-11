import random
import time

from draw import draw_d6

def print_dramatic_text(text: str, delay=0.1):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

print_dramatic_text("WELCOME TO THE PIZZA SHOP!")
print_dramatic_text("You are the owner of a pizza shop.")
print("Complete 3 challenges to earn a 5-star review!")
name = input("What is your name? ")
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
print_dramatic_text("\nCHALLENGE 2: Cook The Pizza")
input("Press Enter to roll the dice to see how your pizza turns out!")
roll = random.randint(1, 6)
draw_d6(roll)
if roll <= 2:
    print_dramatic_text("The pizza is burnt!")
elif roll <= 4:
    print_dramatic_text("The pizza is okay!")
else:
    print_dramatic_text("The pizza is perfect!")
print_dramatic_text("\nCHALLENGE 3: CUSTOMER REVIEW")
print_dramatic_text("The customer is rating your pizza shop!")
rating = random.randint(1, 5)
print_dramatic_text("Your customer gave you " + str(rating) + " stars!")
if rating <= 2:
    print_dramatic_text("Bad review! Better luck next time.")
elif rating <= 4:
    print_dramatic_text("Good job! The customer liked your shop!")
else:
    print_dramatic_text("5 STARS! You have the best pizza shop!")
print_dramatic_text("\nTHANK YOU FOR PLAYING!!")
print_dramatic_text("Goodbye " + name + "!")
