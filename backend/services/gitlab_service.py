def gitlab_migrate(data):
    return {
        "provider": "GitLab",
        "details": data["syncOptions"]
    }