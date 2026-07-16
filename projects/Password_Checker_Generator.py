import re
def check_password_strength(password):
    score = 0
    if len(password) >= 8:
        score += 1
    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"[0-9]", password):
        score += 1
    if re.search(r"[!@#$%^&*()-_<>?/]"):
        score += 1
    
    if score <= 2:
        password_strength = "Weak"
    if score == 3 or score == 4:
        password_trength = "Medium"
    else:
        password_strength = "Strong"
    print(f'\nPassword Strength: {strength}')

check_password_strength()