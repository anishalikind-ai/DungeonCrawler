# coins = 0

# while coins <= 10:
#     print(f"You have {coins} coins")
#     coins += 1

# cookies = 10
# while cookies > 0:
#     print(f"I ate a cookie. I have {cookies} cookies left")
#     cookies -= 1

# number = 0

# if number > 0:
#     print(f"{number} is positive")
# elif number == 0:
#     print(f"{number} is 0")
# else:
#     print(f"{number} is negative")

import random

random_number = random.randint(1, 10)

user_number = int(input("Guess the number from 1 to 10 : "))

if user_number == random_number:
    print("You win!")
else:
    print(f"Better luck next time. The number was {random_number}")