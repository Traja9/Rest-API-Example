from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

# ---------- UI PAGES ----------
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/about")
def about():
    return render_template("about.html")


# ---------- REST API EXAMPLES ----------
# GET Example
@app.route("/api/data", methods=["GET"])
def api_get():
    return jsonify({"message": "Hello from Flask API!", "status": "success"})

# POST Example
@app.route("/api/add", methods=["POST"])
def api_add():
    data = request.get_json()
    name = data.get("name")
    age = data.get("age")
    return jsonify({"received": True, "name": name, "age": age})

# PUT Example
@app.route("/api/update/<int:id>", methods=["PUT"])
def api_update(id):
    data = request.get_json()
    return jsonify({"updated_id": id, "new_data": data})

# DELETE Example
@app.route("/api/delete/<int:id>", methods=["DELETE"])
def api_delete(id):
    return jsonify({"deleted_id": id, "status": "removed"})


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)

