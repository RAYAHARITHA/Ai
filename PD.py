from flask import Flask, request, jsonify, render_template
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing import image
import numpy as np
import os

app = Flask(__name__)

# Load the trained model
MODEL_PATH = "plant_disease_model.keras"  # Ensure this path is correct
try:
    model = load_model(MODEL_PATH)
    print("Model loaded successfully!")
except Exception as e:
    print("Error loading model:", e)
    model = None

# Define class labels (modify according to your dataset)
CLASS_LABELS = ["Bacterial Spot", "Early Blight", "Late Blight", "Leaf Mold", "Healthy"]  # Update these


def preprocess_image(img_path):
    """Preprocess image to match model input format."""
    img = image.load_img(img_path, target_size=(224, 224))  # Change size if needed
    img_array = image.img_to_array(img)
    img_array = np.expand_dims(img_array, axis=0)  # Add batch dimension
    img_array = img_array / 255.0  # Normalize if required by your model
    return img_array


@app.route("/")
def home():
    return render_template("plant.html")  # Ensure 'plant.html' exists in templates folder


@app.route("/predict", methods=["POST"])
def predict():
    """Handle image upload and return prediction."""
    if "file" not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({"error": "No selected file"}), 400

    try:
        # Save the file temporarily
        file_path = os.path.join("uploads", file.filename)
        file.save(file_path)

        # Preprocess image
        img_array = preprocess_image(file_path)

        # Make prediction
        if model:
            prediction = model.predict(img_array)
            predicted_class = CLASS_LABELS[np.argmax(prediction)]
            confidence = np.max(prediction)

            return jsonify({"disease": predicted_class, "confidence": float(confidence)})
        else:
            return jsonify({"error": "Model not loaded"}), 500

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    if not os.path.exists("uploads"):
        os.makedirs("uploads")  # Create uploads directory if not exists
    app.run(debug=True)
