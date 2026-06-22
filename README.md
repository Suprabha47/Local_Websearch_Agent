# Local Web-Search Agent

A LangChain agent running on a local Ollama model (Qwen2.5:7b) that decides when 
to call a custom web-search tool to answer questions requiring current information.

## Why these choices

- **LangChain** — mature docs, straightforward tool-calling integration for a first agent.
- **Custom DuckDuckGo tool (via `ddgs`)** — built rather than using LangChain's 
  built-in `DuckDuckGoSearchRun`, since that wrapper depends on the now-deprecated 
  `duckduckgo-search` package.
- **Qwen2.5:7b** — switched from Mistral 7B after discovering Mistral's instruct 
  build doesn't support tool calling. Qwen2.5 has native tool-calling support and 
  runs comfortably on CPU at this size.

## Setup

\`\`\`
pip install -r requirements.txt
ollama pull qwen2.5:7b
python agent.py
\`\`\`

## Known limitation

The search tool reliably returns correct results, but the local model can fail 
to reason correctly over multi-attribute matching across multiple results 
(e.g. matching a name + location + organization across several similar entries). 
This is a model reasoning limitation, not a tool failure — confirmed by logging 
raw tool output separately from the model's final answer.
