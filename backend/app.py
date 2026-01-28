from flask import Flask, send_from_directory
from routes.migrate_route import migrate_bp
import os

app = Flask(__name__)

# Blueprint register
app.register_blueprint(migrate_bp)

# 👉 FRONTEND SERVE KARNE KE LIYE
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
FRONTEND_DIR = os.path.join(BASE_DIR, "..", "fronted")

@app.route("/")
def home():
    return send_from_directory(FRONTEND_DIR, "index.html")

@app.route("/<path:path>")
def static_files(path):
    return send_from_directory(FRONTEND_DIR, path)

if __name__ == "__main__":
    app.run(debug=True)