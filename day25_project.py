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

# File write and read theory:
# "w" mode creates a file or replaces its existing contents.
# "r" mode opens a file for reading without changing its contents.
# Reading each line allows duplicate phone numbers and email addresses to be found.
# The with statement automatically closes the file after processing.

# The re module provides regular expressions for searching and matching text patterns.
# It can find PII such as email addresses and 10-digit phone numbers.
# re.findall() searches a string and returns all matches for a pattern.
import re

pii_lines = [
    "John, john@example.com, 9876543210",
    "Mary, mary@example.com, 9123456780",
    "Duplicate PII, john@example.com, 9876543210",
]

with open("pii_records.txt", "w", encoding="utf-8") as file:
    for line in pii_lines:
        file.write(line + "\n")

seen_phones = set()
seen_emails = set()

with open("pii_records.txt", "r", encoding="utf-8") as file:
    for line_number, line in enumerate(file, start=1):
        phones = re.findall(r"\b\d{10}\b", line)
        emails = re.findall(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b", line)

        for phone in phones:
            if phone in seen_phones:
                print(f"Duplicate phone on line {line_number}: {phone}")
            else:
                seen_phones.add(phone)

        for email in emails:
            if email in seen_emails:
                print(f"Duplicate email on line {line_number}: {email}")
            else:
                seen_emails.add(email)

# For-loop and line-processing theory:
# A for loop processes each item in a sequence one at a time.
# `for line in file` reads each line from the file in order.
# `enumerate(file, start=1)` provides both a line number and its contents.
# `line.strip()` returns a copy with leading/trailing whitespace removed,
# including the newline at the end; it does not change `line` itself.
# `seen_phones` and `seen_emails` are sets that remember values already found.
# Checking membership with `in` detects a duplicate, and `add()` records a new value.

# Mini project: detect and redact PII from records before sharing them.
# This pattern-based example handles emails and 10-digit phone numbers only;
# it is not a substitute for reviewing data for other kinds of PII.
def redact_record(record):
    redacted = re.sub(
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
        "[EMAIL]",
        record,
    )
    redacted = re.sub(r"\b\d{10}\b", "[PHONE]", redacted)
    return redacted


print("\nRedacted records for sharing:")
for record in pii_lines:
    print(redact_record(record))


# Extended mini project: detect PII, redact it, hash records for duplicate
# detection, and store the original and redacted text in a SQLite database.
# The database contains unredacted input, so protect it like any sensitive file.
import sqlite3


def hide_pii(text):
    """Mask simple email and 10-digit phone patterns in a string."""
    text = re.sub(
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
        "[EMAIL]",
        text,
    )
    return re.sub(r"\b\d{10}\b", "[PHONE]", text)


def check_pii(text):
    """Report whether the supported email or phone patterns were found."""
    email_pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
    phone_pattern = r"\b\d{10}\b"
    if re.search(email_pattern, text):
        return "Email PII FOUND"
    if re.search(phone_pattern, text):
        return "Phone PII FOUND"
    return "Safe"


def log_message(message):
    """Append one processing result to a text log."""
    with open("day22_projectLog.txt", "a", encoding="utf-8") as file:
        file.write(message + "\n")


# Write sample input, then read all rows for processing.
sample_lines = ["hi", "x@y.com", "9999999999", "hi", "1111"]
with open("day24_miniProject.txt", "w", encoding="utf-8") as file:
    file.writelines(line + "\n" for line in sample_lines)

with open("day24_miniProject.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()

# The hash is used only to compare records; it does not encrypt or redact them.
seen_hashes = set()
total_save = 0.0
total_spend = 0.0
duplicate_count = 0
processed_count = 0

# Parameterized SQL values keep record contents separate from the SQL command.
with sqlite3.connect("day24_miniProject.db") as connection:
    cursor = connection.cursor()
    cursor.execute(
        "CREATE TABLE IF NOT EXISTS logs (text TEXT, result TEXT)"
    )

    for line in lines:
        line = line.strip()
        record_hash = make_hash(line)

        if record_hash in seen_hashes:
            duplicate_count += 1
            total_save += 0.05
            message = f"{line} ---> DUPLICATE SAVE 0.05"
            print(message)
            log_message(
                f"line: {line}, total save: {total_save:.2f}, "
                f"duplicate count: {duplicate_count}"
            )
            continue

        seen_hashes.add(record_hash)
        status = check_pii(line)
        hidden = hide_pii(line)
        processed_count += 1
        total_spend += 0.05
        print(f"{line} -- New spend 0.05 -- {status} -- Hidden --> {hidden}")
        log_message(
            f"line: {line}, total spend: {total_spend:.2f}, "
            f"result: {status}, hidden: {hidden}, "
            f"processed count: {processed_count}"
        )
        cursor.execute(
            "INSERT INTO logs (text, result) VALUES (?, ?)", (line, hidden)
        )

    connection.commit()
    cursor.execute("SELECT text, result FROM logs")
    print("ALL logs:", cursor.fetchall())

print("Total save:", round(total_save, 2))
print("Total spend:", round(total_spend, 2))
print("Duplicate count:", duplicate_count)
print("Processed count:", processed_count)
