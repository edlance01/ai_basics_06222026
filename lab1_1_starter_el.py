# =============================================================================
# Lab 1.1 Starter — Your First OpenAI API Call
# AI Basics for Developers | Module 1
# =============================================================================
# Instructions:
#   Complete each TODO below, then run:  python lab1_1_starter.py
#
# What you need in the same folder:
#   .env file containing:  OPENAI_API_KEY=sk-proj-your-key-here
# =============================================================================

# TODO 1: Import the OpenAI class from the openai library
#         (Hint: from openai import OpenAI)
from openai import OpenAI

# TODO 2: Import load_dotenv from the dotenv library
#         (Hint: from dotenv import load_dotenv)
from dotenv import load_dotenv


# TODO 3: Call load_dotenv() to read your API key from the .env file
#         This must come BEFORE you create the OpenAI client

load_dotenv()

# TODO 4: Create an OpenAI client
#         (Hint: client = OpenAI()  — no arguments needed; it reads the key from the environment)
client = OpenAI()

# TODO 5: Call client.chat.completions.create() with the arguments below.
#         Store the result in a variable called  response
#
#   model    = "gpt-4o-mini"
#   messages = [
#       {"role": "system",  "content": "You are a helpful assistant."},
#       {"role": "user",    "content": "In two sentences, what is Python used for?"},
#   ]
response = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "In two sentences, what is Python used for?"},
    ],
)


# TODO 6: Print the model's reply
#         (Hint: response.choices[0].message.content)
print("\nModel reply:")
print(response.choices[0].message.content)

# TODO 7: Print the total number of tokens used
#         (Hint: response.usage.total_tokens)

print(f"\nToken usage:")
print(f"  Prompt tokens:     {response.usage.prompt_tokens}")
print(f"  Completion tokens: {response.usage.completion_tokens}")
print(f"  Total tokens:      {response.usage.total_tokens}")
# TODO 8: Print the finish_reason to check whether the response was complete
#         (Hint: response.choices[0].finish_reason)
#         A value of "stop" means normal completion; "length" means it was truncated.
finish = response.choices[0].finish_reason
print(f"\nFinish reason: {finish}")
if finish == "length":
    print("  Warning: response was truncated — increase max_tokens if needed.")
elif finish == "stop":
    print("  Response completed normally.")

# =============================================================================
# CHALLENGE (optional)
# =============================================================================
# Uncomment the code below and modify the system prompt to create a
# cooking assistant. Send 3 different food-related questions and observe
# how the system prompt shapes the responses.

# cooking_client = OpenAI()
# questions = [
#     "What is a good substitute for buttermilk?",
#     "How do I know when pasta water is ready?",
#     "What does 'fold in the eggs' actually mean?",
# ]
# for question in questions:
#     resp = cooking_client.chat.completions.create(
#         model="gpt-4o-mini",
#         messages=[
#             {"role": "system", "content": "TODO: write your cooking assistant system prompt here"},
#             {"role": "user",   "content": question},
#         ]
#     )
#     print(f"\nQ: {question}")
#     print(f"A: {resp.choices[0].message.content}")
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
        ],
    )
    print(f"\nQ: {question}")
    print(f"A: {resp.choices[0].message.content}")
