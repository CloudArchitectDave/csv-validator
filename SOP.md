# SOP: Validate an Inventory CSV File

## Purpose

This procedure explains how to check an inventory CSV file with the CSV Validator script.

## Scope

Use this procedure for inventory CSV files with these headers, in this order:

`sku`, `item_name`, `quantity`, `unit_price`

## Responsibilities

The person running the validator provides the CSV file, reviews any reported problems, corrects the file, and runs the validator again.

## Prerequisites

- Python 3 is installed.
- The `csv-validator` project folder is open in VS Code.
- The inventory CSV file is saved and its location is known.

## Procedure

1. In VS Code, select **Terminal > New Terminal**.
2. In the terminal, run the validator with the path to the CSV file. For the included valid sample, enter:

   ```text
   python validate_csv.py sample_data/valid_inventory.csv
   ```

   To check a different file, replace `sample_data/valid_inventory.csv` with that file's path.

3. Review the result:
   - If the message says **Validation passed**, the file meets the validator's rules.
   - If the message says **Validation failed**, review each listed row and problem.

4. Correct any reported problems in the CSV file, save it, and run the validator again.

5. Stop when the validator reports **Validation passed**.

## Validation Rules

The validator checks that:

- The headers are present and appear in the required order.
- Each nonblank data row contains four values.
- Blank rows are ignored.
- Spaces at the beginning or end of values are ignored.
- Each `sku` is present and unique.
- Each `item_name` is present.
- Each `quantity` is a whole number of zero or greater.
- Each `unit_price` is a number of zero or greater.

## Troubleshooting

- **Python is not recognized:** On Windows, try `py` in place of `python`.
- **File not found:** Confirm the CSV file exists adn that the path is correct relative to the project folder.
- **Validation failed:** Use the row number and field named in each message to find what needs correction.

The validator reports problems but does not change the CSV file.
