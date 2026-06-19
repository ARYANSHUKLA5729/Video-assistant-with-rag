from groq import Groq
from typing import List


def extract_action_items(transcript: str) -> str:
    """
    Extract action items from transcript
    
    Args:
        transcript: Full transcript text
        
    Returns:
        Formatted list of action items
    """
    client = Groq()
    
    transcript_snippet = transcript[:3000]
    
    try:
        message = client.messages.create(
            model="mixtral-8x7b-32768",
            max_tokens=300,
            messages=[
                {
                    "role": "user",
                    "content": f"""Extract all action items from this meeting transcript. Format as a numbered list with each item on a new line. Include who is responsible if mentioned.

Transcript:
{transcript_snippet}

Action Items:"""
                }
            ]
        )
        
        action_items = message.content[0].text.strip()
        print(f"  ✓ Extracted action items ({len(action_items)} characters)")
        return action_items if action_items else "No action items identified"
    
    except Exception as e:
        print(f"  ⚠️ Action item extraction failed: {str(e)}")
        return "Unable to extract action items"


def extract_key_decisions(transcript: str) -> str:
    """
    Extract key decisions from transcript
    
    Args:
        transcript: Full transcript text
        
    Returns:
        Formatted list of key decisions
    """
    client = Groq()
    
    transcript_snippet = transcript[:3000]
    
    try:
        message = client.messages.create(
            model="mixtral-8x7b-32768",
            max_tokens=300,
            messages=[
                {
                    "role": "user",
                    "content": f"""Extract all key decisions made during this meeting. Format as a numbered list. Be specific about what was decided.

Transcript:
{transcript_snippet}

Key Decisions:"""
                }
            ]
        )
        
        decisions = message.content[0].text.strip()
        print(f"  ✓ Extracted key decisions ({len(decisions)} characters)")
        return decisions if decisions else "No decisions identified"
    
    except Exception as e:
        print(f"  ⚠️ Decision extraction failed: {str(e)}")
        return "Unable to extract decisions"


def extract_questions(transcript: str) -> str:
    """
    Extract open questions from transcript
    
    Args:
        transcript: Full transcript text
        
    Returns:
        Formatted list of open questions
    """
    client = Groq()
    
    transcript_snippet = transcript[:3000]
    
    try:
        message = client.messages.create(
            model="mixtral-8x7b-32768",
            max_tokens=300,
            messages=[
                {
                    "role": "user",
                    "content": f"""Extract all open questions or unresolved issues from this meeting transcript. Format as a numbered list.

Transcript:
{transcript_snippet}

Open Questions:"""
                }
            ]
        )
        
        questions = message.content[0].text.strip()
        print(f"  ✓ Extracted open questions ({len(questions)} characters)")
        return questions if questions else "No open questions identified"
    
    except Exception as e:
        print(f"  ⚠️ Question extraction failed: {str(e)}")
        return "Unable to extract questions"


def extract_custom(transcript: str, prompt: str) -> str:
    """
    Extract custom information from transcript using custom prompt
    
    Args:
        transcript: Full transcript text
        prompt: Custom extraction prompt
        
    Returns:
        Extracted information
    """
    client = Groq()
    
    transcript_snippet = transcript[:3000]
    
    try:
        message = client.messages.create(
            model="mixtral-8x7b-32768",
            max_tokens=300,
            messages=[
                {
                    "role": "user",
                    "content": f"""Based on this meeting transcript:

Transcript:
{transcript_snippet}

{prompt}"""
                }
            ]
        )
        
        result = message.content[0].text.strip()
        return result
    
    except Exception as e:
        print(f"  ⚠️ Custom extraction failed: {str(e)}")
        return "Unable to extract information"
