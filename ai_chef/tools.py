from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.utilities import DuckDuckGoSearchAPIWrapper
from langchain.tools import tool

wrapper = DuckDuckGoSearchAPIWrapper(region="it-it", max_results=3)
search = DuckDuckGoSearchRun(api_wrapper=wrapper)

@tool
def cerca_ricette_web(query: str):
    """Cerca ricette online basate su sottoinsiemi di ingredienti forniti."""
    return search.run(f"ricetta dettagliata {query}")

tools = [cerca_ricette_web]
