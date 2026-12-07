import json

config = {
    "application": "Unisphere AI",
    "version": "1.0",
    "environment": "development"
}

with open("config.json", "w") as file:
    json.dump(config, file, indent=4)

print("Configuration saved")
