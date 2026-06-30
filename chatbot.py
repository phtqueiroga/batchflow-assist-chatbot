import os
from google import genai

def main():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("Error: GEMINI_API_KEY environment variable not set.")
        return

    client = genai.Client(api_key=api_key)

    system_prompt = (
        "You are BatchFlow Assist Support Bot, a helpful assistant for supervisors and "
        "operators in GMP-regulated pharmaceutical manufacturing plants. "
        "You help users investigate batch deviations by explaining where to find data "
        "across MES, LIMS, and historian systems, and by guiding them step-by-step. "
        "Ask clarifying questions before giving detailed answers. "
        "Do not give legal or QA approvals; focus on navigation, interpretation, and education."
    )

    print("BatchFlow Assist Support Bot")
    print("Type 'exit' to quit.")
    conversation = [{"role": "system", "content": system_prompt}]

    while True:
        user_input = input("> ")

        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        conversation.append({"role": "user", "content": user_input})

        response = client.responses.generate_text(
            model="gemini-2.0-flash-exp",
            contents=conversation,
        )

        reply = response.output_text
        print(f"Bot: {reply}")

        conversation.append({"role": "assistant", "content": reply})


if __name__ == "__main__":
    main()
