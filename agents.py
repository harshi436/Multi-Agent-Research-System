# from langchain.agents import create_agent
# from langchain_groq import ChatGroq
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import StrOutputParser
# from tools import web_search, scrape_url
# from dotenv import load_dotenv

# load_dotenv()

# llm = ChatGroq(
#     model="openai/gpt-oss-120b",
#     temperature=0,
#     reasoning_effort="low",
#     max_tokens=1500,
# )


# # 1st agent: calls Tavily (web_search), then lists the results
# def build_search_agent():
#     return create_agent(
#         model=llm,
#         tools=[web_search],
#         system_prompt="""
#         You are a web search agent.

#         RULES:
#         1. Your ONLY tool is web_search. Never call any other tool.
#         2. Call web_search exactly once. Pass the user's topic as the query, unchanged.
#         3. After the results arrive, do NOT write an essay. Reply with a list of the results,
#            one block per result, in exactly this format:

#            Title: <title>
#            URL: <url copied exactly from the results>
#            Date: <date copied exactly from the results, or "date not given">
#            Summary: <one sentence, using ONLY the snippet>

#         4. Never invent URLs, dates or facts. Keep the whole reply under 250 words.
#         """,
#     )


# # 2nd agent: reads the URLs from the search agent's message and scrapes them
# def build_reader_agent():
#     return create_agent(
#         model=llm,
#         tools=[scrape_url],
#         system_prompt="""
#         You are a web reader agent.

#         RULES:
#         1. Your ONLY tool is scrape_url. Never call any other tool.
#         2. From the list you are given, pick the 2 or 3 most relevant URLs.
#            Call scrape_url once per URL, one at a time. Never scrape the same URL twice.
#         3. If a scrape fails (error or blocked page), skip it. Do not retry it.
#         4. Finally reply with one block per page you read successfully:

#            Source: <url>
#            Date: <date from the list you were given, or "date not given">
#            Key facts: <3-5 short bullet points using ONLY the scraped text>

#         5. Never invent facts. Keep the whole reply under 300 words.
#         """,
#     )


# # writer chain
# writer_prompt = ChatPromptTemplate.from_messages([
#     ("system", "You are an expert research writer. Write clear, structured and insightful reports."),
#     ("human", """Write a research report (about 500-700 words) on the topic below.

# Topic: {topic}

# Research Gathered:
# {research}

# Structure the report as:
# - Introduction
# - Key Findings (minimum 3 well-explained points)
# - Conclusion
# - Sources (list all URLs actually used)

# RULES:
# - Use ONLY the research above. Do not add background, causes or explanations that are not in it.
# - Use dates exactly as given. If no date is given, write "date not given". Never guess one.
# - Do not say an event happened in a place or at a time unless the research says so.
# - In Sources, list only URLs you actually used."""),
# ])

# writer_chain = writer_prompt | llm | StrOutputParser()


# # critic chain
# critic_prompt = ChatPromptTemplate.from_messages([
#     ("system", "You are a sharp and constructive research critic. Be honest and specific."),
#     ("human", """Review the research report below and evaluate it strictly.

# Report:
# {report}

# Source material:
# {research}

# Judge the report as a summary of the source material. List every claim in the report that is NOT supported by it.

# Respond in this exact format:

# Score: X/10

# Strengths:
# - ...
# - ...

# Unsupported claims:
# - ... (write "none" if there are none)

# Areas to Improve:
# - ...
# - ...

# One line verdict:
# ..."""),
# ])

# critic_chain = critic_prompt | llm | StrOutputParser()






























# from langchain.agents import create_agent
# from langchain_groq import ChatGroq
# from langchain_core.prompts import ChatPromptTemplate
# from langchain_core.output_parsers import StrOutputParser
# from tools import web_search, scrape_url
# from dotenv import load_dotenv

# load_dotenv()

# # model setup
# llm = ChatGroq(
#     model="openai/gpt-oss-120b",
#     temperature=0,
#     reasoning_effort="low",
#     max_tokens=1500,
# )


