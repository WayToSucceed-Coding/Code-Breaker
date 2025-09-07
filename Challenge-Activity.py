import random
import time
import sys

secret_code = random.randint(100, 999)
max_attempts = 3
time_limit = 30

print("Welcome to Code Breaker!")
print("Guess the secret 3-digit code.")
print("You have 3 attempts and 30 seconds.\n")

start_time = time.time()
attempts = 0

while attempts < max_attempts:
      
    current_time = time.time()
    elapsed_time = current_time - start_time

    if elapsed_time > time_limit:
        print("Time’s up! You failed to crack the code.")
        sys.exit()

    guess = input("Enter your 3-digit guess: ")

    if guess == str(secret_code):
        print("Code cracked! Access granted.")
        break
    else:
        print("Incorrect code. Try again.")
        attempts += 1

if attempts == max_attempts and guess != str(secret_code):
    print(f"Out of attempts. The correct code was {secret_code}.")
    sys.exit()
