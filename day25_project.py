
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

import hashlib
import re
import sqlite3


# File and database configuration.
SAMPLE_FILE = "day24_miniProject.txt"
DATABASE_FILE = "day24_miniProject.db"
LOG_FILE = "day22_projectLog.txt"
SAMPLE_LINES = ["hi", "x@y.com", "9999999999", "hi", "1111"]

EMAIL_PATTERN = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"
PHONE_PATTERN = r"\b\d{10}\b"


def make_hash(text):
    """Return a stable SHA-256 hash for comparing text records."""
    encoded_text = text.encode("utf-8")
    return hashlib.sha256(encoded_text).hexdigest()


def hide_pii(text):
    """Mask supported email and 10-digit phone patterns."""
    text = re.sub(EMAIL_PATTERN, "[EMAIL]", text)
    return re.sub(PHONE_PATTERN, "[PHONE]", text)


def check_pii(text):
    """Report whether the supported email or phone patterns were found."""
    if re.search(EMAIL_PATTERN, text):
        return "Email PII FOUND"
    if re.search(PHONE_PATTERN, text):
        return "Phone PII FOUND"
    return "Safe"


def log_message(message):
    """Append one processing result to the text log."""
    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(message + "\n")


def reset_and_read_sample():
    """Reset the sample file and return its lines as a list."""
    with open(SAMPLE_FILE, "w", encoding="utf-8") as file:
        file.writelines(line + "\n" for line in SAMPLE_LINES)

    with open(SAMPLE_FILE, "r", encoding="utf-8") as file:
        return file.readlines()


def process_records(lines):
    """Deduplicate, inspect, redact, log, and store the input records."""
    seen_hashes = set()
    total_save = 0.0
    total_spend = 0.0
    duplicate_count = 0
    processed_count = 0

    with sqlite3.connect(DATABASE_FILE) as connection:
        cursor = connection.cursor()
        cursor.execute("CREATE TABLE IF NOT EXISTS logs (text TEXT, result TEXT)")

        for line in lines:
            line = line.strip()
            record_hash = make_hash(line)

            if record_hash in seen_hashes:
                duplicate_count += 1
                total_save += 0.05
                print(f"{line} ---> DUPLICATE SAVE 0.05")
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
                "INSERT INTO logs (text, result) VALUES (?, ?)",
                (line, hidden),
            )

        connection.commit()
        cursor.execute("SELECT text, result FROM logs")
        print("ALL logs:", cursor.fetchall())

    return {
        "total_save": total_save,
        "total_spend": total_spend,
        "duplicate_count": duplicate_count,
        "processed_count": processed_count,
    }


def print_summary(totals):
    """Display the final processing totals."""
    print("Total save:", round(totals["total_save"], 2))
    print("Total spend:", round(totals["total_spend"], 2))
    print("Duplicate count:", totals["duplicate_count"])
    print("Processed count:", totals["processed_count"])


def main():
    """Run the PII-processing pipeline."""
    lines = reset_and_read_sample()
    totals = process_records(lines)
    print_summary(totals)


if __name__ == "__main__":
    main()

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