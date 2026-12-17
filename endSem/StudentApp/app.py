
from flask import Flask, render_template, request, jsonify
import os
import json
import uuid

app = Flask(__name__)

# Folder where actual data will be stored
DATA_FOLDER = "data_store"
os.makedirs(DATA_FOLDER, exist_ok=True)


@app.route("/")
def home():
    return render_template("index.html")


# SAVE DATA
@app.route("/save", methods=["POST"])
def save_data():
    data = request.json

    name = data.get("name", "").strip()
    information = data.get("information", "").strip()

    if not name or not information:
        return jsonify({
            "message": "Please enter name and information."
        }), 400

    # Check whether the same name already exists
    for filename in os.listdir(DATA_FOLDER):
        if filename.endswith(".json"):
            path = os.path.join(DATA_FOLDER, filename)

            with open(path, "r", encoding="utf-8") as file:
                record = json.load(file)

            if record["name"].casefold() == name.casefold():
                return jsonify({
                    "message": "This name already exists. Search to find its location.",
                    "path": path
                }), 409

    # Create a unique file for the new record
    filename = f"record_{uuid.uuid4().hex}.json"
    filepath = os.path.join(DATA_FOLDER, filename)

    record = {
        "name": name,
        "information": information
    }

    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(record, file, indent=4)

    return jsonify({
        "message": "Data successfully saved!",
        "path": filepath
    })


# SEARCH / RETRIEVE DATA
@app.route("/search", methods=["POST"])
def search_data():
    data = request.json
    search_name = data.get("name", "").strip()

    if not search_name:
        return jsonify({
            "message": "Please enter a name to search."
        }), 400

    for filename in os.listdir(DATA_FOLDER):
        if filename.endswith(".json"):
            filepath = os.path.join(DATA_FOLDER, filename)

            with open(filepath, "r", encoding="utf-8") as file:
                record = json.load(file)

            if record["name"].casefold() == search_name.casefold():
                return jsonify({
                    "found": True,
                    "message": "Data found in your storage!",
                    "path": filepath
                })

    return jsonify({
        "found": False,
        "message": "Data not found. Please save it as a new record."
    })


if __name__ == "__main__":
    app.run(debug=True)
