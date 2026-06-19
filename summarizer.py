from groq import Groq
from typing import Optional

def generate_title(transcript: str) -> str:
    """
    Generate a title for the meeting/video from transcript
    
    Args:
        transcript: Full transcript text
        
    Returns:
        Generated title
    """
    client = Groq()
    
    # Limit transcript length for API
    transcript_snippet = transcript[:2000]
    
    try:
        message = client.messages.create(
            model="mixtral-8x7b-32768",
            max_tokens=100,
            messages=[
                {
                    "role": "user",
                    "content": f"""Based on this meeting transcript, generate a concise and professional title (max 10 words).

Transcript:
{transcript_snippet}

Return only the title, nothing else."""
                }
            ]
        )
        
        title = message.content[0].text.strip()
        print(f"  ✓ Generated title: {title}")
        return title
    
    except Exception as e:
        print(f"  ⚠️ Title generation failed: {str(e)}")
        return "Meeting Discussion"


def summarize(transcript: str) -> str:
    """
    Summarize the transcript using Groq LLM
    
    Args:
        transcript: Full transcript text
        
    Returns:
        Summarized text
    """
    client = Groq()
    
    # Limit transcript length
    transcript_snippet = transcript[:4000]
    
    try:
        message = client.messages.create(
            model="mixtral-8x7b-32768",
            max_tokens=500,
            messages=[
                {
                    "role": "user",
                    "content": f"""Summarize the following meeting transcript in 3-4 concise paragraphs. Focus on key points and main takeaways.

Transcript:
{transcript_snippet}

Summary:"""
                }
            ]
        )
        
        summary = message.content[0].text.strip()
        print(f"  ✓ Generated summary ({len(summary)} characters)")
        return summary
    
    except Exception as e:
        print(f"  ⚠️ Summarization failed: {str(e)}")
        return "Unable to generate summary"


def summarize_with_context(
    transcript: str, 
    context: Optional[str] = None
) -> str:
    """
    Summarize transcript with optional custom context/instructions
    
    Args:
        transcript: Full transcript text
        context: Optional additional context or custom instructions
        
    Returns:
        Summarized text
    """
    client = Groq()
    
    transcript_snippet = transcript[:4000]
    
    context_prompt = f"\nAdditional context: {context}" if context else ""
    
    try:
        message = client.messages.create(
            model="mixtral-8x7b-32768",
            max_tokens=500,
            messages=[
                {
                    "role": "user",
                    "content": f"""Provide a detailed summary of this meeting transcript.

Transcript:
{transcript_snippet}
{context_prompt}

Summary:"""
                }
            ]
        )
        
        summary = message.content[0].text.strip()
        return summary
    
    except Exception as e:
        print(f"  ⚠️ Summarization failed: {str(e)}")
        return "Unable to generate summary"
