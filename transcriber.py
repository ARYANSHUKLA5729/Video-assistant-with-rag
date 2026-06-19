import os
from typing import List
from groq import Groq
from deep_translator import GoogleTranslator

def transcribe_chunk(file_path: str, language: str = "english") -> str:
    """
    Transcribe a single audio chunk using Groq Whisper API
    
    Args:
        file_path: Path to audio chunk
        language: Language code (english or hinglish)
        
    Returns:
        Transcribed text
    """
    client = Groq()
    
    try:
        with open(file_path, "rb") as audio_file:
            transcript = client.audio.transcriptions.create(
                file=(file_path, audio_file, "audio/mpeg"),
                model="whisper-large-v3-turbo",
                language="en" if language == "english" else "hi",
                response_format="json",
            )
        
        text = transcript.text
        print(f"    ✓ Transcribed: {file_path[:30]}... ({len(text)} chars)")
        
        # If hinglish, translate to English
        if language == "hinglish":
            try:
                translator = GoogleTranslator(source='hi', target='en')
                text = translator.translate(text)
                print(f"    ✓ Translated to English")
            except Exception as e:
                print(f"    ⚠️ Translation failed: {str(e)}")
        
        return text
    
    except Exception as e:
        raise Exception(f"Transcription failed for {file_path}: {str(e)}")


def transcribe_all(chunks: List[str], language: str = "english") -> str:
    """
    Transcribe all audio chunks and combine into single transcript
    
    Args:
        chunks: List of audio chunk file paths
        language: Language code (english or hinglish)
        
    Returns:
        Combined transcript
    """
    print("\n📝 Transcribing audio chunks...")
    
    transcripts = []
    
    for i, chunk in enumerate(chunks, 1):
        print(f"  Chunk {i}/{len(chunks)}:")
        transcript = transcribe_chunk(chunk, language)
        transcripts.append(transcript)
    
    # Combine all transcripts
    full_transcript = "\n\n".join(transcripts)
    print(f"\n✓ Transcription complete ({len(full_transcript)} characters)")
    
    return full_transcript
