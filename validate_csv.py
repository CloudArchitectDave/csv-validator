import csv
import argparse
from pathlib import Path
from decimal import Decimal, InvalidOperation

REQUIRED_HEADERS = ["sku", "item_name", "quantity", "unit_price"]

def validate_csv(file_path):
    """Check the CSV and return a list of problems."""
    errors = []
    seen_skus = set()

    with file_path.open("r", newline="", encoding="utf-8") as csv_file:
        reader = csv.reader(csv_file)
        headers = next(reader, None)

        if headers != REQUIRED_HEADERS:
            errors.append(
                f"Expected headers in this order: {', '.join(REQUIRED_HEADERS)}"
            )
            return errors

        for row in reader:
            if not row:
                continue

            row_number = reader.line_num

            if len(row) != len(REQUIRED_HEADERS):
                errors.append(
                    f"Row {row_number}: expected 4 values, but found {len(row)}."
                )
                continue

            sku, item_name, quantity, unit_price = [
                value.strip() for value in row
            ]

            if not sku:
                errors.append(f"Row {row_number}: sku cannot be blank.")
            elif sku in seen_skus:
                errors.append(f"Row {row_number}: duplicate sku '{sku}'.")
            else:
                seen_skus.add(sku)

            if not item_name:
                errors.append(f"Row {row_number}: item_name cannot be blank.")

            try:
                quantity_value = int(quantity)
            except ValueError:
                errors.append(
                    f"Row {row_number}: quantity must be a whole number."
                )
            else:
                if quantity_value < 0:
                    errors.append(
                        f"Row {row_number}: quantity cannot be negative."
                    )

            try:
                price_value = Decimal(unit_price)
            except InvalidOperation:
                errors.append(
                    f"Row {row_number}: unit_price must be a number."
                )
            else:
                if not price_value.is_finite() or price_value < 0:
                    errors.append(
                        f"Row {row_number}: unit_price must be zero or greater."
                    )

    return errors

def main():
    """Read the command and display the validation result."""
    parser = argparse.ArgumentParser(
        description="Validate an inventory CSV file."
    )
    parser.add_argument(
        "csv_file",
        type=Path,
        help="Path to the inventory CSV file to validate.",
    )
    args = parser.parse_args()

    if not args.csv_file.is_file():
        parser.error(f"File not found: {args.csv_file}")

    errors = validate_csv(args.csv_file)

    if errors:
        print(f"Validation failed for {args.csv_file}:")
        for error in errors:
            print(f"- {error}")
        raise SystemExit(1)

    print(f"Validation passed: {args.csv_file}")

if __name__ == "__main__":
    main()
