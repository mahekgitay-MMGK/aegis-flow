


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
