
def extract_instance_details(instances):
    inventory = []

    for instance in instances:
        name = "Unknown"

        for tag in instance.get("Tags", []):
            if tag["Key"] == "Name":
                name = tag["Value"]
                break

        details = {
            "Instance ID": instance["InstanceId"],
            "Name": name,
            "Type": instance["InstanceType"],
            "State": instance["State"]["Name"],
            "Private IP": instance.get("PrivateIpAddress", "N/A"),
            "AZ": instance["Placement"]["AvailabilityZone"]
        }

        inventory.append(details)

    return inventory


def display_inventory(inventory):
    if not inventory:
        print("No EC2 instances found.")
        return

    print("-" * 110)

    print(
        f"{'INSTANCE ID':<22}"
        f"{'NAME':<22}"
        f"{'TYPE':<18}"
        f"{'STATE':<14}"
        f"{'PRIVATE IP':<18}"
        f"{'AZ':<16}"
    )

    print("-" * 110)

    for instance in inventory:
        print(
            f"{instance['Instance ID']:<22}"
            f"{instance['Name']:<22}"
            f"{instance['Type']:<18}"
            f"{instance['State']:<14}"
            f"{instance['Private IP']:<18}"
            f"{instance['AZ']:<16}"
        )

    print("-" * 110)
