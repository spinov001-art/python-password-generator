"""
Password Generator — Generate secure passwords from the command line.
Zero dependencies — pure Python stdlib.

Usage:
    python password_generator.py
    python password_generator.py --length 20 --count 5
    python password_generator.py --no-symbols --length 16
"""

import secrets
import string
import sys


def generate_password(length=16, use_upper=True, use_lower=True, 
                      use_digits=True, use_symbols=True, exclude=""):
    chars = ""
    required = []
    
    if use_lower:
        chars += string.ascii_lowercase
        required.append(secrets.choice(string.ascii_lowercase))
    if use_upper:
        chars += string.ascii_uppercase
        required.append(secrets.choice(string.ascii_uppercase))
    if use_digits:
        chars += string.digits
        required.append(secrets.choice(string.digits))
    if use_symbols:
        symbols = "!@#$%^&*()-_=+[]{}|;:,.<>?"
        chars += symbols
        required.append(secrets.choice(symbols))
    
    chars = "".join(c for c in chars if c not in exclude)
    
    remaining = length - len(required)
    password = required + [secrets.choice(chars) for _ in range(max(0, remaining))]
    
    # Shuffle using Fisher-Yates
    for i in range(len(password) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        password[i], password[j] = password[j], password[i]
    
    return "".join(password)


def check_strength(password):
    score = 0
    if len(password) >= 12: score += 1
    if len(password) >= 16: score += 1
    if any(c.isupper() for c in password): score += 1
    if any(c.islower() for c in password): score += 1
    if any(c.isdigit() for c in password): score += 1
    if any(c in "!@#$%^&*()-_=+[]{}|;:,.<>?" for c in password): score += 1
    
    levels = {0: "Very Weak", 1: "Weak", 2: "Fair", 3: "Good", 4: "Strong", 5: "Very Strong", 6: "Excellent"}
    return levels.get(score, "Excellent")


if __name__ == "__main__":
    length = 16
    count = 1
    use_symbols = True
    
    for i, arg in enumerate(sys.argv):
        if arg == "--length" and i + 1 < len(sys.argv):
            length = int(sys.argv[i + 1])
        if arg == "--count" and i + 1 < len(sys.argv):
            count = int(sys.argv[i + 1])
        if arg == "--no-symbols":
            use_symbols = False
    
    for _ in range(count):
        pw = generate_password(length=length, use_symbols=use_symbols)
        strength = check_strength(pw)
        print(f"  {pw}  [{strength}]")
