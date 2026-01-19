# analyzer/strength_checker.py
# Password Strength Analyzer for Security Auditing

import math
import re

def calculate_entropy(password):
    charset = 0
    if re.search(r"[a-z]", password):
        charset += 26
    if re.search(r"[A-Z]", password):
        charset += 26
    if re.search(r"[0-9]", password):
        charset += 10
    if re.search(r"[!@#$%^&*()_+=\-{}[\]:;\"'<>,.?/]", password):
        charset += 32

    if charset == 0:
        return 0

    entropy = len(password) * math.log2(charset)
    return round(entropy, 2)

def strength_level(entropy):
    if entropy < 40:
        return "WEAK"
    elif entropy < 60:
        return "MEDIUM"
    else:
        return "STRONG"

def analyze(password):
    print("\nPassword Analysis Report")
    print("-------------------------")
    print("Password Length:", len(password))
    print("Contains Lowercase:", any(c.islower() for c in password))
    print("Contains Uppercase:", any(c.isupper() for c in password))
    print("Contains Digits:", any(c.isdigit() for c in password))
    print("Contains Symbols:", any(c in "!@#$%^&*()_+=-" for c in password))

    entropy = calculate_entropy(password)
    print("Estimated Entropy:", entropy, "bits")

    level = strength_level(entropy)
    print("Strength Level:", level)

    print("\nRecommendations:")
    if level == "WEAK":
        print("- Increase password length (12+ characters)")
        print("- Use uppercase, lowercase, numbers, and symbols")
        print("- Avoid names, years, and dictionary words")
    elif level == "MEDIUM":
        print("- Add symbols or increase length")
        print("- Avoid predictable patterns")
    else:
        print("- Password strength is sufficient")
        print("- Maintain unique passwords per service")

if __name__ == "__main__":
    pwd = input("Enter password to analyze: ")
    analyze(pwd)
