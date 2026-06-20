# Password Checker

A command-line tool that validates a password against a set of rules and rates its strength.

Built in Python using the `re` (regex) module — no external libraries needed.

---

## How to Run

```bash
python password_checker.py
```

You will be prompted to enter a password. The tool will tell you:
- Whether the password is valid
- Which rules it failed (if any)
- Its strength rating: Weak, Medium, Strong, or Very Strong

---

## Validation Rules

| Rule | Detail |
|------|--------|
| Minimum length | At least 8 characters |
| Maximum length | No more than 64 characters |
| Uppercase letter | At least one A–Z |
| Lowercase letter | At least one a–z |
| Digit | At least one 0–9 |
| Special character | At least one of `!@#$%^&*()` etc. |
| No whitespace | Spaces and tabs not allowed |
| No repeated characters | e.g. `aaaa` or `1111` not allowed |
| No sequential characters | e.g. `abcde` or `12345` not allowed |

---

## Strength Rating

Strength is scored based on length and character variety:

| Score | Rating |
|-------|--------|
| 0 – 2 | Weak |
| 3 – 4 | Medium |
| 5     | Strong |
| 6     | Very Strong |

A password can be **invalid** but still receive a strength rating — the two checks are independent.

---

## Example Output

**Invalid password:**
```
Enter your password: hello

Invalid Password - your password does not meet the following conditions:
  - Password must be at least 8 characters long.
  - Password must contain at least one uppercase letter.
  - Password must contain at least one digit.
  - Password must contain at least one special character.

Strength: Weak
```

**Valid password:**
```
Enter your password: Hello123!xyz

Valid Password

Strength: Very Strong
```

---

## Running the Tests

```bash
python test_password_checker.py
```

The test file covers 23 cases including:
- Basic valid/invalid passwords
- Boundary lengths (exactly 8 chars, 65 chars)
- Each character class check individually
- Whitespace (spaces and tabs)
- Repeated characters (`aaaa`, `1111`)
- Sequential characters (`abcde`, `12345`)
- Non-string input (`None`, integers)
- All four strength ratings

---

## Project Structure

```
password_checker.py       # Main script
test_password_checker.py  # Test cases
README.md                 # This file
```

---

## What I Learned

- Using Python's `re` module for pattern matching across different rule types
- Writing defensive code that handles unexpected input like `None` or integers
- Separating validation logic from the main I/O function so the checking logic could be tested on its own
- Writing tests to cover edge cases (boundaries, bad input types) instead of just typical passwords

---

## Possible Future Improvements

- Catch descending sequential patterns (`zyxwv`, `98765`)
- Catch common keyboard walk patterns (`qwerty`, `asdfgh`)
- Compare the rule-based strength score against a known estimator like [zxcvbn](https://github.com/dropbox/zxcvbn) to see how it holds up