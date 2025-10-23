# StrongPasswordDetectionOnlyRegex.py

**Password Strength Checker**

The provided Python code checks the strength of passwords against a set of predefined rules. It uses regular expressions to validate passwords.

**Functionality:**

1. The code defines a list of test passwords (`test_list`) with varying levels of strength.
2. The `regex_apply` function takes a regular expression pattern and a string value as input. It compiles the pattern, searches for a match in the string, and returns the matched string if found.
3. The `valid_strongpassword` function iterates over the test list of passwords and applies a specific regular expression pattern to each one.
4. The regular expression pattern `r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d).{8,}$'` checks for the following conditions:
	* At least one lowercase letter (`(?=.*[a-z])`)
	* At least one uppercase letter (`(?=.*[A-Z])`)
	* At least one digit (`