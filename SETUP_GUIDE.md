# 🚀 AI Video Assistant - Complete Setup Guide

Follow these steps to get the AI Video Assistant running on your system.

## 📋 Prerequisites Checklist

- [ ] Python 3.10 or higher installed
- [ ] Internet connection (for Groq API)
- [ ] ~2GB free disk space
- [ ] ~8GB RAM recommended

---

## Step 1️⃣: Install FFmpeg (Required)

FFmpeg is essential for audio processing. Choose your OS:

### 🐧 Linux (Ubuntu/Debian)
```bash
sudo apt-get update
sudo apt-get install ffmpeg

# Verify installation
ffmpeg -version
```

### 🍎 macOS
```bash
# Using Homebrew (install Homebrew first if needed: https://brew.sh)
brew install ffmpeg

# Verify installation
ffmpeg -version
```

### 🪟 Windows

**Option A: Using Chocolatey**
```bash
choco install ffmpeg

# Verify
ffmpeg -version
```

**Option B: Manual Download**
1. Download from: https://ffmpeg.org/download.html
2. Extract to a folder
3. Add to PATH environment variable

**Option C: Using conda**
```bash
conda install ffmpeg
```

---

## Step 2️⃣: Get Your Free Groq API Key

1. **Visit Groq Console**: https://console.groq.com/keys
2. **Sign up** using:
   - Google account, OR
   - GitHub account, OR
   - Email

