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
