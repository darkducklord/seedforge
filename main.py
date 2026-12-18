import random

FIRST_NAMES = (
    "James", "Keith", "Noah", "Michael", "Edward",
    "Janet", "Eliza", "Beth", "Alice", "Martha",
)

LAST_NAMES = (
    "White", "Blue", "Snow", "Doe", "Ridley",
    "Lopez", "O'Connor", "Martinez", "Wilson", "Smith",
)

user_count = 5

for user_id in range(1, user_count + 1):
    first_name = random.choice(FIRST_NAMES)
    last_name = random.choice(LAST_NAMES)
    email = f"{first_name}.{last_name}@example.com".lower()

    print(f"ID: {user_id}\nFirst name: {first_name}\nLast name: {last_name}\nEmail: {email}\n")
