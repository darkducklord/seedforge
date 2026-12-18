import json
from pathlib import Path

import pytest

from main import generate_users
from main import save_users


@pytest.mark.parametrize("user_count", [0, 1, 10, 1000])
def test_generate_users_count(user_count: int) -> None:
    users = generate_users(user_count)

    assert len(users) == user_count


@pytest.mark.parametrize("seed", [-1, 0, 42, 100000])
def test_generate_users_same_seed(seed: int) -> None:
    user_count = 100

    first_run = generate_users(user_count, seed)
    second_run = generate_users(user_count, seed)

    assert first_run == second_run


def test_generate_users_different_seeds() -> None:
    user_count = 100
    first_seed = 99
    second_seed = 100

    first_run = generate_users(user_count, first_seed)
    second_run = generate_users(user_count, second_seed)

    assert first_run != second_run


@pytest.mark.parametrize("user_count", [1, 10, 1000])
def test_generate_users_ids(user_count: int) -> None:
    expected_ids = list(range(1, user_count + 1))

    users = generate_users(user_count)

    actual_ids = [user["id"] for user in users]

    assert expected_ids == actual_ids


def test_save_users_json(tmp_path: Path) -> None:
    users = generate_users(10, 67)
    output_file = tmp_path / "output" / "users.json"

    save_users(users, output_file)

    with output_file.open("r", encoding="utf-8") as file:
        loaded_users = json.load(file)

    assert users == loaded_users
