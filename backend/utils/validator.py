def validate_request(data):
    required_fields = [
        "sourceProvider",
        "destinationProvider",
        "syncOptions"
    ]

    for field in required_fields:
        if field not in data:
            raise ValueError(f"{field} is required")