import os
import json

from openai import OpenAI
from dotenv import load_dotenv
from anthropic import Anthropic
# IPython is used if using in Jupyter notebook
from IPython.display import Markdown, display
# Use rich library to render markdown in terminal
from rich.console import Console
from rich.markdown import Markdown as RichMarkdown

# This will load api keys from system environment variables
load_dotenv()

openai_client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

request = "Ask a question that tests the model's ability to understand and respond to complex queries."
request += "Answer only with the question, no explanation."

messages = [
        {"role": "user", "content": request}
    ]

response = openai_client.chat.completions.create(
    model="gpt-4o-mini",
    messages=messages,

)

question = response.choices[0].message.content
# If using in Jupyter notebook, you can use the following line to display the response as markdown
# display(Markdown(response.choices[0].message.content))
# print in console with rich markdown rendering
console = Console()
console.print(RichMarkdown(question))

# Collect models and answers
competitors = []
answers = []

## OpenAI -> GPT-4o-mini's answer
model = "gpt-4o-mini"
openai_response = openai_client.chat.completions.create(
    model=model,
    messages=[
        {"role": "user", "content": question}
    ],
)
answer = openai_response.choices[0].message.content

competitors.append(model)
answers.append(answer)

console.print("OpenAI - Gpt-4o-mini's Answer:")
console.print(RichMarkdown(answer))

# Anthropic -> Claude-3-haiku-20240307's answer
# https://platform.claude.com/docs/en/about-claude/models/overview
# https://platform.claude.com/docs/en/about-claude/model-deprecations

anthropic_client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))
model = "claude-3-haiku-20240307"
anthropic_response = anthropic_client.messages.create(
    model=model,
    messages=[
        {"role": "user", "content": question}
    ],
    max_tokens=1000
)
anthropic_answer = anthropic_response.content[0].text

competitors.append(model)
answers.append(anthropic_answer)

console.print("Anthropic - claude-3-haiku-20240307's Answer:")
console.print(RichMarkdown(anthropic_answer))

## Google Gemini's answer
gemini_client = OpenAI(api_key=os.getenv("GOOGLE_API_KEY"), base_url="https://generativelanguage.googleapis.com/v1beta/openai/")
model = "gemini-2.5-flash-lite"
gemini_response = gemini_client.chat.completions.create(
    model=model,
    messages=[
        {"role": "user", "content": question}
    ],
)
answer = gemini_response.choices[0].message.content

competitors.append(model)
answers.append(answer)

console.print("Google Gemini - gemini-2.5-flash-lite's Answer:")
console.print(RichMarkdown(answer))

# DeepSeek's answer
deepseek_client = OpenAI(api_key=os.getenv("DEEPSEEK_API_KEY"), base_url="https://api.deepseek.com")
model = "deepseek-chat"
deepseek_response = deepseek_client.chat.completions.create(
    model=model,
    messages=[
        {"role": "user", "content": question}
    ],
)
answer = deepseek_response.choices[0].message.content

competitors.append(model)
answers.append(answer)

console.print("DeepSeek - deepseek-chat's Answer:")
console.print(RichMarkdown(answer))

## Using Qwen API using Hugging Face
huggingface_client = OpenAI(
    base_url="https://router.huggingface.co/v1", 
    api_key=os.getenv("HUGGINGFACE_API_KEY") 
)

model = "Qwen/Qwen2.5-7B-Instruct"
qwen = huggingface_client.chat.completions.create(
    model=model,
    messages=[
        {"role": "user", "content": question}
    ],
)
answer = qwen.choices[0].message.content

competitors.append(model)
answers.append(answer)

console.print("Qwen - Qwen/Qwen2.5-7B-Instruct's Answer:")
console.print(RichMarkdown(answer))

# Using Groq API
groq = OpenAI(
    base_url="https://api.groq.com/openai/v1",
    api_key=os.getenv("GROQ_API_KEY")
)
model = "llama-3.3-70b-versatile"
groq_response = groq.chat.completions.create(
    model=model,
    messages=[
        {"role": "user", "content": question}
    ],
)
answer = groq_response.choices[0].message.content

competitors.append(model)
answers.append(answer)

console.print("Groq - llama-3.3-70b-versatile's Answer:")
console.print(RichMarkdown(answer))

# Using OpenRouter API
openrouter = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)
model = "minimax/minimax-m2.5:free"
openrouter_response = openrouter.chat.completions.create(
    model=model,
    messages=[
        {"role": "user", "content": question}
    ],
)
answer = openrouter_response.choices[0].message.content

competitors.append(model)
answers.append(answer)

console.print("OpenRouter - minimax/minimax-m2.5:free's Answer:")
console.print(RichMarkdown(answer))

# api key can be anything here since Ollama doesn't require authentication, but it is required by the OpenAI client
ollama = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"
)
model = "mistral:7b"
ollama_response = ollama.chat.completions.create(
    model=model,
    messages=[
        {"role": "user", "content": question}
    ],
)
answer = ollama_response.choices[0].message.content

competitors.append(model)
answers.append(answer)

console.print("Ollama - mistral:7b's Answer:")
console.print(RichMarkdown(answer))

# fun time: compare which model comes first alphabetically and print its answer as the "winner"
together = "\n\n".join(
    f"Competitor {idx}: {model_name}\nResponse:\n{model_answer}"
    for idx, (model_name, model_answer) in enumerate(zip(competitors, answers), start=1)
)

judge = (
    f"You are judging a competition between {len(competitors)} competitors. "
    "Each model has been given this question:\n"
    f"{question}\n\n"
    "Your job is to evaluate each response for clarity and strength of argument, "
    "and rank them in order of best to worst. "
    "Respond with JSON, and only JSON, with the following format:\n"
    '{"results": ["best competitor number", "second best competitor number", '
    '"third best competitor number", ... ]}\n\n'
    "Here are the responses from each competitor:\n"
    f"{together}\n\n"
    "Now respond with the JSON with the ranked order of the competitors, nothing else. "
    "Do not include markdown formatting or code blocks."
)

judge_messages = [{"role": "user", "content": judge}]

judge_response = openai_client.chat.completions.create(
    model="o3-mini",
    messages=judge_messages,
)

results = judge_response.choices[0].message.content
console.print("Judge's Ranking of Competitors:")
console.print(RichMarkdown(results))

ranked_model_names = []
try:
    parsed_results = json.loads(results)
    ranked_numbers = parsed_results.get("results", [])

    for competitor_number in ranked_numbers:
        idx = int(competitor_number) - 1
        if 0 <= idx < len(competitors):
            ranked_model_names.append(competitors[idx])
except (json.JSONDecodeError, ValueError, TypeError, AttributeError):
    console.print("Could not parse judge response into ranked model names.")

if ranked_model_names:
    console.print("Ranked Model Names:")
    console.print(json.dumps({"ranked_models": ranked_model_names}, indent=2))
    console.print(f"Ultimate winner: {ranked_model_names[0]}")


