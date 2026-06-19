from dotenv import load_dotenv
from audio_processor import process_input, cleanup_temp_files
from transcriber import transcribe_all
from summarizer import summarize, generate_title
from extractor import extract_action_items, extract_key_decisions, extract_questions
from rag_engine import build_rag_chain, ask_question, cleanup_rag_db

load_dotenv()

def run_pipeline(source: str, language: str = "english") -> dict:
    """
    Run the complete AI Video Assistant pipeline
    
    Args:
        source: YouTube URL or local file path
        language: Language (english or hinglish)
        
    Returns:
        Dictionary with all results
    """
    print("=" * 70)
    print("🎬 AI VIDEO ASSISTANT - PIPELINE START")
    print("=" * 70)

    # Step 1: Process audio input
    chunks = process_input(source)

    # Step 2: Transcribe all chunks
    transcript = transcribe_all(chunks, language)
    print(f"\n📊 Raw transcription (first 300 characters):\n{transcript[:300]}...")

    # Step 3: Generate title
    print("\n🏷️  Generating title...")
    title = generate_title(transcript)

    # Step 4: Summarize
    print("\n📋 Summarizing transcript...")
    summary = summarize(transcript)

    # Step 5: Extract action items, decisions, questions
    print("\n🔍 Extracting information...")
    action_item = extract_action_items(transcript)
    decisions = extract_key_decisions(transcript)
    questions = extract_questions(transcript)
    
    # Step 6: Build RAG chain
    rag_chain = build_rag_chain(transcript)

    return {
        "title": title,
        "transcript": transcript,
        "summary": summary,
        "action_items": action_item,
        "key_decisions": decisions,
        "open_questions": questions,
        "rag_chain": rag_chain,
    }


if __name__ == "__main__":
    # CLI entry point
    print("\n🎬 Welcome to AI Video Assistant\n")
    
    source = input("📥 Enter YouTube URL or local file path: ").strip()
    if not source:
        print("❌ No source provided. Exiting.")
        exit(1)
    
    language = input("🌐 Language (english/hinglish) [default: english]: ").strip() or "english"
    
    try:
        result = run_pipeline(source, language)

        print("\n" + "=" * 70)
        print("✅ PIPELINE COMPLETE - RESULTS")
        print("=" * 70)
        
        print(f"\n📌 Title:\n{result['title']}")
        print(f"\n📋 Summary:\n{result['summary']}")
        print(f"\n✅ Action Items:\n{result['action_items']}")
        print(f"\n🔑 Key Decisions:\n{result['key_decisions']}")
        print(f"\n❓ Open Questions:\n{result['open_questions']}")
        print("\n" + "=" * 70)

        # Phase 2 — Chat with your meeting via RAG
        print("\n💬 Chat with your meeting (type 'exit', 'quit', or 'q' to quit)\n")
        rag_chain = result["rag_chain"]
        
        while True:
            question = input("You: ").strip()
            if question.lower() in ["exit", "quit", "q"]:
                print("👋 Goodbye!")
                break
            if not question:
                print("⚠️ Please enter a question.\n")
                continue
            
            print("🤖 Thinking...")
            answer = ask_question(rag_chain, question)
            print(f"\n🤖 Assistant: {answer}\n")
        
        # Cleanup
        print("\n🧹 Cleaning up temporary files...")
        cleanup_temp_files()
        cleanup_rag_db()
        print("✅ Cleanup complete!")
    
    except KeyboardInterrupt:
        print("\n\n👋 Pipeline interrupted by user.")
        cleanup_temp_files()
        cleanup_rag_db()
    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        cleanup_temp_files()
        cleanup_rag_db()
        exit(1)
