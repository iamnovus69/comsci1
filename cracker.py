
import getpass
import re

password = getpass.getpass("Enter password to test: ")

score = 0

if len(password) >= 15:
    score += 2
elif len(password) >= 10:
    score += 1

if re.search(r"[A-Z]", password):
    score += 1

if re.search(r"[a-z]", password):
    score += 1

if re.search(r"[0-9]", password):
    score += 1

if re.search(r"[^a-zA-Z0-9]", password):
    score += 1

if score >= 5:
    print("Good password characteristics")
elif score >= 3:
    print("Could be stronger")
else:
    print("Weak password characteristics")