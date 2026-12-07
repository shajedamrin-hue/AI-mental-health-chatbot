from flask import Flask, render_template, request, jsonify
from chat import get_response

app = Flask(__name__)


@app.get("/")
def index_get():
    return render_template("base.html")


@app.post("/predict")
def predict():
    data = request.get_json()
    if not data or "message" not in data:
        return jsonify({"answer": "Please provide a valid message."}), 400

    text = data.get("message")
    if not text or not str(text).strip():
        return jsonify({"answer": "I'm here whenever you want to talk."}), 200

    response = get_response(text)
    message = {"answer": response}
    return jsonify(message)


if __name__ == "__main__":
    app.run(debug=True, port=5000)

