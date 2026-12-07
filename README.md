# Python Inventory

Console inventory manager written in Python.

Items (serial, name, value) are stored in `src/data/inventory.json` and
managed from a text menu: add, remove, print, search, and summarize values
(highest, lowest, total).

## Requirements

- Python 3 (no third-party dependencies)

## Run

From the repository root:

```sh
python src/main.py
```

Data is loaded from `src/data/inventory.json` on start and saved back to the
same file on exit.

## Menu

- `[1]` Add items (serial, name, value)
- `[2]` Remove items by serial
- `[3]` Print all items
- `[4]` Search items by serial or name
- `[5]` Show highest, lowest, and total value
- `[0]` Exit (saves the inventory)

## Data format

`src/data/inventory.json` is a JSON list of items:

```json
[
  { "serial": "1", "name": "Example item", "value": 10.5 }
]
```

Items with missing fields load with defaults (empty serial/name, value 0),
and a malformed entry produces a clear error instead of a crash.
