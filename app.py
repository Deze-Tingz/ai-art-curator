import os
import base64
import requests
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Initialize Flask app
app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = os.path.join("static", "uploads")
os.makedirs(app.config["UPLOAD_FOLDER"], exist_ok=True)

XAI_API_KEY = os.getenv("XAI_API_KEY")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/status", methods=["GET"])
def status():
    """Check xAI API status for frontend display"""
    try:
        status_check = requests.get("https://status.x.ai/api/v2/status.json", timeout=5)
        if status_check.status_code == 200:
            status_data = status_check.json()
            indicator = status_data["status"]["indicator"]
            description = status_data["status"]["description"]
            if indicator != "none":
                return jsonify({"status": "disrupted", "message": description})
            return jsonify({"status": "ok", "message": description})
        else:
            return jsonify({"status": "error", "message": "Could not reach status API"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

@app.route("/analyze", methods=["POST"])
def analyze():
    try:
        if "file" not in request.files:
            return jsonify({"error": "No file uploaded"}), 400

        file = request.files["file"]
        if file.filename == "":
            return jsonify({"error": "Empty filename"}), 400

        # Save uploaded image
        filename = secure_filename(file.filename)
        save_path = os.path.join(app.config["UPLOAD_FOLDER"], filename)
        file.save(save_path)
        print(f"💾 Saved file to {save_path}")

        # Step 1: Check xAI service status
        try:
            status_check = requests.get("https://status.x.ai/api/v2/status.json", timeout=5)
            if status_check.status_code == 200:
                status_data = status_check.json()
                indicator = status_data["status"]["indicator"]
                if indicator != "none":
                    return jsonify({
                        "error": "⚠️ xAI Service is currently disrupted. Please try again later.",
                        "service_status": status_data["status"]["description"]
                    }), 503
        except Exception as e:
            print(f"⚠️ Could not check xAI status: {e}")

        # Step 2: Encode image
        with open(save_path, "rb") as img:
            base64_img = base64.b64encode(img.read()).decode("utf-8")

        # Step 3: Select curator style
        curator = request.form.get("curator", "Professional Art Critic")

        # Step 4: xAI Vision API request
        response = requests.post(
            "https://api.x.ai/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {XAI_API_KEY}",
                "Content-Type": "application/json"
            },
            json={
                "model": "grok-2-vision-1212",
                "messages": [
                    {
                        "role": "system",
                        "content": f"You are {curator}, an AI art expert. Analyze the uploaded artwork with visual depth and creative insight."
                    },
                    {
                        "role": "user",
                        "content": [
                            {"type": "text", "text": "Please critique this artwork visually and thematically."},
                            {"type": "image_url", "image_url": f"data:image/jpeg;base64,{base64_img}"}
                        ]
                    }
                ],
                "temperature": 0.7
            },
            timeout=60
        )

        if response.status_code != 200:
            print(f"❌ API Error: {response.status_code} - {response.text}")
            return jsonify({"error": f"xAI API returned {response.status_code}"}), response.status_code

        data = response.json()
        if "choices" in data and len(data["choices"]) > 0:
            critique = data["choices"][0]["message"]["content"]
            return jsonify({"result": critique})
        else:
            return jsonify({"error": "No critique returned from xAI."}), 500

    except Exception as e:
        print(f"❌ Flask error: {e}")
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
