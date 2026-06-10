# =============================================================================
# Lab 1.1 Solution — Your First OpenAI API Call
# AI Basics for Developers | Module 1
# =============================================================================
# NOTE FOR STUDENTS: Try the starter file first before looking at this!
# =============================================================================

from openai import OpenAI
from dotenv import load_dotenv

# Load OPENAI_API_KEY from the .env file in this directory
load_dotenv()

# Create the OpenAI client — reads key from OPENAI_API_KEY environment variable
client = OpenAI()

print("=" * 60)
print("Lab 1.1 — Making Your First API Call")
print("=" * 60)

# Call the chat completions API
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system",  "content": "You are a helpful assistant."},
        {"role": "user",    "content": "In two sentences, what is Python used for?"},
    ]
)

# Print the model's reply
print("\nModel reply:")
print(response.choices[0].message.content)

# Print token usage
print(f"\nToken usage:")
print(f"  Prompt tokens:     {response.usage.prompt_tokens}")
print(f"  Completion tokens: {response.usage.completion_tokens}")
print(f"  Total tokens:      {response.usage.total_tokens}")

# Print finish reason
finish = response.choices[0].finish_reason
print(f"\nFinish reason: {finish}")
if finish == "length":
    print("  Warning: response was truncated — increase max_tokens if needed.")
elif finish == "stop":
    print("  Response completed normally.")

# =============================================================================
# CHALLENGE SOLUTION
# =============================================================================
print("\n" + "=" * 60)
print("Challenge — Cooking Assistant")
print("=" * 60)

questions = [
    "What is a good substitute for buttermilk?",
    "How do I know when pasta water is ready?",
    "What does 'fold in the eggs' actually mean?",
]

for question in questions:
    resp = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are an expert cooking assistant with 20 years of professional"
                    " kitchen experience. Give concise, practical, and friendly cooking"
                    " advice. Use specific measurements and temperatures when helpful."
                ),
            },
            {"role": "user", "content": question},
        ]
    )
    print(f"\nQ: {question}")
    print(f"A: {resp.choices[0].message.content}")
