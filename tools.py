# from langchain.tools import tool
# import requests
# from bs4 import BeautifulSoup
# from tavily import TavilyClient
# import os
# from dotenv import load_dotenv

# load_dotenv()

# tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


# # searches the web and returns titles, URLs and short snippets
# # @tool
# # def web_search(query: str) -> str:
# #     """Search the web for recent and reliable information on a topic. Returns titles, URLs and snippets."""
# #     results = tavily.search(query=query, max_results=3)

# #     out = []
# #     for r in results["results"]:
# #         out.append(
# #             f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['content'][:300]}\n"
# #         )
# #     return "\n----\n".join(out)


# @tool
# def web_search(query: str) -> str:
#     """Search the web for recent and reliable information on a topic. Returns titles, URLs, dates and snippets."""
#     wants_news = any(w in query.lower() for w in ["latest", "news", "today", "recent", "current"])

#     if wants_news:
#         results = tavily.search(query=query, topic="news", time_range="week", max_results=5)
#         if not results["results"]:  # nothing this week, widen the window
#             results = tavily.search(query=query, topic="news", time_range="month", max_results=5)
#     else:
#         results = tavily.search(query=query, max_results=5)

#     out = []
#     for r in results["results"]:
#         out.append(
#             f"Title: {r['title']}\n"
#             f"URL: {r['url']}\n"
#             f"Date: {r.get('published_date', 'date not given')}\n"
#             f"Snippet: {r['content'][:600]}\n"
#         )
#     return "\n----\n".join(out)



# # extracts the clean text of one web page
# @tool
# def scrape_url(url: str) -> str:
#     """Scrape and return clean text content from a given URL for deeper reading."""
#     try:
#         resp = requests.get(url, timeout=8, headers={"User-Agent": "Mozilla/5.0"})
#         resp.raise_for_status()
#         soup = BeautifulSoup(resp.text, "html.parser")
#         for tag in soup(["script", "style", "nav", "footer"]):
#             tag.decompose()
#         return soup.get_text(separator=" ", strip=True)[:3000]
#     except Exception as e:
#         return f"Could not scrape URL: {str(e)}"


















from langchain.tools import tool 
import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient
import os 
from dotenv import load_dotenv
from rich import print
load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))


#extracting the informations ad getting the urls
@tool
def web_search(query : str) -> str:
    """Search the web for recent and reliable information on a topic . Returns Titles , URLs and snippets."""
    results = tavily.search(query=query,max_results=3)

    out = []

    for r in results['results']:
        out.append(
            f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['content'][:300]}\n"
        )
    
    return "\n----\n".join(out)


#wesite ka data ko extract karna
@tool
def scrape_url(url: str) -> str:
    """Scrape and return clean text content from a given URL for deeper reading."""
    try:
        resp = requests.get(url, timeout=8, headers={"User-Agent": "Mozilla/5.0"})
        soup = BeautifulSoup(resp.text, "html.parser")
        #yha pr bahut sari cheez ko hataya matlab decompose kiya--> top bar, footer kisi website ka page ka 
        for tag in soup(["script", "style", "nav", "footer"]):
            tag.decompose()
        return soup.get_text(separator=" ", strip=True)[:3000]
    except Exception as e:
        return f"Could not scrape URL: {str(e)}"


   # resp.text --> ismai pura raw html content rahega jaisa div,class, height ,tags