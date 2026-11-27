
import logging

from ec2 import get_ec2_instances
from inventory import extract_instance_details, display_inventory
from export import json_export, csv_convert


def main():
    logging.info("Starting EC2 Inventory application")

    # Step 1: Retrieve EC2 instances
    instances = get_ec2_instances()

    if instances is None:
        logging.error("Unable to retrieve EC2 inventory")
        return

    # Step 2: Extract useful information
    inventory = extract_instance_details(instances)

    logging.info("Processing %d EC2 instances", len(inventory))

    # Step 3: Display inventory
    display_inventory(inventory)

    # Step 4: Export reports
    json_export(inventory)
    csv_convert(inventory)
    # Comment to push
    print("Raj Sharma")

    logging.info("EC2 Inventory process completed successfully")


if __name__ == "__main__":
    main()
