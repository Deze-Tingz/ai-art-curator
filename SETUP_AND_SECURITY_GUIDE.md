# 🧠 AI Art Curator — Secure Environment & GitHub Setup Guide  

This guide ensures your **AI Art Curator Flask app** (powered by xAI Grok) can be shared publicly on GitHub without exposing sensitive information — while keeping setup seamless for anyone who clones your repo.

---

## 🎯 Objectives

✅ Keep your API keys and local data private  
✅ Let others clone and run the project easily  
✅ Prevent runtime errors when environment variables are missing  

---

## 🧩 1. Create a `.gitignore`

Add this to the root of your project as `.gitignore`:

```
# Environment
.env
*.env

# Python
__pycache__/
*.pyc
venv/
env/

# IDEs
.vscode/
.idea/

# Uploads and temp
uploads/
*.log
```

This ensures your private `.env`, virtual environment folders, and cached files are never pushed to GitHub.

---

## 🧩 2. Add a `.env.example`

Create a file called `.env.example` in your project root:

```
# 🧠 AI Art Curator Environment Template

# xAI (Grok) API key
XAI_API_KEY=your_xai_api_key_here

# (Optional) Anthropic key — if you later add Claude support
ANTHROPIC_API_KEY=your_claude_api_key_here
```

📝 **Instructions:**  
Copy this file to `.env` and replace the placeholder values with your own keys before running the app.

---

## 🧩 3. Update `app.py` for Safe Key Loading

At the top of `app.py`, load `.env` safely and prevent crashes if missing:

```python
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

api_key = os.getenv("XAI_API_KEY")

if not api_key:
    print("⚠️  No XAI_API_KEY found. Please create a .env file (see .env.example).")
    api_key = "demo"  # fallback for testing, prevents crash

# Example client setup (keep your real code here)
from openai import OpenAI
client = OpenAI(api_key=api_key, base_url="https://api.x.ai/v1")
```

---

## 🧩 4. Add a Quick Verification Script (`verify_env.py`)

Create a file called `verify_env.py`:

```python
import os
from dotenv import load_dotenv

load_dotenv()

print("🔍 Verifying environment variables...\n")

required_vars = ["XAI_API_KEY"]
missing = []

for var in required_vars:
    if not os.getenv(var):
        missing.append(var)
        print(f"⚠️  Missing: {var}")
    else:
        print(f"✅ Found: {var}")

if missing:
    print("\n⚠️  Some environment variables are missing. Copy `.env.example` → `.env` and fill in the values.")
else:
    print("\n🎉 All environment variables are set. You’re ready to run `python app.py`!")
```

Run it once before starting the app:
```bash
python verify_env.py
```

---

## 🧩 5. Update the README.md

Add this snippet under **Setup Instructions**:

```markdown
### 🔑 Environment Setup

1. Copy `.env.example` → `.env`
2. Add your xAI API key
3. (Optional) Add other keys if needed
4. Run:
   ```bash
   python app.py
   ```
5. Visit http://127.0.0.1:5000
```

---

## 🧩 6. Push to GitHub

Once all files are in place, commit only safe files:

```bash
git add .gitignore .env.example verify_env.py README.md app.py
git commit -m "secure: added environment setup and verification script"
git push origin main
```

Your `.env` will never be uploaded — but collaborators can still run the project instantly by using `.env.example`.

---

## ✅ Summary

| File | Purpose |
|------|----------|
| `.gitignore` | Prevents secrets and local data from being committed |
| `.env.example` | Template for safe environment setup |
| `.env` | Your private key file (never shared) |
| `verify_env.py` | Sanity check before running the app |
| `README.md` | Guides users through setup |

---

### ✨ Pro Tip
If deploying on Render, Railway, or Replit — set your environment variables in their dashboards (not via `.env`).
