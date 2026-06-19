# 🎬 AI Video Assistant - Groq Edition

A powerful AI-powered tool to transcribe, summarize, and chat with YouTube videos and local audio files using **Groq API** (free tier available).

## ✨ Features

- **🎥 Multi-Source Input**: YouTube URLs or local audio files (MP3, WAV, M4A, FLAC, OGG)
- **📝 Fast Transcription**: Powered by Groq's Whisper API
- **🏷️ Auto Title Generation**: AI-generated meeting titles
- **📋 Smart Summarization**: Concise meeting summaries
- **🔍 Information Extraction**: 
  - Action items
  - Key decisions
  - Open questions
- **🧠 RAG-Powered Chat**: Ask questions about your meeting using LangChain + ChromaDB
- **🎨 Beautiful UI**: Streamlit web interface with dark theme
- **🌐 Multi-Language**: English & Hinglish support

## 📋 Requirements

### System Requirements
- **Python 3.10+**
- **FFmpeg** (for audio processing)
- **Groq API Key** (free)

### Installing FFmpeg

#### Ubuntu/Debian
```bash
sudo apt-get update
sudo apt-get install ffmpeg
```

#### macOS (Homebrew)
```bash
brew install ffmpeg
```

#### Windows (Chocolatey)
```bash
choco install ffmpeg
```

#### Or use conda
```bash
conda install ffmpeg
```

## 🚀 Quick Start

### 1. Clone/Setup Project
```bash
# Create a project directory
mkdir ai-video-assistant
cd ai-video-assistant

# Copy all the provided files here
```

### 2. Get Groq API Key (Free)
1. Visit: **https://console.groq.com/keys**
2. Sign up (Google, GitHub, or email)
3. Create an API key
4. Copy the key

### 3. Setup Environment
```bash
# Create .env file
cp .env.sample .env

# Edit .env and add your Groq API key
# On Linux/macOS:
nano .env

# On Windows:
notepad .env
```

Add your API key:
```
GROQ_API_KEY=your_api_key_here
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Run the Application

#### Option A: Command Line
```bash
python main.py
```

Then follow the prompts:
```
📥 Enter YouTube URL or local file path: https://www.youtube.com/watch?v=...
🌐 Language (english/hinglish) [default: english]: english
```

#### Option B: Streamlit Web UI (Recommended)
```bash
streamlit run app.py
```

Then open: **http://localhost:8501**

## 📁 Project Structure

```
ai-video-assistant/
├── app.py                  # Streamlit web interface
├── main.py                 # CLI interface
├── test.py                 # Test script
├── audio_processor.py      # Audio processing & YouTube download
├── transcriber.py          # Groq Whisper transcription
├── summarizer.py           # LLM-based summarization
├── extractor.py            # Information extraction
├── rag_engine.py           # RAG Q&A system
├── requirements.txt        # Python dependencies
├── .env.sample             # Environment variables template
├── .env                    # Your API keys (CREATE THIS)
└── README.md              # This file
```

## 🔧 How It Works

### Pipeline Flow

```
Input (YouTube/Local File)
    ↓
[Audio Processing] → Download & chunk audio
    ↓
[Transcription] → Groq Whisper API
    ↓
[Analysis] → 4 parallel processes:
    ├─ Generate Title
    ├─ Summarize
    ├─ Extract Key Info
    └─ Build RAG Index
    ↓
[Output] → Results + Chat Interface
```

### Core Modules

#### `audio_processor.py`
- Downloads YouTube videos using `yt-dlp`
- Validates audio files
- Splits audio into chunks (optimal: 10 minutes)
- Uses `pydub` for format conversion

#### `transcriber.py`
- Uses **Groq Whisper API** for transcription
- Supports English and Hindi languages
- Automatic translation for Hindi to English

#### `summarizer.py`
- **Mixtral 8x7B** LLM for summarization
- Auto title generation
- Context-aware summaries

#### `extractor.py`
- Extracts action items
- Identifies key decisions
- Finds open questions
- Custom extraction support

#### `rag_engine.py`
- **LangChain** LCEL for RAG chain
- **ChromaDB** for vector storage
- **HuggingFace embeddings** (all-MiniLM-L6-v2)
- Groq LLM for answer generation

## 🌐 API Models Available

### Groq Transcription
- **whisper-large-v3-turbo**: Fast, accurate speech-to-text

### Groq LLM Models
- **mixtral-8x7b-32768**: 32K context, very fast (recommended)
- **llama2-70b-4096**: High quality but slower
- **gemma-7b-it**: Instruction-tuned, good balance

### Embeddings
- **all-MiniLM-L6-v2**: Fast, lightweight (recommended)
- **all-mpnet-base-v2**: Higher quality, slower

## 📊 Example Usage

### Via CLI
```bash
python main.py