3. **Create API Key**:
   - Click "Create New API Key"
   - Give it a name (e.g., "AI Video Assistant")
   - Copy the key (you'll use it in Step 5)

4. **Note**: Groq's free tier provides:
   - Generous rate limits
   - Access to powerful models (Mixtral, Llama2, Gemma)
   - Perfect for testing and development

---

## Step 3️⃣: Create Project Directory

```bash
# Create and enter project directory
mkdir ai-video-assistant
cd ai-video-assistant
```

---

## Step 4️⃣: Copy Project Files

Copy all these files to your project directory:
- `app.py`
- `main.py`
- `test.py`
- `audio_processor.py`
- `transcriber.py`
- `summarizer.py`
- `extractor.py`
- `rag_engine.py`
- `requirements.txt`
- `.env.sample`
- `README.md`

Your directory should look like:
```
ai-video-assistant/
├── app.py
├── main.py
├── test.py
├── audio_processor.py
├── transcriber.py
├── summarizer.py
├── extractor.py
├── rag_engine.py
├── requirements.txt
├── .env.sample
└── README.md
```

---

## Step 5️⃣: Configure Environment Variables

### Create .env File

```bash
# Linux/macOS
cp .env.sample .env
nano .env

# Windows (PowerShell)
copy .env.sample .env
notepad .env
```

### Edit .env

Open `.env` and update with your Groq API key:

```env
# Paste your Groq API key here
GROQ_API_KEY=gsk_your_actual_key_here

# Keep these as default
LLM_MODEL=mixtral-8x7b-32768
EMBEDDING_MODEL=all-MiniLM-L6-v2
AUDIO_CHUNK_DURATION_MS=600000
CHROMA_DB_PATH=./chroma_db
LOG_LEVEL=INFO
```

**⚠️ Important**: 
- Never share your `.env` file
- Add to `.gitignore` if using Git:
  ```bash
  echo ".env" >> .gitignore
  ```

---

## Step 6️⃣: Install Python Dependencies

### Option A: pip (Recommended)

```bash
# Ensure pip is updated
pip install --upgrade pip

# Install all dependencies
pip install -r requirements.txt

# This installs:
# - groq (Groq API client)
# - langchain (LLM framework)
# - streamlit (Web UI)
# - chromadb (Vector database)
# - yt-dlp (YouTube downloader)
# - pydub (Audio processing)
# - and more...
```

**If this fails**, try installing in smaller batches:
```bash
pip install groq langchain langchain-groq langchain-community
pip install chromadb sentence-transformers langchain-huggingface
pip install streamlit yt-dlp pydub ffmpeg-python
pip install python-dotenv requests tqdm
```

### Option B: conda

```bash
# Create virtual environment
conda create -n ai-video python=3.11

# Activate environment
conda activate ai-video

# Install dependencies
pip install -r requirements.txt
```

### Verify Installation

```bash
python -c "import groq; print('✓ Groq installed')"
python -c "import streamlit; print('✓ Streamlit installed')"
python -c "import langchain; print('✓ LangChain installed')"
python -c "import chromadb; print('✓ ChromaDB installed')"
```

---

## Step 7️⃣: Test the Setup

### Quick Test (CLI)

```bash
python test.py
```

This will:
- Download a sample YouTube video
- Process audio
- Transcribe using Groq
- Generate summary, title, etc.

**Expected output**:
```
======================================================================
🎬 AI VIDEO ASSISTANT - TEST PIPELINE
======================================================================

🔊 Step 1: Processing audio input...
  📥 Downloading from YouTube...
  ✓ Downloaded: ...
  📂 Splitting audio into chunks...
  ✓ Created X chunks

📝 Step 2: Transcribing audio...
  Chunk 1/X: ✓ Transcribed...

✅ Step 3: Generating title...
📌 TITLE: [Generated Title]

📋 Step 4: Summarizing transcript...
✅ Step 5: Extracting action items...
...and so on
```

---

## Step 8️⃣: Run the Application

### Option A: Command Line Interface (CLI)

```bash
python main.py
```

**Workflow**:
1. Paste YouTube URL or file path
2. Choose language (english/hinglish)
3. Wait for processing
4. Chat with your meeting transcript

**Example**:
```
🎬 Welcome to AI Video Assistant

📥 Enter YouTube URL or local file path: https://www.youtube.com/watch?v=...
🌐 Language (english/hinglish) [default: english]: english

[Processing happens...]

✅ PIPELINE COMPLETE - RESULTS
═══════════════════════════════════════════════════════════════════
📌 Title: Meeting Title

📋 Summary: 
[Summary text...]

✅ Action Items:
1. Action item 1
2. Action item 2

💬 Chat with your meeting (type 'exit' to quit)
You: What were the main decisions?
🤖 Assistant: [AI-generated answer]
```

### Option B: Streamlit Web UI (Recommended)

```bash
streamlit run app.py
```

**What happens**:
1. A web app opens automatically (or visit `http://localhost:8501`)
2. Beautiful dark-themed interface
3. Real-time pipeline status
4. Interactive chat interface

**Usage**:
1. Paste YouTube URL in sidebar
2. Select language
3. Click "Analyse"
4. View results
5. Chat with the meeting

---

## 🐛 Troubleshooting

### Issue: "groq module not found"
**Solution**:
```bash
pip install groq
# or
pip install -r requirements.txt
```

### Issue: "FFmpeg not found"
**Solution**: 
Make sure FFmpeg is installed and in PATH:
```bash
ffmpeg -version

# If not found, reinstall FFmpeg (see Step 1)
```

### Issue: "Groq API key invalid"
**Solution**:
1. Check `.env` file has correct key
2. Verify key at https://console.groq.com/keys
3. Make sure key starts with `gsk_`

### Issue: "CUDA out of memory" or "Memory error"
**Solution**:
```python
# Edit config to use CPU:
# In rag_engine.py, find:
embeddings = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2",
    model_kwargs={"device": "cpu"}  # Already set to CPU
)
```

### Issue: YouTube download fails
**Solution**:
1. Check internet connection
2. Try different YouTube URL
3. Or use local audio file instead

### Issue: "Permission denied" on Linux/macOS
**Solution**:
```bash
chmod +x main.py app.py test.py
python main.py
```

---

## ✅ Verification Checklist

After setup, verify:

- [ ] FFmpeg installed: `ffmpeg -version`
- [ ] Python dependencies: `pip list | grep groq`
- [ ] `.env` file created with API key
- [ ] Test runs successfully: `python test.py`
- [ ] Streamlit starts: `streamlit run app.py`
- [ ] Web UI opens at `http://localhost:8501`

---

## 🎯 Next Steps

### After Successful Setup:

1. **Try with different videos**:
   - YouTube videos
   - Local MP3 files
   - Different languages

2. **Experiment with prompts**:
   - Edit summarizer prompts
   - Add custom extraction types

3. **Deploy online** (optional):
   - Streamlit Cloud: https://streamlit.io/cloud
   - Heroku
   - Railway
   - Vercel

4. **Customize**:
   - Change LLM models
   - Adjust summarization style
   - Add new features

---

## 📱 Using Local Audio Files

Instead of YouTube:

```bash
python main.py

📥 Enter YouTube URL or local file path: /path/to/audio.mp3
🌐 Language: english

# Supported formats: MP3, WAV, M4A, FLAC, OGG, MP4, WebM
```

---

## ⚡ Performance Optimization

### For faster processing:
```env
# Reduce audio chunk size (default 10 min)
AUDIO_CHUNK_DURATION_MS=300000  # 5 minutes
```

### For better quality:
```env
# Use larger LLM model (slower but better)
LLM_MODEL=llama2-70b-4096
```

### For lower memory:
```env
# Use lighter embedding model (slightly less accurate)
EMBEDDING_MODEL=all-MiniLM-L6-v2  # already default
```

---

## 🎓 Learning Resources

- **Groq API**: https://console.groq.com/docs
- **LangChain**: https://python.langchain.com
- **Streamlit**: https://docs.streamlit.io
- **ChromaDB**: https://docs.trychroma.com

---

## 🆘 Still Having Issues?

1. **Check console errors**: Copy full error message
2. **Review README.md**: Full documentation
3. **Check `.env` file**: Correct API key?
4. **Verify internet**: Groq API requires connection
5. **Update packages**: `pip install --upgrade -r requirements.txt`

---

## 🎉 You're All Set!

Congratulations! Your AI Video Assistant is ready to use.

**Start with**:
```bash
# For CLI
python main.py

# For Web UI (recommended)
streamlit run app.py
```

Enjoy analyzing your meetings! 🚀

---

**Last Updated**: June 2024  
**Version**: 2.0 (Groq Edition)  
**Status**: ✅ Fully Tested & Working
