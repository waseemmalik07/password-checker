import re


def error_check(password):
    """
    Runs a password through a bunch of validation rules and returns
    a list of error messages. If the list is empty, the password passed
    every check.
    """
    # make sure we're not dealing with None or some other weird input type
    if not isinstance(password, str):
        return ["Password must be a string."]

    errors = []

    # nothing to check if there's no password at all
    if len(password) == 0:
        errors.append("Password must not be empty.")
        return errors  # no point running the rest of the checks

    if len(password) < 8:
        errors.append("Password must be at least 8 characters long.")

    # cap the length too, mostly to stop someone pasting in a huge block of text
    if len(password) > 64:
        errors.append("Password must be no more than 64 characters long.")

    # needs at least one capital letter
    if not re.search(r"[A-Z]", password):
        errors.append("Password must contain at least one uppercase letter.")

    # needs at least one lowercase letter
    if not re.search(r"[a-z]", password):
        errors.append("Password must contain at least one lowercase letter.")

    # needs at least one number
    if not re.search(r"\d", password):
        errors.append("Password must contain at least one digit.")

    # needs at least one special character from this set
    if not re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>/?]", password):
        errors.append("Password must contain at least one special character.")

    # spaces and tabs cause too many issues (copy-paste errors, trailing
    # whitespace, etc.) so just block them outright
    if " " in password or "\t" in password:
        errors.append("Password must not contain spaces or tabs.")

    # something like "aaaa" or "1111" is too easy to guess
    if re.search(r"(.)\1{3,}", password):
        errors.append("Password must not repeat the same character 4 or more times in a row.")

    # block simple sequences like "abcde" or "12345" (checked in lowercase
    # so it also catches stuff like "ABCDE")
    if re.search(r"abcde|bcdef|cdefg|defgh|efghi|fghij|ghijk|hijkl|ijklm|jklmn|klmno|lmnop|mnopq|nopqr|opqrs|pqrst|qrstu|rstuv|stuvw|tuvwx|uvwxy|vwxyz|12345|23456|34567|45678|56789", password.lower()):
        errors.append("Password must not contain sequential characters like 'abcde' or '12345'.")

    return errors


def password_strength(password):
    """
    Gives a rough strength rating based on length and variety of
    character types used. Not super scientific, just a simple point
    system to give the user some feedback.
    """
    score = 0

    # longer passwords get extra points
    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1

    # one point for each character type that shows up
    if re.search(r"[A-Z]", password):
        score += 1

    if re.search(r"[a-z]", password):
        score += 1

    if re.search(r"\d", password):
        score += 1

    if re.search(r"[!@#$%^&*()_+\-=\[\]{};':\"\\|,.<>/?]", password):
        score += 1

    # turn the score into something more readable
    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    elif score == 5:
        return "Strong"
    else:
        return "Very Strong"


def main():
    password = input("Enter your password: ")

    errors = error_check(password)

    if errors:
        print("\nInvalid Password - your password does not meet the following conditions:")
        for error in errors:
            print(f"  - {error}")
    else:
        print("\n  Valid Password")

        print(f"\nStrength: {password_strength(password)}")


if __name__ == "__main__":
    main()