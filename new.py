def check_password(password):
    score = 0
    suggestions = []

    if len(password) >= 8:
        score += 1
    else:
        suggestions.append("Use at least 8 characters")

    if any(c.isupper() for c in password):
        score += 1
    else:
        suggestions.append("Add uppercase letters (A-Z)")

    if any(c.islower() for c in password):
        score += 1
    else:
        suggestions.append("Add lowercase letters (a-z)")

    if any(c.isdigit() for c in password):
        score += 1
    else:
        suggestions.append("Add numbers (0-9)")

    if any(c in "!@#$%^&*()" for c in password):
        score += 1
    else:
        suggestions.append("Add special characters (!@#$)")

    if score == 5:
        strength = "STRONG"
    elif score >= 3:
        strength = "MEDIUM"
    else:
        strength = "WEAK"

    return strength, score, suggestions

print("=" * 40)
print("   PASSWORD STRENGTH CHECKER")
print("=" * 40)

while True:
    password = input("\nEnter password (or 'quit' to exit): ")
    if password.lower() == 'quit':
        break

    strength, score, suggestions = check_password(password)
    print(f"\nScore: {score}/5")
    print(f"Strength: {strength}")

    if suggestions:
        print("\nHow to improve:")
        for s in suggestions:
            print(f"  -> {s}")
    else:
        print("\nPerfect password!")

print("\nGoodbye!")