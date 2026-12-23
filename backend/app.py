from flask import Flask, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return jsonify({
        "message": "Backend is running successfully!"
    })

@app.route("/api/employees")
def employees():
    return jsonify({
        "employees": [
            {"id": 1, "name": "Priya", "role": "Cloud Intern"},
            {"id": 2, "name": "Alex", "role": "Developer"}
        ]
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)