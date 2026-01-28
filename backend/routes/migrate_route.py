from flask import Blueprint, request, jsonify
from services.github_service import github_migrate
from services.gitlab_service import gitlab_migrate
from services.bitbucket_service import bitbucket_migrate
from utils.validator import validate_request

migrate_bp = Blueprint("migrate", __name__)

@migrate_bp.route("/migrate/manual", methods=["POST"])
def manual_migration():
    data = request.json
    validate_request(data)

    source = data["sourceProvider"]

    if source == "GitHub":
        result = github_migrate(data)
    elif source == "GitLab":
        result = gitlab_migrate(data)
    elif source == "Bitbucket":
        result = bitbucket_migrate(data)
    else:
        return jsonify({"error": "Invalid source"}), 400

    return jsonify(result)