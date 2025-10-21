import os
import base64
from datetime import datetime
from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# --- Flask Setup ---
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = os.path.join('static', 'uploads')
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'webp'}
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# --- xAI Client Setup ---
XAI_API_KEY = os.getenv("XAI_API_KEY")
if not XAI_API_KEY:
    raise ValueError("XAI_API_KEY not found in environment variables. Please check your .env file.")

client = OpenAI(
    api_key=XAI_API_KEY,
    base_url="https://api.x.ai/v1"
)

# --- Helper Functions ---
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

def log_critique(filename, persona, critique):
    """Log critique to critiques_log.txt with timestamp"""
    try:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        with open("critiques_log.txt", "a", encoding="utf-8") as log_file:
            log_file.write(f"\n{'='*80}\n")
            log_file.write(f"[{timestamp}]\n")
            log_file.write(f"Image: {filename}\n")
            log_file.write(f"Persona: {persona}\n")
            log_file.write(f"{'-'*80}\n")
            log_file.write(f"{critique}\n")
            log_file.write(f"{'='*80}\n")
    except Exception as e:
        print(f"Warning: Failed to log critique: {e}")

# --- Routes ---
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/status')
def status():
    """Check if xAI API is accessible"""
    try:
        # Quick test to verify API key and connectivity
        test_response = client.models.list()
        return jsonify({"status": "ok"})
    except Exception as e:
        print(f"[!] API Status Check Failed: {str(e)}")
        return jsonify({"status": "unavailable", "error": str(e)}), 503

@app.route('/analyze', methods=['POST'])
def analyze():
    filename = None
    try:
        print("[*] Received analyze request")

        # --- Validate File ---
        if 'file' not in request.files:
            return jsonify({"error": "No file provided"}), 400

        file = request.files['file']
        if file.filename == '' or not allowed_file(file.filename):
            return jsonify({"error": "Invalid file type. Please upload PNG, JPG, JPEG, or WEBP"}), 400

        filename = secure_filename(file.filename)
        save_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
        file.save(save_path)

        print(f"[+] Saved file to {save_path}")

        # --- Prepare Image as Base64 ---
        persona = request.form.get("persona", "Professional Curator")

        # Read and encode image as base64
        with open(save_path, "rb") as image_file:
            image_data = base64.b64encode(image_file.read()).decode('utf-8')

        # Determine MIME type from file extension
        file_ext = filename.rsplit('.', 1)[1].lower()
        mime_type = {
            'png': 'image/png',
            'jpg': 'image/jpeg',
            'jpeg': 'image/jpeg',
            'webp': 'image/webp'
        }.get(file_ext, 'image/jpeg')

        # Create data URL
        image_url = f"data:{mime_type};base64,{image_data}"

        print(f"[*] Encoded image as base64 ({len(image_data)} bytes)")

        # --- Call Grok API ---
        print(f"[*] Sending to Grok as persona: {persona}")
        response = client.chat.completions.create(
            model="grok-2-vision-1212",
            messages=[
                {
                    "role": "system",
                    "content": "You are an insightful art critic specializing in all forms of visual art."
                },
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": f"Analyze this artwork as a {persona}. Provide emotional tone, composition analysis, and creative interpretation."},
                        {"type": "image_url", "image_url": {"url": image_url}}
                    ]
                }
            ],
            max_tokens=600,
        )

        # --- Parse Response ---
        critique = response.choices[0].message.content
        print("[+] Received critique from Grok!")

        # --- Log Critique ---
        log_critique(filename, persona, critique)

        return jsonify({"result": critique})

    except FileNotFoundError:
        return jsonify({"error": "File upload failed. Please try again."}), 500
    except ConnectionError:
        return jsonify({"error": "Network error. Please check your internet connection."}), 503
    except TimeoutError:
        return jsonify({"error": "Request timed out. Please try again."}), 504
    except Exception as e:
        error_msg = str(e)
        print(f"[!] Error: {error_msg}")

        # Provide user-friendly error messages
        if "api_key" in error_msg.lower() or "unauthorized" in error_msg.lower():
            return jsonify({"error": "Invalid API key. Please check your .env file."}), 401
        elif "rate" in error_msg.lower() or "quota" in error_msg.lower():
            return jsonify({"error": "API rate limit exceeded. Please try again later."}), 429
        else:
            return jsonify({"error": f"An error occurred: {error_msg}"}), 500

# --- Run Server ---
if __name__ == '__main__':
    print("="*60)
    print("  AI Art Curator - Powered by xAI Grok")
    print("="*60)
    app.run(debug=True)
