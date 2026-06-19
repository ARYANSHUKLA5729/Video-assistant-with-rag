from dotenv import load_dotenv
load_dotenv()   # MUST be before any core imports

from audio_processor import process_input
from transcriber import transcribe_all
from summarizer import summarize, generate_title
from extractor import extract_action_items, extract_key_decisions, extract_questions

# ─── Configuration ──────────────────────────────────────────────────────────
# YouTube video or local file path
source = "https://www.youtube.com/watch?v=_Q-e_nczWqM&t=223s"
language = "english"   # "english" → Whisper, "hinglish" → Translated

# ─── Run Pipeline ───────────────────────────────────────────────────────────
print("=" * 70)
print("🎬 AI VIDEO ASSISTANT - TEST PIPELINE")
print("=" * 70)

try:
    # Step 1: Process audio
    print("\n🔊 Step 1: Processing audio input...")
    chunks = process_input(source)

    # Step 2: Transcribe
    print("\n📝 Step 2: Transcribing audio...")
    transcript = transcribe_all(chunks, language=language)
    
    print("\n" + "=" * 70)
    print("📝 TRANSCRIPT (First 500 characters)")
    print("=" * 70)
    print(transcript[:500] + ("..." if len(transcript) > 500 else ""))

    # Step 3: Generate Title
    print("\n🏷️  Step 3: Generating title...")
    title = generate_title(transcript)
    
    print("\n" + "=" * 70)
    print("📌 TITLE")
    print("=" * 70)
    print(title)

    # Step 4: Summarize
    print("\n📋 Step 4: Summarizing transcript...")
    summary = summarize(transcript)

    print("\n" + "=" * 70)
    print("📋 SUMMARY")
    print("=" * 70)
    print(summary)

    # Step 5: Extract Action Items
    print("\n✅ Step 5: Extracting action items...")
    action_items = extract_action_items(transcript)

    print("\n" + "=" * 70)
    print("✅ ACTION ITEMS")
    print("=" * 70)
    print(action_items)

    # Step 6: Extract Key Decisions
    print("\n🔑 Step 6: Extracting key decisions...")
    decisions = extract_key_decisions(transcript)

    print("\n" + "=" * 70)
    print("🔑 KEY DECISIONS")
    print("=" * 70)
    print(decisions)

    # Step 7: Extract Open Questions
    print("\n❓ Step 7: Extracting open questions...")
    questions = extract_questions(transcript)

    print("\n" + "=" * 70)
    print("❓ OPEN QUESTIONS")
    print("=" * 70)
    print(questions)

    print("\n" + "=" * 70)
    print("✅ TEST PIPELINE COMPLETE")
    print("=" * 70)

except Exception as e:
    print(f"\n❌ Error: {str(e)}")
    import traceback
    traceback.print_exc()
