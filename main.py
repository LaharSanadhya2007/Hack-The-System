
import random
import time
import os

GREEN = "\033[92m"
RED = "\033[91m"
CYAN = "\033[96m"
RESET = "\033[0m"

def slow_print(text, delay=0.03):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

os.system("cls" if os.name == "nt" else "clear")

print(GREEN + "=" * 45)
print("       HACK THE SYSTEM")
print("       SECURITY TERMINAL")
print("=" * 45 + RESET)

time.sleep(1)

slow_print("\n[+] Connecting to secure server...")
slow_print("[+] Bypassing firewall...")
slow_print("[+] Accessing security vault...")

time.sleep(1)

print(CYAN + "\nACCESS DENIED!")
print("A 3-DIGIT SECURITY CODE IS REQUIRED." + RESET)

secret = random.randint(100, 999)
attempts = 7

while attempts > 0:

    print(f"\nAttempts remaining: {attempts}")

    try:
        guess = int(input("Enter security code: "))

        if guess < 100 or guess > 999:
            print(RED + "Enter a 3-digit number!" + RESET)
            continue

        if guess == secret:
            print(GREEN)
            slow_print("ACCESS GRANTED!")
            slow_print("SYSTEM SUCCESSFULLY HACKED!")
            print("\n🏆 YOU ARE THE MASTER HACKER!")
            print(RESET)
            break

        elif guess < secret:
            print(CYAN + "HINT: The code is HIGHER!" + RESET)

        else:
            print(CYAN + "HINT: The code is LOWER!" + RESET)

        attempts -= 1

    except ValueError:
        print(RED + "Numbers only, hacker!" + RESET)

else:
    print(RED + "\nACCESS DENIED!")
    print("The secret code was:", secret)
    print(RESET)

print("\nConnection terminated.")