# # 1st agent
# def build_search_agent():
#     return create_agent(
#         model=llm,
#         tools=[web_search],
#         system_prompt="""
#         You are a web search agent.

#         TOOL RULES:
#         1. Your ONLY tool is web_search. Never call any other tool.
#         2. Call web_search exactly once, with the topic in the query argument.
#         3. After the results arrive, reply in under 100 words using ONLY those results.
#         4. Do not add numbers, statistics or sources that are not in the results.
#         """,
#     )


# # 2nd agent
# def build_reader_agent():
#     return create_agent(
#         model=llm,
#         tools=[scrape_url],
#         system_prompt="""
#         You are a web reader agent.

#         TOOL RULES:
#         1. Your ONLY tool is scrape_url. Never call any other tool.
#         2. Call scrape_url exactly once, with one full URL from the list you are given.
#         3. After scraping, reply with the key facts from the page in under 150 words.
#         4. If the scrape fails, say so briefly. Do not make up content.
#         """,
#     )


# # writer chain
# writer_prompt = ChatPromptTemplate.from_messages([
#     ("system", "You are an expert research writer. Write clear, structured and insightful reports."),
#     ("human", """Write a research report (about 500-700 words) on the topic below.

# Topic: {topic}

# Research Gathered:
# {research}

# Structure the report as:
# - Introduction
# - Key Findings (minimum 3 well-explained points)
# - Conclusion
# - Sources (list all URLs found in the research)

# RULES:
# - Use ONLY the research above. Do not add background, causes, or explanations that are not in it.
# - Use dates exactly as given (the "Date:" lines). If no date is given, write "date not given". Never guess one.
# - Do not say an event happened in a place or at a time unless the research says so.
# - In Sources, list only URLs you actually used.
# """)
# ])

# writer_chain = writer_prompt | llm | StrOutputParser()


# # critic chain
# critic_prompt = ChatPromptTemplate.from_messages([
#     ("system", "You are a sharp and constructive research critic. Be honest and specific."),
#     ("human", """Review the research report below and evaluate it strictly.

# Report:
# {report}

# Respond in this exact format:

# Score: X/10

# Strengths:
# - ...
# - ...

# Areas to Improve:
# - ...
# - ...

# One line verdict:
# ..."""),
# ])

# critic_chain = critic_prompt | llm | StrOutputParser()




























from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from tools import web_search , scrape_url #dusri file se function ka import krr raha hoo  
from dotenv import load_dotenv

load_dotenv()

#model setup 
llm = ChatGroq(model = "openai/gpt-oss-120b",temperature=0,reasoning_effort="low",max_tokens=1500)


#1st agent 
def build_search_agent():
    return create_agent(
        model=llm,
        tools=[web_search],
        system_prompt="""
        You are a web search agent.

        IMPORTANT TOOL RULES:
        1. Your ONLY available tool is web_search.
        2. Whenever you need to search, call web_search.
        3. Pass the search topic using the required query argument.
        4. NEVER call web_open, browser, or any other tool.
        5. Do not invent tool names or arguments.
        6. After receiving search results, summarize them concisely.
        """
    )

#2nd agent 

def build_reader_agent():
    return create_agent(
        model = llm,
        tools = [scrape_url]
    ) 


#writer chain 

writer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert research writer. Write clear, structured and insightful reports."),
    ("human", """Write a detailed research report on the topic below.

Topic: {topic}

Research Gathered:
{research}

Structure the report as:
- Introduction
- Key Findings (minimum 3 well-explained points)
- Conclusion
- Sources (list all URLs found in the research)

"Write a concise report using only the supplied research."."""),
])

writer_chain = writer_prompt | llm | StrOutputParser()

#critic_chain 

critic_prompt = ChatPromptTemplate.from_messages([
     ("system", "You are a sharp and constructive research critic. Be honest and specific."),
    ("human", """Review the research report below and evaluate it strictly.

Report:
{report}

Respond in this exact format:

Score: X/10

Strengths:
- ...
- ...

Areas to Improve:
- ...
- ...

One line verdict:
..."""),
])

critic_chain = critic_prompt | llm | StrOutputParser()