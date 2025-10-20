import os
import base64
import requests
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from dotenv import load_dotenv

# Load API key
load_dotenv()
XAI_API_KEY = os.getenv("XAI_API_KEY")

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = "static/uploads"
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp"}

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
@app.route("/analyze", methods=["POST"])
def analyze_art():
    try:
        # Confirm key loaded
        print("🔑 Using key:", os.getenv("XAI_API_KEY")[:10], "...")

        # Validate upload
        if "image" not in request.files:
            return jsonify({"error": "No image uploaded"}), 400

        image = request.files["image"]
        if image.filename == "":
            return jsonify({"error": "Empty filename"}), 400

        # Save and encode
        filename = secure_filename(image.filename)
        filepath = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        image.save(filepath)

        with open(filepath, "rb") as f:
            img_data = base64.b64encode(f.read()).decode("utf-8")

        # --- xAI API request ---
        url = "https://api.x.ai/v1/chat/completions"
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {os.getenv('XAI_API_KEY')}"
        }
        payload = {
            "model": "grok-2",
            "messages": [
                {"role": "system", "content": "You are a witty yet insightful AI art critic. Analyze the submitted artwork visually and conceptually."},
                {"role": "user", "content": f"Here is an artwork (base64 image data below). Please give a concise critique:\n\n{img_data}"}
            ]
        }

        print("📡 Sending request to Grok...")
        response = requests.post(url, headers=headers, json=payload)
        print("📥 Status:", response.status_code)

        # Log the full response for debugging
        print("🧾 Response JSON:", response.text[:1000], "..." if len(response.text) > 1000 else "")

        if response.status_code != 200:
            return jsonify({"error": f"xAI API error {response.status_code}", "details": response.text}), 500

        data = response.json()
        critique = data.get("choices", [{}])[0].get("message", {}).get("content", "No critique received.")
        print("🎨 Grok critique:", critique)

        return jsonify({"critique": critique})

    except Exception as e:
        print("❌ ERROR:", str(e))
        return jsonify({"error": str(e)}), 500



if __name__ == "__main__":
    app.run(debug=True)
