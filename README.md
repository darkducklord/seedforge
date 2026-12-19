# Seedforge

A simple Python tool for generating fake data for testing and development.

<p align="left">
    <img src="docs/images/preview.png" alt="Seedforge terminal output preview" width="600">
</p>

## Features

- Generate users with IDs, names, and emails.
- Set the number of users.
- Use a seed to reproduce the same data.
- Display users in a terminal table.
- Save users to JSON.

## Requirements

- Python 3.15+
- [uv](https://docs.astral.sh/uv/)

## Getting started

Clone the repository:

```bash
git clone https://github.com/darkducklord/seedforge.git
cd seedforge
```

Install dependencies:

```bash
uv sync
```

Run Seedforge:

```bash
uv run main.py
```

## Configuration

You can change the generation settings in `main.py`.

| Setting | Default | Description |
| --- | --- | --- |
| `user_count` | `10` | Number of users to generate |
| `seed` | `42` | Seed for reproducible results |
| `output_file` | `output/users.json` | Path to the JSON file |

Set `seed` to `None` to generate different data on each run.

## Output

Generated users are saved to `output/users.json`.

Example output:

```json
[
    {
        "id": 1,
        "first_name": "Keith",
        "last_name": "White",
        "email": "keith.white@example.com"
    },
    {
        "id": 2,
        "first_name": "Edward",
        "last_name": "Doe",
        "email": "edward.doe@example.com"
    },
    {
        "id": 3,
        "first_name": "Michael",
        "last_name": "Snow",
        "email": "michael.snow@example.com"
    }
]
```

Each run overwrites the existing file.

## Testing

Run the tests:

```bash
uv run pytest
```

## Roadmap

- [x] v0.1.0 — User generator
- [ ] v0.2.0 — Terminal interface
- [ ] v0.3.0 — More data and export formats
- [ ] v0.4.0 — Products and orders
- [ ] v0.5.0 — Custom data
- [ ] v1.0.0 — Stable release

## Changelog

See [CHANGELOG.md](CHANGELOG.md) for release history.

## License

[MIT](LICENSE)
