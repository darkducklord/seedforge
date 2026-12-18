import random

from rich.console import Console
from rich.table import Table
from rich import box

FIRST_NAMES = (
    "James", "Keith", "Noah", "Michael", "Edward",
    "Janet", "Eliza", "Beth", "Alice", "Martha",
)

LAST_NAMES = (
    "White", "Blue", "Snow", "Doe", "Ridley",
    "Lopez", "O'Connor", "Martinez", "Wilson", "Smith",
)

TITLE_STYLE = "bold #FFFFFF"
HEADER_STYLE = "bold #EEEEEE"
BORDER_STYLE = "#737373"
ID_STYLE = "#ABABAB"
NAME_STYLE = "#DDDDDD"
EMAIL_STYLE = "#C7C7C7"
METADATA_STYLE = "dim"

seed = 42
user_count = 5

rng = random.Random(seed)

console = Console(highlight=False)
table = Table(
    header_style=HEADER_STYLE,
    border_style=BORDER_STYLE,
    box=box.SIMPLE_HEAD,
    pad_edge=False,
)


table.add_column("ID", justify="right", style=ID_STYLE)
table.add_column("First name", style=NAME_STYLE)
table.add_column("Last name", style=NAME_STYLE)
table.add_column("Email", style=EMAIL_STYLE)

for user_id in range(1, user_count + 1):
    first_name = rng.choice(FIRST_NAMES)
    last_name = rng.choice(LAST_NAMES)
    email = f"{first_name}.{last_name}@example.com".lower()

    table.add_row(str(user_id), first_name, last_name, email)

console.print(f"[{TITLE_STYLE}]Seedforge[/{TITLE_STYLE}] [{METADATA_STYLE}]Users: {user_count} / Seed: {seed}[/{METADATA_STYLE}]")
console.print(table)
