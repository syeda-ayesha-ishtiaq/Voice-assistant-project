
from stt import listen_and_transcribe
from llm import get_llm_response
from tts import speak

EXIT_COMMANDS = {"exit", "stop", "quit", "goodbye"}


def print_banner():
    print("\n" + "=" * 55)
    print("🤖  AI VOICE ASSISTANT  (Groq-powered)".center(55))
    print("=" * 55)
    print("Say 'exit', 'stop', or 'quit' anytime to end the chat.")
    print("=" * 55 + "\n")


def run_assistant():
    print_banner()
    speak("Hello! I'm your voice assistant. How can I help you today?")

    while True:
        user_text = listen_and_transcribe()

        if not user_text:
            continue

        # Clean conversation transcript display
        print(f"\n{'-'*55}")
        print(f"🧑 You       : {user_text}")

        if user_text.strip().lower() in EXIT_COMMANDS:
            print(f"{'-'*55}\n")
            speak("Goodbye! Have a great day.")
            break

        ai_response = get_llm_response(user_text)
        print(f"🤖 Assistant : {ai_response}")
        print(f"{'-'*55}\n")

        speak(ai_response)


if __name__ == "__main__":
    run_assistant()