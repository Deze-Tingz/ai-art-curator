# 🎨 AI Art Curator

**Critique, analyze, and understand art through AI — powered by xAI (Grok Vision)**

A Flask-based web application that provides insightful, witty critiques of uploaded artwork using Grok's advanced vision capabilities. Built for artists, designers, and art enthusiasts seeking AI-powered creative feedback.

![Python](https://img.shields.io/badge/Python-3.13-blue)
![Flask](https://img.shields.io/badge/Flask-3.1.2-green)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## ✨ Features

- 🖼️ **AI-Powered Art Critique** - Upload artwork and receive thoughtful analysis from Grok Vision
- 👁️ **Vision Analysis** - Covers composition, technique, emotional impact, and conceptual elements
- 🎨 **Beautiful UI** - Neon dark theme with smooth animations and loading states
- 📝 **Critique Logging** - All analyses saved with timestamps in `critiques_log.txt`
- 🖼️ **Multi-Format Support** - Accepts PNG, JPG, JPEG, and WEBP images (up to 16MB)
- ⚠️ **Error Handling** - Graceful error messages for network issues, timeouts, and API errors
- ✅ **File Validation** - Size limits and format checking for safety
- ⚡ **Real-time Feedback** - Spinner animations and smooth fade-in transitions

---

## 🚀 Quick Start

### Prerequisites

- Python 3.13 or higher
- xAI API Key ([Get one here](https://x.ai))
- pip (Python package manager)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/AI_Art_Curator.git
   cd AI_Art_Curator
   ```

2. **Create virtual environment** (recommended)
   ```bash
   python -m venv venv

   # Windows (PowerShell)
   venv\Scripts\activate

   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure API key**

   Create a `.env` file in the project root:
   ```env
   XAI_API_KEY=your_xai_api_key_here
   ```
### 🔑 Environment Setup

1. Copy `.env.example` → `.env`

2. Add your xAI API key

3. (Optional) Add other keys if needed

5. **Run the application**
   ```bash
   python app.py
   ```

6. **Open in browser**

   Navigate to `http://localhost:5000`

---

## 📁 Project Structure

```
AI_Art_Curator/
├── app.py                  # Flask backend with xAI integration
├── requirements.txt        # Python dependencies
├── .env                    # API key (not tracked in git)
├── .gitignore             # Git ignore rules
├── templates/
│   └── index.html         # Frontend UI
├── static/
│   ├── style.css          # Neon dark theme
│   └── uploads/           # Temporary image storage
└── critiques_log.txt      # Critique history (auto-generated)
```

---

## 🎯 How It Works

1. **Upload** - Select an image file (PNG, JPG, JPEG, or WEBP)
2. **Analyze** - Click "Analyze Artwork" button
3. **Processing** - Spinner animation while Grok Vision processes the image
4. **Review** - AI critique appears with smooth fade-in animation
5. **Logged** - Critique automatically saved with timestamp to `critiques_log.txt`

---

## 🛠️ Technical Stack

- **Backend:** Flask 3.1.2 (Python 3.13)
- **AI Model:** xAI Grok 2 Vision (grok-2-vision-1212)
- **Frontend:** HTML5, CSS3, Vanilla JavaScript (ES6+)
- **Styling:** Custom neon dark theme with Poppins font
- **API:** xAI Chat Completions API (OpenAI-compatible format)
- **Image Processing:** Base64 encoding with MIME type detection

---

## 📝 API Integration

### Request Format

The app uses xAI's vision-capable model with proper multipart content:

```python
payload = {
    "model": "grok-2-vision-1212",
    "messages": [
        {
            "role": "system",
            "content": "You are a witty yet insightful AI art critic..."
        },
        {
            "role": "user",
            "content": [
                {
                    "type": "text",
                    "text": "Please analyze this artwork..."
                },
                {
                    "type": "image_url",
                    "image_url": {
                        "url": "data:image/jpeg;base64,..."
                    }
                }
            ]
        }
    ],
    "temperature": 0.7,
    "max_tokens": 500
}
```

### Response Format

Success:
```json
{
  "result": "This artwork demonstrates strong compositional balance..."
}
```

Error:
```json
{
  "error": "Error message here"
}
```

---

## 🔧 Configuration

### Supported Image Formats
- PNG (`.png`)
- JPEG (`.jpg`, `.jpeg`)
- WebP (`.webp`)

### File Size Limit
- Maximum: 16MB per image
- Configurable in `app.py` via `MAX_CONTENT_LENGTH`

### API Settings
- **Model:** `grok-2-vision-1212` (xAI's vision-capable model)
- **Max Tokens:** 600 (response length)
- **Image Encoding:** Base64 data URLs (HTTPS not required)
- **Endpoint:** `https://api.x.ai/v1/chat/completions`

---

## 🚨 Troubleshooting

### "API key not configured" error
- ✅ Ensure `.env` file exists in project root
- ✅ Check format: `XAI_API_KEY=your_actual_key`
- ✅ Verify key is valid on [x.ai](https://x.ai)
- ✅ Restart Flask app after adding `.env`

### "Request timed out" error
- ✅ Check internet connection
- ✅ Large images may take 20-30 seconds to process
- ✅ Try with a smaller image file

### Critique not appearing
- ✅ Open browser DevTools (F12) → Console tab for errors
- ✅ Check Flask terminal output for backend errors
- ✅ Verify API key has sufficient credits/quota
- ✅ Check network tab for failed requests

### Import errors
- ✅ Ensure virtual environment is activated
- ✅ Run `pip install -r requirements.txt` again
- ✅ Verify Python version: `python --version` (should be 3.13+)

### File upload issues
- ✅ Ensure file is under 16MB
- ✅ Check file extension is PNG/JPG/JPEG/WEBP
- ✅ Verify `static/uploads/` folder exists (created automatically)

---

## 🎨 Future Improvements

### 1. **AI Style Classification & Contextualized Critique**

Automatically detect artistic style (Impressionism, Abstract, Realism, etc.) before generating critique for more contextual feedback.

**Features:**
- Pre-analysis style detection using computer vision
- Style-specific critique templates
- Art history context integration
- Educational value for students

**Implementation:**
- Add pre-processing with image classification model
- Create art style taxonomy database
- Adjust system prompts based on detected style
- Display style badge in UI

**Tech Stack:** Transfer learning with ResNet/EfficientNet, custom art style dataset

---

### 2. **Gallery Mode with Portfolio Comparison**

Upload multiple artworks and compare critiques side-by-side to track artistic progress over time.

**Features:**
- Multi-upload interface with drag & drop
- Grid gallery view with thumbnails
- Side-by-side critique comparison
- Progress tracking timeline
- Export comparison reports as PDF

**Implementation:**
- Add session storage for multiple uploads
- Create responsive grid layout
- Build comparison UI with split view
- Add chart visualization for feedback trends
- PDF export with ReportLab

**Tech Stack:** IndexedDB for browser storage, Chart.js for analytics, ReportLab for PDF

---

### 3. **Curator Persona Selector** ✅ IMPLEMENTED

Choose different AI critic personalities for varied perspectives. **Currently includes 10 personas:**

**Features:**
- 5+ curator personas with unique voices
- Personality traits: tone, focus area, detail level
- Save preferred persona in localStorage
- Persona comparison mode

**Available Personas:**
- 🎨 **Street Artist** - Urban, edgy perspective
- 👔 **Professional Curator** - Balanced, museum-quality analysis
- 📚 **Modern Art Professor** - Academic and theoretical
- 💻 **Digital Critic** - Tech-focused, contemporary
- ⚪ **Minimalist Purist** - Form and simplicity
- 💚 **Emotional Empath** - Feelings and impact
- 🏛️ **Gallery Owner** - Commercial viability
- 🚀 **Futurist Designer** - Innovation and trends
- 🌍 **Cultural Historian** - Context and heritage
- 👀 **Casual Viewer** - Everyday perspective

**Status:** ✅ Fully implemented with dropdown selector in UI

---

## 📄 License

MIT License

Copyright (c) 2025 Val John

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.

---

## 👨‍💻 Developer

**Val John**
AI Consultant & FIU Computer Science Graduate
Building AI-powered creative tools

🔗 Connect:
- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [Your LinkedIn](https://linkedin.com/in/yourprofile)
- Portfolio: [your-portfolio.com](https://your-portfolio.com)

---

## 🙏 Acknowledgments

- **xAI** for Grok Vision API
- **Flask** for the excellent web framework
- **Google Fonts** for Poppins typeface
- **The art community** for inspiration

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome!

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

Please ensure code follows existing style and includes appropriate comments.

---

## 📊 Project Status

✅ **Production Ready**

- Core critique functionality: ✅ Complete
- Error handling: ✅ Complete
- UI/UX polish: ✅ Complete
- Logging system: ✅ Complete
- Documentation: ✅ Complete

---

**Built with ❤️ by Val John**
*Empowering artists with AI-driven insights*
