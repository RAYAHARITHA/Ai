from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route("/", methods=["GET"])
def home():
    return "Flask Server is Running!"

# Dictionary of plant diseases with explanations and solutions
disease_info = {
   "bacterial leaf spot": {
    "description": "Bacterial Leaf Spot is a plant disease caused by bacterial pathogens, leading to dark, water-soaked lesions on leaves.",
    "causes": "It spreads through contaminated seeds, water, and plant debris, thriving in warm, humid conditions.",
    "symptoms": "Small, dark, water-soaked spots on leaves that may turn yellow or have a halo effect, leading to leaf drop.",
    "treatment": "Use copper-based bactericides, remove infected leaves, and ensure proper air circulation to prevent moisture buildup."
},

    "powdery mildew": {
        "description": "Powdery mildew is a fungal disease that creates white powder-like spots on leaves and stems.",
        "causes": "It thrives in warm, dry conditions and spreads via fungal spores.",
        "symptoms": "White, powdery spots on leaves, curling leaves, stunted growth.",
        "treatment": "Use neem oil, sulfur-based fungicides, or a mixture of baking soda and water."
    },
    "late blight": {
        "description": "Late blight is a serious fungal disease that affects tomatoes and potatoes, causing rapid decay.",
        "causes": "It spreads in wet, humid conditions and is caused by the fungus *Phytophthora infestans*.",
        "symptoms": "Dark, water-soaked spots on leaves, stems, and fruit; white fungal growth in humid weather.",
        "treatment": "Remove infected plants, apply copper-based fungicides, and avoid overhead watering."
    },
    "bacterial wilt": {
        "description": "Bacterial wilt is a disease that causes sudden wilting and plant death.",
        "causes": "It is caused by bacteria (*Ralstonia solanacearum*) that block water transport.",
        "symptoms": "Leaves suddenly wilt, often without yellowing; plant collapses.",
        "treatment": "Use resistant plant varieties, practice crop rotation, and remove infected plants."
    },
    "leaf rust": {
        "description": "Leaf rust is a fungal disease that causes orange or brown pustules on leaves.",
        "causes": "Caused by fungal spores that spread in humid conditions.",
        "symptoms": "Rust-colored spots on the underside of leaves, leading to premature leaf drop.",
        "treatment": "Apply fungicides, remove infected leaves, and increase air circulation around plants."
    },
    "mosaic virus": {
        "description": "Mosaic virus causes mottled yellow patterns on leaves and stunts plant growth.",
        "causes": "Spread by insects like aphids or through infected plant material.",
        "symptoms": "Yellow-green mosaic patterns on leaves, distorted growth.",
        "treatment": "Control insect vectors, remove infected plants, and use virus-resistant varieties."
    }
}

@app.route("/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json()
        if not data or "message" not in data:
            return jsonify({"error": "Invalid request. Please provide a message."}), 400
        
        user_message = data["message"].strip().lower()  # Convert input to lowercase
        bot_reply = "I'm LeafDoc!."

        # Check if the user's query contains a known disease
        for disease, details in disease_info.items():
            if disease in user_message:
                bot_reply = (
                    f"🌱 **{disease.title()}**\n"
                    f"📝 {details['description']}\n"
                    f"🦠 **Causes:** {details['causes']}\n"
                    f"⚠ **Symptoms:** {details['symptoms']}\n"
                    f"💡 **Treatment/Suggestions:** {details['treatment']}"
                )
                break

        return jsonify({"reply": bot_reply})
    
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0")
