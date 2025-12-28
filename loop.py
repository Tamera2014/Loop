import random
import time

secret = random.randint(1, 10)
time_limit = 10 # seconds
start = time. time()

print("* TIMED GUESSING GAME")
print("Guess the number between 1 and 10")
print(f"You have {time_limit} seconds!\n")

while True: 
    try:
      guess = int(input("Your guess: "))
      if guess == secret:
          print("{ Correct! You won!")
          break
      elif guess < secret:
          print("1 Too low!")
      else:
          print("! Too high!")

      if time.time() - start > time_limit:
          print("\n TIME UP!")
          print("The number was:", secret)
          break
    except ValueError:
      print("+Enter a valid number!")