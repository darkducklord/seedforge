import json
import random
from pathlib import Path

from rich import box
from rich.console import Console
from rich.table import Table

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


def generate_users(
    user_count: int,
    seed: int | None = None,
) -> list[dict[str, str | int]]:
    rng = random.Random(seed)
    users = []

    for user_id in range(1, user_count + 1):
        first_name = rng.choice(FIRST_NAMES)
        last_name = rng.choice(LAST_NAMES)
        email = f"{first_name}.{last_name}@example.com".lower()

        user = {
            "id": user_id,
            "first_name": first_name,
            "last_name": last_name,
            "email": email,
        }

        users.append(user)

    return users


def save_users(
    users: list[dict[str, str | int]],
    output_file: Path,
) -> None:
    output_file.parent.mkdir(exist_ok=True, parents=True)
    with output_file.open("w", encoding="utf-8") as file:
        json.dump(users, file, indent=4)


def display_users(
    users: list[dict[str, str | int]],
    console: Console,
    seed: int | None = None,
) -> None:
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

    for user in users:
        table.add_row(
            str(user["id"]),
            user["first_name"],
            user["last_name"],
            user["email"],
        )

    console.print(
        f"[{TITLE_STYLE}]Seedforge[/{TITLE_STYLE}]\n"
        f"[{METADATA_STYLE}]Users: {len(users)} / Seed: {seed}[/{METADATA_STYLE}]"
    )
    console.print(table)


def main() -> None:
    seed = 42
    user_count = 10
    output_file = Path("output/users.json")

    console = Console(highlight=False)

    users = generate_users(user_count, seed)
    save_users(users, output_file)
    display_users(users, console, seed)
    console.print(f"[{METADATA_STYLE}]Saved to {output_file.as_posix()}[/{METADATA_STYLE}]")


if __name__ == "__main__":
    main()
