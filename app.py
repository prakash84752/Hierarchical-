import pickle
import numpy as np
from flask import Flask, request, jsonify

app = Flask(__name__)

# Load the trained model
MODEL_PATH = "hierarchical_model.pkl"
with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "API is running"})

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        if data is None:
            return jsonify({"error": "No JSON data provided"}), 400

        # Expecting input like: {"features": [1, 2, 3, 4]}
        features = data.get("features")

        if features is None:
            return jsonify({"error": "Missing 'features' field"}), 400

        X = np.array(features).reshape(1, -1)

        prediction = model.predict(X)

        return jsonify({
            "prediction": prediction.tolist()
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
