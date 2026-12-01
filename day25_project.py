


# Extended mini project: detect PII, redact it, hash records for duplicate
# detection, and store the original and redacted text in a SQLite database.
# The database contains unredacted input, so protect it like any sensitive file.

# PYTHON CONCEPTS USED IN THIS PROGRAM
# ------------------------------------
# Comments (lines beginning with #) explain code to readers; Python ignores them.
# Imports load modules: hashlib provides hashing, re provides regular-expression
# text operations, and sqlite3 provides access to SQLite databases. The dot
# syntax, such as hashlib.sha256, accesses a module's function or attribute.
#
# Functions are reusable blocks declared with def. Parameters receive inputs,
# and return sends a result to the caller. Triple-quoted docstrings describe a
# function. Variables such as text and status refer to values. Python infers
# their types: this program uses strings, integers, floats, lists, and a set.
#
# Strings hold text. encode("utf-8") turns a string into bytes because SHA-256
# accepts bytes; hexdigest() returns the hash as hexadecimal text. A hash can
# compare identical records without keeping a second copy of their text, but
# this plain hash is neither encryption nor protection from guessing inputs.
#
# Regular expressions describe text patterns. re.sub(pattern, replacement,
# text) replaces matches, while re.search(pattern, text) checks for a match.
# In these patterns, \b is a word boundary, \d is a digit, {10} means ten
# repetitions, and square brackets specify allowed characters. The email
# expression is intentionally simple and does not cover every valid address.
#
# if/else statements make decisions based on conditions. A successful search
# is truthy and no match is falsey. The for loop processes each line. strip()
# removes surrounding whitespace, including its newline. The set seen_hashes
# stores unique hashes; membership testing detects a duplicate, add() remembers
# a new one, and continue skips to the next loop iteration. Lists preserve an
# ordered collection. += updates a variable; counters are integers, while the
# example money totals are floats (Decimal is usually better for exact money).
#
# Files are opened with open(path, mode, encoding=...). "w" writes from scratch,
# "r" reads, and "a" appends. with is a context manager that closes the file
# automatically. readlines() returns a list of lines; writelines() writes an
# iterable of strings. The generator expression in writelines supplies each
# sample line with a newline. Thus the sample input file is reset every run.
#
# SQLite connect() opens a database; the with block manages its transaction and
# closes the connection. A cursor executes SQL. CREATE TABLE IF NOT EXISTS
# creates the table when needed. In INSERT, ? placeholders keep data separate
# from SQL syntax; the tuple supplies those values safely. commit() saves
# changes, SELECT reads rows, and fetchall() returns them as a list of tuples.
# The database persists across runs, but seen_hashes exists only during this run.
#
# print() displays output. An f-string (f"...") inserts expressions in braces;
# :.2f formats a number to two decimal places, and round() rounds a value.
# log_message() is a helper that appends a result to a text log. Note that both
# the database and log currently retain original, unredacted input. Protect
# them or avoid storing originals. These regexes detect only limited PII forms;
# redaction is not a guarantee of anonymity.

import hashlib  # Provides functions for creating SHA-256 hashes.
import re       # Provides regular-expression search and substitution functions.
import sqlite3  # Provides SQLite database support.


def make_hash(text):
    """Return a stable SHA-256 hash for comparing text records."""
    # Encode text as bytes because SHA-256 accepts bytes, not normal strings.
    encoded_text = text.encode("utf-8")
    # hexdigest() converts the binary hash into readable hexadecimal text.
    return hashlib.sha256(encoded_text).hexdigest()


def hide_pii(text):
    """Mask simple email and 10-digit phone patterns in a string."""
    # Search for an email address and replace every match with [EMAIL].
    text = re.sub(
        r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b",
        "[EMAIL]",
        text,
    )
    # Search for exactly 10 digits bounded by word boundaries and redact them.
    return re.sub(r"\b\d{10}\b", "[PHONE]", text)


def check_pii(text):
    """Report whether the supported email or phone patterns were found."""
    email_pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
    phone_pattern = r"\b\d{10}\b"

    # Check email first, since both checks are not run together in this function.
    if re.search(email_pattern, text):
        return "Email PII FOUND"
    if re.search(phone_pattern, text):
        return "Phone PII FOUND"
    return "Safe"


def log_message(message):
    """Append one processing result to a text log."""
    # "a" means append, "utf-8" supports Unicode text, and newline starts a new log line.
    with open("day22_projectLog.txt", "a", encoding="utf-8") as file:
        file.write(message + "\n")


