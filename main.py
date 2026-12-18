import random

FIRST_NAMES = (
    "James", "Keith", "Noah", "Michael", "Edward",
    "Janet", "Eliza", "Beth", "Alice", "Martha",
)

LAST_NAMES = (
    "White", "Blue", "Snow", "Doe", "Ridley",
    "Lopez", "O'Connor", "Martinez", "Wilson", "Smith",
)

first_name = random.choice(FIRST_NAMES)
last_name = random.choice(LAST_NAMES)
email = f"{first_name}.{last_name}@example.com".lower()

print(f"First name: {first_name}\nLast name: {last_name}\nEmail: {email}")
