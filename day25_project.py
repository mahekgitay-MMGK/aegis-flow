# Hidden PII Theory

# PII means Personally Identifiable Information.
# It is data that can identify a person, such as:
# - Name
# - Phone number
# - Email address
# - Home address
# - Aadhaar or ID number

# Hidden PII is PII that is not immediately visible in text.
# It may appear inside long strings, numbers, URLs, messages, or documents.

# Example:
# "Customer John called from john@example.com about order 12345"

# Safe practice:
# 1. Find possible PII patterns.
# 2. Check names, emails, phone numbers, and ID numbers.
# 3. Remove or hide the PII.
# 4. Replace PII with a safe label.

text = "Customer John called from john@example.com about order 12345"
print(text)
print("PII should be hidden before sharing:")
print("Customer [NAME] called from [EMAIL] about order [ID]")

# PII checking theory:
# 1. Search text for known PII patterns, such as names, emails, phone numbers,
#    Aadhaar or ID numbers, addresses, URLs, and unusual strings of numbers.
# 2. Use regular expressions or a PII detection tool to identify each match.
# 3. Check whether the detected value belongs to a real person or is sensitive.
# 4. Review uncertain matches manually instead of assuming every match is PII.
# 5. Hide valid PII with safe labels and keep an audit of detection actions.
# 6. Repeat the check after redaction to ensure no PII remains in the text.

# Hashing theory:
# hashlib provides secure hash functions. A hash is a one-way digest,
# useful for checking data integrity; it is not encryption or redaction.
import hashlib


def make_hash(text):
	return hashlib.sha256(text.encode("utf-8")).hexdigest()
# Hidden PII Theory

# PII means Personally Identifiable Information.
# It is data that can identify a person, such as:
# - Name
# - Phone number
# - Email address
# - Home address
# - Aadhaar or ID number

# Hidden PII is PII that is not immediately visible in text.
# It may appear inside long strings, numbers, URLs, messages, or documents.

# Example:
# "Customer John called from john@example.com about order 12345"

# Safe practice:
# 1. Find possible PII patterns.
# 2. Check names, emails, phone numbers, and ID numbers.
# 3. Remove or hide the PII.
# 4. Replace PII with a safe label.

text = "Customer John called from john@example.com about order 12345"
print(text)
print("PII should be hidden before sharing:")
print("Customer [NAME] called from [EMAIL] about order [ID]")
