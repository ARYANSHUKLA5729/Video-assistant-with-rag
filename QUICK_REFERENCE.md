# 📖 AI Video Assistant - Quick Reference

## ⚡ Common Commands

### Installation
```bash
# Full setup
pip install -r requirements.txt

# Just Groq
pip install groq langchain-groq

# Update all
pip install --upgrade -r requirements.txt
```

### Running
```bash
# CLI version
python main.py

# Web version (recommended)
streamlit run app.py

# Test setup
python test.py
```

### Cleanup
```bash
# Remove temporary files
rm -rf temp_audio temp_chunks chroma_db

# On Windows PowerShell
rmdir -r temp_audio, temp_chunks, chroma_db
```

---

## 🔑 API Key Setup

### Getting Groq API Key
1. Visit: https://console.groq.com/keys
2. Sign up (Google/GitHub/Email)
3. Create API key
4. Copy key value

### Adding to .env
```env
GROQ_API_KEY=gsk_your_key_here
```

### Verify Key Works
```bash
python -c "
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
client = Groq()
print('✓ Groq API key is valid!')
"
```

---

## 🎬 Usage Examples

### Example 1: Process YouTube Video
```bash
python main.py

Enter YouTube URL: https://www.youtube.com/watch?v=dQw4w9WgXcQ
Language: english
```

### Example 2: Process Local File
```bash
python main.py

Enter YouTube URL: /path/to/meeting.mp3
Language: english
```

### Example 3: Run Web UI
```bash
streamlit run app.py
# Open browser to http://localhost:8501
```

---

## 🛠️ Configuration

### Models Available

**LLM Models** (in `summarizer.py`, `extractor.py`, `rag_engine.py`):
```python
# Fast & Powerful (recommended)
llm = ChatGroq(model="mixtral-8x7b-32768")

# Highest Quality (slower)
llm = ChatGroq(model="llama2-70b-4096")

# Balanced (smaller)
llm = ChatGroq(model="gemma-7b-it")
```

**Embedding Models** (in `rag_engine.py`):
```python
# Fast & Lightweight (recommended)
embeddings = HuggingFaceEmbeddings(
    model_name="all-MiniLM-L6-v2"
)

# Higher Quality (slower)
embeddings = HuggingFaceEmbeddings(
    model_name="all-mpnet-base-v2"
)
```

### Environment Variables
```env
# API
GROQ_API_KEY=your_key

# Models
LLM_MODEL=mixtral-8x7b-32768
EMBEDDING_MODEL=all-MiniLM-L6-v2

# Audio processing
AUDIO_CHUNK_DURATION_MS=600000  # 10 minutes
TEMP_AUDIO_DIR=temp_audio
TEMP_CHUNKS_DIR=temp_chunks

# RAG
CHROMA_DB_PATH=./chroma_db

# Logging
LOG_LEVEL=INFO
```

---

## 🐛 Error Solutions

| Error | Cause | Solution |
|-------|-------|----------|
| `ModuleNotFoundError: groq` | groq not installed | `pip install groq` |
| `FFmpeg not found` | FFmpeg not installed | Install FFmpeg (see SETUP_GUIDE.md) |
| `GROQ_API_KEY invalid` | Wrong key in .env | Check key at https://console.groq.com/keys |
| `Connection refused` | No internet | Check internet connection |
| `CUDA out of memory` | GPU memory full | Already using CPU (embeddings) |
| `File not found` | Wrong file path | Check path format |
| `YouTube download failed` | Video unavailable | Try different video or use local file |
| `Chromadb error` | Corrupted database | Delete `chroma_db` folder and retry |

---

## 📊 Performance Tips

### Speed Up Processing
```env
# Reduce audio chunk size
AUDIO_CHUNK_DURATION_MS=300000  # 5 min instead of 10

# Use faster model
LLM_MODEL=mixtral-8x7b-32768
```

### Improve Quality
```env
# Use larger embedding model
EMBEDDING_MODEL=all-mpnet-base-v2

# Use larger LLM model (slower)
LLM_MODEL=llama2-70b-4096
```

### Reduce Memory Usage
```env
# Already optimized for CPU
# If still memory issues, reduce chunk size further
AUDIO_CHUNK_DURATION_MS=180000  # 3 minutes
```

---

## 📝 File Formats

### Supported Audio Formats
- MP3
- WAV
- M4A
- FLAC
- OGG
- MP4 (with audio)
- WebM

### Example Local Files
```bash
# MP3
python main.py
# Enter: /home/user/meeting.mp3

# WAV
# Enter: C:\Users\User\recording.wav

# YouTube
# Enter: https://www.youtube.com/watch?v=...
```

---

## 🌐 Language Support

### English
```bash
python main.py
# Language: english
```

