import os
import traceback

print("🔍 Starting environment check...")

try:
    from dotenv import load_dotenv
except ImportError:
    print("❌ Missing dependency: python-dotenv. Run:")
    print("   pip install python-dotenv")
    raise SystemExit

try:
    print("📂 Current working directory:", os.getcwd())

    if not os.path.exists(".env"):
        print("⚠️  .env file not found in this directory.")
    else:
        print("✅ Found .env file.")

    load_dotenv(dotenv_path=".env")
    api_key = os.getenv("XAI_API_KEY")

    if api_key:
        print("✅ XAI_API_KEY loaded successfully!")
        print("🔑 Key starts with:", api_key[:10], "...")
    else:
        print("❌ XAI_API_KEY missing or not being read.")

except Exception as e:
    print("🚨 Crash detected:")
    print(traceback.format_exc())
