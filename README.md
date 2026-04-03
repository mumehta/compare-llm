# Compare LLM

A small Python script for comparing how multiple LLM providers answer the **same generated question**.

The script first asks `gpt-4o-mini` to generate a challenging question, then sends that question to several models and prints each response in the terminal using `rich` markdown formatting.

## What it compares

Currently `main.py` queries:

- `gpt-4o-mini` via OpenAI
- `claude-3-haiku-20240307` via Anthropic
- `gemini-2.5-flash-lite` via Google Gemini's OpenAI-compatible endpoint
- `deepseek-chat` via DeepSeek
- `Qwen/Qwen2.5-7B-Instruct` via Hugging Face Router
- `llama-3.3-70b-versatile` via Groq
- `minimax/minimax-m2.5:free` via OpenRouter
- `mistral:7b` via local Ollama

## Requirements

- Python `3.12+`
- API keys for the providers you want to use
- [Ollama](https://ollama.com/) running locally if you want the local model comparison

## Installation

Using `uv`:

```bash
uv sync
```

Or with `pip`:

```bash
pip install -e .
```

## Environment variables

Create a `.env` file in the project root and add the keys used by `main.py`:

```env
OPENAI_API_KEY=your_openai_key
ANTHROPIC_API_KEY=your_anthropic_key
GOOGLE_API_KEY=your_google_key
DEEPSEEK_API_KEY=your_deepseek_key
HUGGINGFACE_API_KEY=your_huggingface_key
GROQ_API_KEY=your_groq_key
OPENROUTER_API_KEY=your_openrouter_key
```

> `python-dotenv` is used through `load_dotenv()`, so values from `.env` are loaded automatically.

## Run

```bash
python main.py
```

## How it works

1. Generate a single test question with `gpt-4o-mini`
2. Send that same question to each provider/model
3. Print each answer in the console as formatted markdown
4. Store model names and responses in the in-memory `competitors` and `answers` lists

## Notes

- The script assumes **all configured providers are available**. If one API key is missing or one service is unavailable, execution may fail.
- Ollama is accessed at `http://localhost:11434/v1` with model `mistral:7b`.
- `IPython.display` is imported for notebook use, but the current script prints to the terminal.

## Sample Hackathon Run

The following output is from a real run and shows how the app reports ranked model performance.

### Question

How do the themes of isolation and identity in Mary Shelley’s "Frankenstein" reflect societal concerns of the 19th century, and in what ways can these themes be seen as relevant to contemporary issues?

### Judge ranking (competitor order)

```json
{"results": ["3", "4", "6", "7", "2", "1", "5", "8"]}
```

### Ranked model names

```json
{
	"ranked_models": [
		"gemini-2.5-flash-lite",
		"deepseek-chat",
		"llama-3.3-70b-versatile",
		"minimax/minimax-m2.5:free",
		"claude-3-haiku-20240307",
		"gpt-4o-mini",
		"Qwen/Qwen2.5-7B-Instruct",
		"mistral:7b"
	]
}
```

### Ultimate winner

`gemini-2.5-flash-lite`

## Project structure

```text
compare-llm/
├── main.py
├── pyproject.toml
└── README.md
```
