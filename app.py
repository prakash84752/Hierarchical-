import numpy as np
import joblib
from flask import Flask, request, jsonify

app = Flask(__name__)

MODEL_PATH = "hierarchical_model.pkl"

# Load model correctly
model = joblib.load(MODEL_PATH)

@app.route("/", methods=["GET"])
def home():
    return jsonify({"status": "API is running"})

@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        features = data.get("features")
        if features is None:
            return jsonify({"error": "Missing 'features'"}), 400

        X = np.array(features).reshape(1, -1)
        prediction = model.predict(X)

        return jsonify({"prediction": prediction.tolist()})

    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