### Hindi/Hinglish
```bash
python main.py
# Language: hinglish
# (Automatically transcribed to English)
```

---

## 💾 Data & Privacy

### What's Stored Locally
- `temp_audio/` - Downloaded YouTube audio
- `temp_chunks/` - Audio chunks
- `chroma_db/` - Vector embeddings
- `.env` - API keys (KEEP SECRET)

### Cleanup
```bash
# Manual cleanup
rm -rf temp_audio temp_chunks chroma_db

# From Python code
from audio_processor import cleanup_temp_files
from rag_engine import cleanup_rag_db

cleanup_temp_files()
cleanup_rag_db()
```

### API Privacy
- Groq processes audio for transcription
- Transcribed text sent to LLM for analysis
- Embeddings stored locally in ChromaDB
- No data stored on Groq servers

---

## 🔧 Custom Prompts

### Edit Summarization Prompt
In `summarizer.py`:
```python
def summarize(transcript: str) -> str:
    message = client.messages.create(
        model="mixtral-8x7b-32768",
        max_tokens=500,
        messages=[
            {
                "role": "user",
                "content": f"""YOUR CUSTOM PROMPT HERE

Transcript:
{transcript_snippet}

Your output format here:"""
            }
        ]
    )
```

### Edit Extraction Prompt
In `extractor.py`:
```python
def extract_action_items(transcript: str) -> str:
    message = client.messages.create(
        model="mixtral-8x7b-32768",
        messages=[
            {
                "role": "user",
                "content": f"""YOUR CUSTOM PROMPT HERE

Transcript:
{transcript_snippet}

Required output:"""
            }
        ]
    )
```

---

## 📱 Deployment Options

### Streamlit Cloud
```bash
# Deploy to Streamlit Cloud (free)
# 1. Push code to GitHub
# 2. Visit: https://share.streamlit.io
# 3. Connect your repo
# 4. Select app.py as main file
```

### Docker
```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY . .
RUN apt-get update && apt-get install -y ffmpeg
RUN pip install -r requirements.txt

CMD ["streamlit", "run", "app.py"]
```

---

## 📈 Batch Processing

### Process Multiple Files
```python
# batch_process.py
import os
from main import run_pipeline

files = [
    "meeting1.mp3",
    "meeting2.mp3",
    "meeting3.mp3"
]

results = []
for file in files:
    result = run_pipeline(file, language="english")
    results.append(result)
    
# Save results to CSV/JSON
import json
with open("results.json", "w") as f:
    json.dump(results, f)
```

---

## 🎯 Advanced Tips

### Custom RAG Chain
```python
from rag_engine import build_rag_chain, ChatGroq

# Build with custom LLM
rag_chain = build_rag_chain(transcript)

# Use different temperature
llm = ChatGroq(
    model="mixtral-8x7b-32768",
    temperature=0.3  # More deterministic
)
```

### Save Results
```python
import json
from main import run_pipeline

result = run_pipeline("video.mp4")

# Save to JSON
with open("meeting_analysis.json", "w") as f:
    json.dump({
        "title": result["title"],
        "summary": result["summary"],
        "action_items": result["action_items"],
        "decisions": result["key_decisions"],
        "questions": result["open_questions"]
    }, f, indent=2)
```

### Export to PDF
```bash
pip install reportlab fpdf2

# Then in your code:
from fpdf import FPDF
# Create PDF with results...
```

---

## 🆘 Debug Mode

### Enable Verbose Logging
```env
LOG_LEVEL=DEBUG
```

### Debug Individual Modules
```python
# Test transcription
from transcriber import transcribe_chunk
result = transcribe_chunk("chunk.mp3", "english")
print(result)

# Test summarization
from summarizer import summarize
result = summarize("test transcript...")
print(result)

# Test RAG
from rag_engine import build_rag_chain, ask_question
chain = build_rag_chain("transcript...")
answer = ask_question(chain, "what happened?")
print(answer)
```

---

## 📚 Resources

- **Groq**: https://console.groq.com
- **LangChain**: https://python.langchain.com
- **Streamlit**: https://streamlit.io
- **ChromaDB**: https://trychroma.com

---

## 🎓 Learning Path

1. **Day 1**: Setup and test with sample video
2. **Day 2**: Try with your own videos/audio
3. **Day 3**: Customize prompts and models
4. **Day 4**: Deploy web UI
5. **Day 5**: Integrate into your workflow

---

**Pro Tips**:
- ✅ Always keep `.env` secret
- ✅ Test with short videos first
- ✅ Monitor Groq quota at console
- ✅ Save important chats before clearing
- ✅ Use dark mode (built-in)
- ✅ Check README.md for full docs

**Version**: 2.0  
**Last Updated**: June 2024  
**Status**: ✅ Production Ready
