from Password_checker import error_check, password_strength

passed = 0
failed = 0

def test(label, password, expect_valid, expect_strength=None):
    global passed, failed
    errors = error_check(password)
    is_valid = len(errors) == 0
    strength = password_strength(password) if isinstance(password, str) else None

    ok = is_valid == expect_valid
    if expect_strength:
        ok = ok and (strength == expect_strength)

    status = "PASS" if ok else "FAIL"
    if ok:
        passed += 1
    else:
        failed += 1

    print(f"[{status}] {label}")
    if not ok:
        print(f"       expected valid={expect_valid}, got valid={is_valid}")
        if expect_strength:
            print(f"       expected strength={expect_strength}, got strength={strength}")
        if errors:
            for e in errors:
                print(f"       error: {e}")


print("=" * 55)
print("BASIC VALIDATION")
print("=" * 55)
test("valid password",                  "Hello1!x",         expect_valid=True)
test("exactly 8 chars",                 "Hello1!x",         expect_valid=True)
test("12 char password",                "Hello123!xyz",     expect_valid=True)

print()
print("=" * 55)
print("LENGTH CHECKS")
print("=" * 55)
test("empty string",                    "",                 expect_valid=False)
test("7 chars (one under minimum)",     "Hello1!",          expect_valid=False)
test("65 chars (over maximum)",         "Hx1!" + "a" * 61, expect_valid=False)

print()
print("=" * 55)
print("CHARACTER CLASS CHECKS")
print("=" * 55)
test("no uppercase letter",             "hello1!x",         expect_valid=False)
test("no lowercase letter",             "HELLO1!X",         expect_valid=False)
test("no digit",                        "Hello!!x",         expect_valid=False)
test("no special character",            "Hello123",         expect_valid=False)

print()
print("=" * 55)
print("WHITESPACE CHECKS")
print("=" * 55)
test("space in password",               "Hello 1!x",        expect_valid=False)
test("tab in password",                 "Hello1!\tx",       expect_valid=False)
test("spaces only",                     "        ",         expect_valid=False)

print()
print("=" * 55)
print("PATTERN CHECKS")
print("=" * 55)
test("repeated chars (aaaa)",           "Haaaa1!x",         expect_valid=False)
test("repeated digits (1111)",          "Hello!1111",       expect_valid=False)
test("sequential ascending (abcde)",    "Habcde1!",         expect_valid=False)
test("sequential digits (12345)",       "Hello12345!",      expect_valid=False)

print()
print("=" * 55)
print("EDGE / NON-STRING INPUT")
print("=" * 55)
test("None input",                      None,               expect_valid=False)
test("integer input",                   12345678,           expect_valid=False)

print()
print("=" * 55)
print("STRENGTH RATINGS")
print("=" * 55)
test("weak password",                   "hello",            expect_valid=False,  expect_strength="Weak")
test("medium password",                 "Hello123",         expect_valid=False,  expect_strength="Medium")
test("strong password",                 "Hello12!",         expect_valid=True,   expect_strength="Strong")
test("very strong password",            "Hello123!xyz",     expect_valid=True,   expect_strength="Very Strong")

print()
print("=" * 55)
print(f"RESULTS: {passed} passed, {failed} failed")
print("=" * 55)