import json
import uuid
import argparse

# -----------------------------
# Argument parser configuration
# -----------------------------
parser = argparse.ArgumentParser(
    description="Generate a Grafana dashboard JSON with custom Hostname and Hostgroup."
)
parser.add_argument("--hostgroup", required=True, help="Zabbix Hostgroup name")
parser.add_argument("--hostname", required=True, help="Zabbix Hostname")
args = parser.parse_args()

# -----------------------------
# Variables
# -----------------------------
Hostgroup = args.hostgroup
Hostname = args.hostname

# -----------------------------
# File paths
# -----------------------------
input_file = "template.json"                # Template to be read
output_file = f"{Hostname}.json"            # File that will be created

# Generate a unique code for UID
code = str(uuid.uuid4())[:12]

# -----------------------------
# Load the original JSON
# -----------------------------
with open(input_file, "r", encoding="utf-8") as f:
    data = json.load(f)

# -----------------------------
# Replace values
# -----------------------------
def replace_filters(obj):
    """Recursively replace group and host filters."""
    if isinstance(obj, dict):
        if "group" in obj and isinstance(obj["group"], dict) and "filter" in obj["group"]:
            obj["group"]["filter"] = Hostgroup
        if "host" in obj and isinstance(obj["host"], dict) and "filter" in obj["host"]:
            obj["host"]["filter"] = Hostname
        for value in obj.values():
            replace_filters(value)
    elif isinstance(obj, list):
        for item in obj:
            replace_filters(item)

# Apply replacements
replace_filters(data)

# Update title and UID at the end of the JSON
if "title" in data:
    data["title"] = Hostname
if "uid" in data:
    data["uid"] = code

# -----------------------------
# Save the modified JSON
# -----------------------------
with open(output_file, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

# -----------------------------
# Output information
# -----------------------------
print("✅ Dashboard successfully generated!")
print(f" - group.filter -> {Hostgroup}")
print(f" - host.filter  -> {Hostname}")
print(f" - title        -> {Hostname}")
print(f" - uid          -> {code}")
print(f" - output file  -> {output_file}")
