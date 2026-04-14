"""Fetch and display available models from Azure OpenAI API."""
# NOTE: This will list only the models and its status, you need to deploy it first to be able to use it.
# You can deploy a model using Foundry portal or using Azure CLI.

import json
from datetime import datetime, timezone
from pathlib import Path

import requests

from utils.config import Config


def convert_timestamps(obj):
    """Convert Unix timestamps to ISO 8601 datetime strings recursively."""
    if isinstance(obj, dict):
        return {k: convert_timestamps(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [convert_timestamps(item) for item in obj]
    elif isinstance(obj, int) and obj > 1000000000:  # Likely a Unix timestamp
        try:
            dt = datetime.fromtimestamp(obj, tz=timezone.utc)
            return {
                "timestamp": obj,
                "date": dt.isoformat(),
            }
        except (ValueError, OSError):
            return obj
    return obj


# Azure OpenAI Configuration
endpoint = Config.AZURE_OPENAI_ENDPOINT
api_key = Config.AZURE_OPENAI_API_KEY
api_version = "2025-03-01-preview"

# Build API request
url = f"{endpoint}/openai/models?api-version={api_version}"
headers = {
    "api-key": api_key,
    "Content-Type": "application/json",
}

# Fetch available models
response = requests.get(url, headers=headers)
models = response.json()


# Convert timestamps in the response
models_converted = convert_timestamps(models)

# # Display results with pretty formatting
# print(json.dumps(models_converted, indent=2))

# Save response to file
output_dir = Path("./data")
output_file = output_dir / "available_models.json"
output_dir.mkdir(parents=True, exist_ok=True)

with open(output_file, "w") as f:
    json.dump(models_converted, f, indent=2)

print(f"\n✓ Response saved to: {output_file}", file=__import__("sys").stderr)
