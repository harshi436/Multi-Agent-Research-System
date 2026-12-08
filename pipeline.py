# import re
# import time
# from agents import build_search_agent, build_reader_agent, writer_chain, critic_chain

# PAUSE_SECONDS = 20  # spacing for Groq's free-tier tokens-per-minute limit


# def last_message(agent_result) -> str:
#     """The final AI message of an agent run."""
#     return str(agent_result["messages"][-1].content)


# def raw_tool_output(agent_result) -> str:
#     """Raw tool outputs of an agent run (used only as a fallback)."""
#     return "\n\n".join(str(m.content) for m in agent_result["messages"] if m.type == "tool")


# def run_research_pipeline(topic: str) -> dict:
#     state = {}

#     # step 1 - search agent (uses the Tavily tool)
#     print("\n" + "=" * 50)
#     print("step 1 - search agent is working ...")
#     print("=" * 50)

#     search_agent = build_search_agent()
#     search_result = search_agent.invoke(
#         {"messages": [("user", topic)]},
#         config={"recursion_limit": 6},   # prevents endless tool loops
#     )

#     state["search_results"] = last_message(search_result)

#     # safety net: if the AI message lost the URLs, fall back to the raw Tavily output
#     if not re.search(r"https?://", state["search_results"]):
#         state["search_results"] = raw_tool_output(search_result) or state["search_results"]

#     print("\nsearch result:\n", state["search_results"])
#     time.sleep(PAUSE_SECONDS)

#     # step 2 - reader agent (uses the scrape tool on URLs from step 1's message)
#     print("\n" + "=" * 50)
#     print("step 2 - Reader agent is scraping top resources ...")
#     print("=" * 50)

#     reader_agent = build_reader_agent()
#     reader_result = reader_agent.invoke(
#         {"messages": [("user",
#             f"Topic: '{topic}'.\n"
#             f"Pick the most relevant URLs from the search results below and scrape them.\n\n"
#             f"{state['search_results']}"
#         )]},
#         config={"recursion_limit": 10},  # allows up to ~3 scrapes
#     )

#     state["scraped_content"] = last_message(reader_result)
#     print("\nscraped content:\n", state["scraped_content"])
#     time.sleep(PAUSE_SECONDS)

#     # step 3 - writer chain (uses the search message + reader message)
#     print("\n" + "=" * 50)
#     print("step 3 - Writer is drafting the report ...")
#     print("=" * 50)

#     research_combined = (
#         f"SEARCH RESULTS:\n{state['search_results']}\n\n"
#         f"DETAILED SCRAPED CONTENT:\n{state['scraped_content']}"
#     )

#     state["report"] = writer_chain.invoke({
#         "topic": topic,
#         "research": research_combined,
#     })
#     print("\nFinal Report\n", state["report"])
#     time.sleep(PAUSE_SECONDS)

#     # step 4 - critic chain
#     print("\n" + "=" * 50)
#     print("step 4 - critic is reviewing the report ...")
#     print("=" * 50)

#     state["feedback"] = critic_chain.invoke({
#         "report": state["report"],
#         "research": research_combined,
#     })
#     print("\ncritic report\n", state["feedback"])

#     return state


# if __name__ == "__main__":
#     topic = input("\nEnter a research topic: ")
#     run_research_pipeline(topic)












































# import re
# import time
# from agents import build_reader_agent, build_search_agent, writer_chain, critic_chain

# PAUSE_SECONDS = 15  # spacing between steps for Groq's free-tier tokens-per-minute limit


# def get_tool_output(agent_result) -> str:
#     """Return the raw tool output from an agent run, not the LLM's summary."""
#     msgs = agent_result["messages"]
#     outputs = [str(m.content) for m in msgs if m.type == "tool"]
#     return "\n\n".join(outputs) if outputs else str(msgs[-1].content)


# def run_research_pipeline(topic: str) -> dict:
#     state = {}

#     # step 1 - search agent
#     print("\n" + "=" * 50)
#     print("step 1 - search agent is working ...")
#     print("=" * 50)

