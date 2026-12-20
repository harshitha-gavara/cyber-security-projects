"""
Password Strength Checker
-------------------------
A beginner cybersecurity project that checks how strong a password is
based on length, character variety, and common weak patterns.

Run:  python3 password_strength_checker.py
"""

import re

COMMON_PASSWORDS = {
    "password", "123456", "123456789", "qwerty", "abc123",
    "password123", "admin", "letmein", "welcome", "iloveyou",
}


def check_password(password: str) -> tuple[int, list[str]]:
    """Return (score out of 5, list of feedback messages)."""
    score = 0
    feedback = []

    if password.lower() in COMMON_PASSWORDS:
        return 0, ["This is a very common password. Never use it."]

    if len(password) >= 12:
        score += 1
    else:
        feedback.append("Use at least 12 characters.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add lowercase letters.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add uppercase letters.")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Add numbers.")

    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        feedback.append("Add special characters like ! @ # $.")

    return score, feedback


def main() -> None:
    password = input("Enter a password to test: ")
    score, feedback = check_password(password)
    labels = ["Very Weak", "Weak", "Weak", "Medium", "Strong", "Very Strong"]
    print(f"Strength: {labels[score]} ({score}/5)")
    for tip in feedback:
        print("-", tip)


if __name__ == "__main__":
    main()