📥 Enter YouTube URL or local file path: https://www.youtube.com/watch?v=dQw4w9WgXcQ
🌐 Language (english/hinglish) [default: english]: english

🔊 Processing audio input...
  📥 Downloading from YouTube...
  ✓ Downloaded: ...
  📂 Splitting audio into chunks...
  ✓ Created 3 chunks

📝 Transcribing audio chunks...
  Chunk 1/3: ✓ Transcribed...
  ...

✅ PIPELINE COMPLETE - RESULTS
═══════════════════════════════════════════════════════════════════
📌 Title: Meeting Title Generated

📋 Summary: 
[Summary text...]

✅ Action Items:
1. Action item 1
2. Action item 2
...

💬 Chat with your meeting (type 'exit' to quit)
You: What were the main decisions?
🤖 Assistant: [Answer based on transcript...]
```

### Via Streamlit Web UI
1. Open the app: `streamlit run app.py`
2. Enter YouTube URL or file path in sidebar
3. Select language
4. Click "Analyse"
5. View results and chat

## ⚙️ Configuration

Edit `.env` to customize:

```env
# Groq API key (required)
GROQ_API_KEY=your_key

# LLM model
LLM_MODEL=mixtral-8x7b-32768

# Embedding model
EMBEDDING_MODEL=all-MiniLM-L6-v2

# Audio chunk size (ms)
AUDIO_CHUNK_DURATION_MS=600000

# Vector database path
CHROMA_DB_PATH=./chroma_db
```

## 🐛 Troubleshooting

### "ModuleNotFoundError: No module named 'groq'"
```bash
pip install groq langchain-groq
```

### "FFmpeg not found"
Install FFmpeg (see requirements section)

### Transcription fails
- Check internet connection (Groq API is cloud-based)
- Verify Groq API key is valid
- Ensure audio file is valid

### RAG chat not working
- Make sure ChromaDB directory exists
- Try deleting `chroma_db` folder and rebuilding:
  ```bash
  rm -rf chroma_db
  ```

### Out of memory with large files
- Reduce `AUDIO_CHUNK_DURATION_MS` to 300000 (5 minutes)
- Process one file at a time

## 🔐 Security Notes

1. **Never commit `.env` to version control**
   ```bash
   echo ".env" >> .gitignore
   ```

2. **Groq API Key is free tier** but rate-limited:
   - Check quota at: https://console.groq.com
   - Free tier offers generous limits for testing

3. **Local Vector Database**: ChromaDB stores embeddings locally

## 📈 Performance Tips

- Use **mixtral-8x7b** for best speed/quality balance
- Optimal chunk size: **10 minutes** (600000 ms)
- For faster processing: reduce chunk size or skip RAG

## 🛠️ Development

### Add Custom Extraction
Edit `extractor.py`:
```python
def extract_custom(transcript: str, prompt: str) -> str:
    # Custom extraction logic
    pass
```

### Change LLM Model
In `summarizer.py`, `extractor.py`, or `rag_engine.py`:
```python
llm = ChatGroq(
    model="llama2-70b-4096",  # Change here
    temperature=0.7
)
```

### Customize Prompts
Edit the prompt templates in each module to match your needs.

## 📚 Resources

- **Groq Console**: https://console.groq.com
- **Groq Docs**: https://console.groq.com/docs
- **LangChain**: https://python.langchain.com
- **Streamlit**: https://streamlit.io

## 📝 License

MIT License - Feel free to use and modify

## 🤝 Contributing

Found a bug? Have a feature request? Open an issue!

## 💡 Tips & Tricks

1. **Test with short videos first** to verify setup
2. **Save important chats** before clearing
3. **Use Hinglish** for Indian languages (auto-translates)
4. **Clean up temp files** by running cleanup functions

## ✅ Tested With

- Python 3.10, 3.11, 3.12
- FFmpeg 4.4+
- Groq API (as of 2024)
- ChromaDB 0.5.0+
- LangChain 0.2.0+

---

**Made with ❤️ by AI enthusiasts. Powered by Groq.**