#     search_agent = build_search_agent()
#     search_result = search_agent.invoke({
#         "messages": [("user", f"Find recent, reliable and detailed information about: {topic}")]
#     })

#     state["search_results"] = get_tool_output(search_result)
#     print("\nsearch result:\n", state["search_results"])

#     time.sleep(PAUSE_SECONDS)

#     # step 2 - reader agent
#     print("\n" + "=" * 50)
#     print("step 2 - Reader agent is scraping top resources ...")
#     print("=" * 50)

#     urls = re.findall(r"URL:\s*(\S+)", state["search_results"])

#     if urls:
#         url_list = "\n".join(urls)
#         reader_agent = build_reader_agent()
#         reader_result = reader_agent.invoke({
#             "messages": [("user",
#                 f"Topic: '{topic}'.\n"
#                 f"Pick the most relevant URL from this list and scrape it:\n{url_list}"
#             )]
#         })
#         state["scraped_content"] = get_tool_output(reader_result)[:3000]
#     else:
#         state["scraped_content"] = "No URLs were found in the search results."

#     print("\nscraped content:\n", state["scraped_content"])

#     time.sleep(PAUSE_SECONDS)

#     # step 3 - writer chain
#     print("\n" + "=" * 50)
#     print("step 3 - Writer is drafting the report ...")
#     print("=" * 50)

#     research_combined = (
#         f"SEARCH RESULTS:\n{state['search_results']}\n\n"
#         f"DETAILED SCRAPED CONTENT:\n{state['scraped_content']}"
#     )

#     state["report"] = writer_chain.invoke({
#         "topic": topic,
#         "research": research_combined,
#     })

#     print("\nFinal Report\n", state["report"])

#     time.sleep(PAUSE_SECONDS)

#     # step 4 - critic chain
#     print("\n" + "=" * 50)
#     print("step 4 - critic is reviewing the report ...")
#     print("=" * 50)

#     state["feedback"] = critic_chain.invoke({"report": state["report"]})

#     print("\ncritic report\n", state["feedback"])

#     return state


# if __name__ == "__main__":
#     topic = input("\nEnter a research topic: ")
#     run_research_pipeline(topic)































from agents import build_reader_agent , build_search_agent , writer_chain , critic_chain

def run_research_pipeline(topic : str) -> dict:

    state = {}

    #search agent working 
    print("\n"+" ="*50)
    print("step 1 - search agent is working ...")
    print("="*50)

    search_agent = build_search_agent()
    search_result = search_agent.invoke({
        "messages" : [("user", f"Find recent, reliable and detailed information about: {topic}")]
      })
    
    state["search_results"] = search_result['messages'][-1].content

    print("\n search result ",state['search_results'])

    #step 2 - reader agent 
    print("\n"+" ="*50)
    print("step 2 - Reader agent is scraping top resources ...")
    print("="*50)

    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke({
        "messages": [("user",
            f"Based on the following search results about '{topic}', "
            f"pick the most relevant URL and scrape it for deeper content.\n\n"
            f"Search Results:\n{state['search_results'][:800]}"
        )]
    })

    state['scraped_content'] = reader_result['messages'][-1].content

    print("\nscraped content: \n", state['scraped_content'])

    #step 3 - writer chain 

    print("\n"+" ="*50)
    print("step 3 - Writer is drafting the report ...")
    print("="*50)

    research_combined = (
        f"SEARCH RESULTS : \n {state['search_results']} \n\n"
        f"DETAILED SCRAPED CONTENT : \n {state['scraped_content']}"
    )

    state["report"] = writer_chain.invoke({
        "topic" : topic,
        "research" : research_combined
    })

    print("\n Final Report\n",state['report'])

    #critic report 

    print("\n"+" ="*50)
    print("step 4 - critic is reviewing the report ")
    print("="*50)

    state["feedback"] = critic_chain.invoke({
        "report":state['report']
    })

    print("\n critic report \n", state['feedback'])

    return state



if __name__ == "__main__":
    topic = input("\n Enter a research topic : ")
    run_research_pipeline(topic)