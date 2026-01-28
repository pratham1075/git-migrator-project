def github_migrate(data):
    sync = data["syncOptions"]
    response = []

    if "repo" in sync:
        response.append("Repository migrated")

    if "branches" in sync:
        response.append("Branches migrated")

    if "tags" in sync:
        response.append("Tags migrated")

    if "users" in sync:
        response.append("Users migrated")

    if "prs" in sync:
        response.append("Pull Requests migrated")

    if "issues" in sync:
        response.append("Issues migrated")

    return {
        "provider": "GitHub",
        "details": response
    }