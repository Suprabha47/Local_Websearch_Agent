from langchain_ollama import ChatOllama
from langchain.agents import create_agent
from langchain_core.tools import tool
from ddgs import DDGS


@tool
def web_search(query: str) -> str:
    """Search the web for current information, news, or facts not in training data."""
    try:
        results = DDGS().text(query, max_results=3)
        if not results:
            return "No results found!"
        formatted = "\n\n".join(f"{r['title']}:{r['body']}" for r in results)
        print("\n--- RAW SEARCH RESULTS ---")
        print(formatted)
        print("--- END RAW RESULTS ---\n")

        return formatted
    except Exception as e:
        return f"Search failed: {e}"


llm = ChatOllama(model="qwen2.5:7b", temperature=0)
agent = create_agent(llm, tools=[web_search])

if __name__ == "__main__":
    print("Agent ready. Type exit to quit.\n")
    while True:
        user_input = input("You: ")
        if user_input.lower() in ("exit", "quit"):
            break
        result = agent.invoke({"messages": [{"role": "user", "content": user_input}]})
        final_msg = result["messages"][-1]
        print(f"\nAgent: {final_msg.content}\n")
