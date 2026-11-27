
import json
import csv
import logging

from config import REPORT_DIR


def json_export(inventory):
    file_path = REPORT_DIR / "inventory.json"

    with file_path.open("w", encoding="utf-8") as file:
        json.dump(inventory, file, indent=4)

    logging.info("JSON exported to %s", file_path)


def csv_convert(inventory):
    if not inventory:
        logging.info("No EC2 instances found. Skipping CSV export.")
        return

    file_path = REPORT_DIR / "output.csv"

    with file_path.open(
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        fieldnames = inventory[0].keys()

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(inventory)

    logging.info("CSV exported to %s", file_path)
