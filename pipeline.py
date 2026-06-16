from agents import build_search_agent, build_reader_agent, writer_chain, critic_chain


def run_research_pipeline(topic: str) -> dict:
    state = {}

    # Step 1: Search the web for the topic
    print("\n"+"="*20 + " Step 1: Web Search " + "="*20 + "\n")
    search_agent = build_search_agent()
    search_result = search_agent.invoke(
        {"messages": [("user", f"find recent, reliable information about {topic}")]})
    state['search_result'] = search_result['messages'][-1].content
    print(f"Search Result:\n{state['search_result']}\n")

    # Step 2: Scrape the URLs from the search result
    print("\n"+"="*20 + " Step 2: Scrape URLs " + "="*20 + "\n")
    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke({"messages": [("user", f"Based on the following search results about {topic}, "
                                                       f"pick the most relevant URLs and scrape for deeper content.\n\n"
                                                       f"search results:\n{state['search_result'][:800]}")]})
    state["scraped_content"] = reader_result["messages"][-1].content
    print("\n Scraped content \n", state["scraped_content"])

    # Step 3: Write a research report based on the gathered information
    print("\n"+"="*20 + " Step 3: Write Report " + "="*20 + "\n")
    report = writer_chain.invoke({
        "topic": topic,
        "research": f"{state['search_result']}\n\n{state['scraped_content']}"
    })
    state["report"] = report
    print("\n Research Report \n", state["report"])

    # Step 4: Critique the report for improvements
    print("\n"+"="*20 + " Step 4: Critique Report " + "="*20 + "\n")
    critique = critic_chain.invoke({"report": state["report"]})
    state["critique"] = critique
    print("\n Report Critique \n", state["critique"])

    return state


if __name__ == "__main__":
    topic = input("\nEnter a research topic: ")
    run_research_pipeline(topic)
