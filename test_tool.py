
from agents import llm
from tools import web_search

llm_with_tools = llm.bind_tools([web_search])

response = llm_with_tools.invoke(
    "Search the web for today's latest news in India. "
    "Use the web_search tool and provide the search query."
)

print("Tool calls:")
print(response.tool_calls)

print("Response:")
print(response.content)