# Write sample input, then read all rows for processing.
# A new file is created each run, so the sample always starts fresh.
sample_lines = ["hi", "x@y.com", "9999999999", "hi", "1111"]
with open("day24_miniProject.txt", "w", encoding="utf-8") as file:
    file.writelines(line + "\n" for line in sample_lines)

with open("day24_miniProject.txt", "r", encoding="utf-8") as file:
    lines = file.readlines()  # Each list item is one line, including its newline.

# Track which hashes were already processed during this run.
seen_hashes = set()
# Accumulators use floats here only to represent dollar values consistently.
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
        # Remove leading/trailing whitespace, especially the newline character.
        line = line.strip()
        # Hash a line so it can be compared in memory without storing another set of text.
        record_hash = make_hash(line)

        if record_hash in seen_hashes:
            # This record appeared earlier, so do not process or insert it again.
            duplicate_count += 1
            total_save += 0.05
            message = f"{line} ---> DUPLICATE SAVE 0.05"
            print(message)
            log_message(
                f"line: {line}, total save: {total_save:.2f}, "
                f"duplicate count: {duplicate_count}"
            )
            continue

        # Record hashes are retained only for duplicate detection in this run.
        seen_hashes.add(record_hash)
        status = check_pii(line)
        hidden = hide_pii(line)
        processed_count += 1
        total_spend += 0.05
        print(f"{line} -- New spend 0.05 -- {status} -- Hidden --> {hidden}")

        # Store the status totals and redacted text in the append-only text log.
        log_message(
            f"line: {line}, total spend: {total_spend:.2f}, "
            f"result: {status}, hidden: {hidden}, "
            f"processed count: {processed_count}"
        )

        # Question marks are SQL placeholders; SQLite replaces them safely.
        cursor.execute(
            "INSERT INTO logs (text, result) VALUES (?, ?)", (line, hidden)
        )

    # Commit pending inserts to permanently save them in the SQLite database.
    connection.commit()
    cursor.execute("SELECT text, result FROM logs")
    print("ALL logs:", cursor.fetchall())

# Final totals are rounded only for display; the counters themselves remain exact.
print("Total save:", round(total_save, 2))
print("Total spend:", round(total_spend, 2))
print("Duplicate count:", duplicate_count)
print("Processed count:", processed_count)

# Example output for a fresh database:
# hi -- New spend 0.05 -- Safe -- Hidden --> hi
# x@y.com -- New spend 0.05 -- Email PII FOUND -- Hidden --> [EMAIL]
# 9999999999 -- New spend 0.05 -- Phone PII FOUND -- Hidden --> [PHONE]
# hi ---> DUPLICATE SAVE 0.05
# 1111 -- New spend 0.05 -- Safe -- Hidden --> 1111
# ALL logs: [('hi', 'hi'), ('x@y.com', '[EMAIL]'), ('9999999999', '[PHONE]), ('1111', '1111')]
# Total save: 0.05
# Total spend: 0.2
# Duplicate count: 1
# Processed count: 4

# INTERVIEW EXPLANATION
# ---------------------
# This project is a small PII-processing pipeline. It reads records from a text
# file, detects and redacts supported PII, identifies exact duplicate records,
# and stores results in a SQLite database.
#
# SHA-256 is used to create a stable hash of each record. Identical text produces
# the same hash, so a set can detect duplicates during one run without storing a
# second copy of the record in that set. A hash is not encryption or a security
# control against guessing ordinary, low-entropy inputs.
#
# Regular expressions handle email and 10-digit phone detection. re.search()
# reports whether PII exists, while re.sub() replaces matches with [EMAIL] or
# [PHONE]. Detection is intentionally limited and should not be considered
# complete PII protection.
#
# The sample file is reset and rewritten on every run, then read one line at a
# time. Each line is stripped, hashed, and checked against seen_hashes. A duplicate
# adds to the saved total; a new record adds to the spend total and is processed.
#
# SQLite parameterized inserts keep record content separate from the SQL command.
# Each row stores the original text and redacted text. The text log also stores
# original input, so both outputs need appropriate access controls or should avoid
# storing originals in production.
#
# Key trade-offs are exact-match deduplication, in-memory hash tracking that does
# not persist across runs, a simple regex, and floats used only for example totals.
# Production systems would need persisted deduplication, stronger PII detection,
# and Decimal or integer cents for exact monetary calculations.
