def bitbucket_migrate(data):
    return {
        "provider": "Bitbucket",
        "details": data.get("syncOptions", {})
    }
