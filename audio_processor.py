import os
import subprocess
from pathlib import Path
from typing import List
from pydub import AudioSegment
from pydub.utils import mediainfo
import yt_dlp

def download_youtube_audio(url: str, output_path: str = "temp_audio") -> str:
    """
    Download audio from YouTube URL and return path to audio file
    
    Args:
        url: YouTube URL
        output_path: Directory to save audio
        
    Returns:
        Path to downloaded audio file
    """
    os.makedirs(output_path, exist_ok=True)
    
    ydl_opts = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': os.path.join(output_path, '%(title)s'),
        'quiet': False,
        'no_warnings': False,
    }
    
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            audio_file = ydl.prepare_filename(info).rsplit('.', 1)[0] + '.mp3'
            return audio_file
    except Exception as e:
        raise Exception(f"Failed to download YouTube audio: {str(e)}")


def validate_audio_file(file_path: str) -> bool:
    """
    Validate if file exists and is a valid audio file
    
    Args:
        file_path: Path to audio file
        
    Returns:
        True if valid, False otherwise
    """
    if not os.path.exists(file_path):
        return False
    
    valid_formats = ['.mp3', '.wav', '.m4a', '.flac', '.ogg', '.mp4', '.webm']
    file_ext = Path(file_path).suffix.lower()
    
    return file_ext in valid_formats


def split_audio_into_chunks(
    file_path: str, 
    chunk_duration_ms: int = 600000  # 10 minutes in milliseconds
) -> List[str]:
    """
    Split audio file into chunks for transcription
    
    Args:
        file_path: Path to audio file
        chunk_duration_ms: Duration of each chunk in milliseconds (default 10 min)
        
    Returns:
        List of paths to chunk files
    """
    try:
        # Load audio file
        audio = AudioSegment.from_file(file_path)
        
        # Create chunks directory
        chunks_dir = "temp_chunks"
        os.makedirs(chunks_dir, exist_ok=True)
        
        chunk_files = []
        total_duration = len(audio)
        
        # Split audio into chunks
        for i, start_ms in enumerate(range(0, total_duration, chunk_duration_ms)):
            end_ms = min(start_ms + chunk_duration_ms, total_duration)
            chunk = audio[start_ms:end_ms]
            
            chunk_file = os.path.join(chunks_dir, f"chunk_{i:03d}.mp3")
            chunk.export(chunk_file, format="mp3")
            chunk_files.append(chunk_file)
            
            print(f"  ✓ Chunk {i + 1}/{(total_duration + chunk_duration_ms - 1) // chunk_duration_ms} created")
        
        return chunk_files
    
    except Exception as e:
        raise Exception(f"Failed to split audio: {str(e)}")


def process_input(source: str, chunk_duration_ms: int = 600000) -> List[str]:
    """
    Process input (YouTube URL or local file) and return audio chunks
    
    Args:
        source: YouTube URL or local file path
        chunk_duration_ms: Duration of each chunk in milliseconds
        
    Returns:
        List of paths to audio chunks
    """
    print("\n🔊 Processing audio input...")
    
    # Check if source is a YouTube URL
    if source.startswith('http://') or source.startswith('https://'):
        print(f"  📥 Downloading from YouTube...")
        audio_file = download_youtube_audio(source)
        print(f"  ✓ Downloaded: {audio_file}")
    else:
        # Local file path
        if not validate_audio_file(source):
            raise FileNotFoundError(f"Invalid audio file: {source}")
        audio_file = source
        print(f"  ✓ Using local file: {audio_file}")
    
    # Split audio into chunks
    print(f"  📂 Splitting audio into chunks...")
    chunks = split_audio_into_chunks(audio_file, chunk_duration_ms)
    print(f"  ✓ Created {len(chunks)} chunks")
    
    return chunks


def cleanup_temp_files():
    """
    Clean up temporary audio chunks and downloaded files
    """
    import shutil
    
    temp_dirs = ["temp_audio", "temp_chunks"]
    for temp_dir in temp_dirs:
        if os.path.exists(temp_dir):
            try:
                shutil.rmtree(temp_dir)
                print(f"  ✓ Cleaned up {temp_dir}")
            except Exception as e:
                print(f"  ⚠️ Could not clean {temp_dir}: {str(e)}")
