# CSV Validator

A Python script that checks whether an inventory CSV file follows the expected format and data rules.

## CSV Rules

The CSV file must contain these columns:

| Column       | Rule                                                |
| ------------ | --------------------------------------------------- |
| `sku`        | Required and unique                                 |
| `item_name`  | Required and cannot be blank                        |
| `quantity`   | Required; must be a whole number of zero or greater |
| `unit_price` | Required; must be a number of zero or greater       |

## File and Row Rules

- The first row must contain these headers in this exact order: `sku`, `item_name`, `quantity`, `unit_price`.
- Each data row must contain four values.
- Blank rows are ignored.
- Spaces at the beginning or end of a value are ignored.
- `sku` values must be unique.

## Results

- If the file is valid, the script reports that it passed.
- If the file has problems, the script reports each problem with its row number and column.
- The script does not change the original CSV file.

## How to Run

Open a terminal in the project folder and run:

```text
python validate_csv.py sample_data/valid_inventory.csv
```

To see the script report problems, run:

```text
python validate_csv.py sample_data/invalid_inventory.csv
```

The script reports whether the file passed validation. If it finds problems, it lists them with their row numbers. It does not change the CSV file.

## Example Output

For a valid file:

```text
Validation passed: sample_data/valid_inventory.csv
```

For a file with problems:

```text
Validation failed for sample_data/invalid_inventory.csv:
- Row 3: item_name cannot be blank.
- Row 4: quantity cannot be negative.
- Row 5: duplicate sku 'A200'.
- Row 6: quantity must be a whole number.
- Row 7: unit_price must be zero or greater.
```
