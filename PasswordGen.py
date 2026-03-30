import random
import string
import pyperclip


print("Password Generator")

length = int(input("Enter Password Length:"))

letter = string.ascii_letters
number = string.digits
symbol = string.punctuation

password = []
password.append(random.choice(letter))
password.append(random.choice(number))
password.append(random.choice(symbol))

all_characters = letter + number + symbol

for i in range(length - 3):
    password.append(random.choice(all_characters))

random.shuffle(password)

final_password = "".join(password)

print("This is your password:", final_password)

pyperclip.copy(final_password)
print("Password copied to clipboard")

