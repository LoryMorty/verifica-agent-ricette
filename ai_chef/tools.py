from langchain_community.tools import DuckDuckGoSearchRun
from langchain_community.utilities import DuckDuckGoSearchAPIWrapper
from langchain.tools import tool

wrapper = DuckDuckGoSearchAPIWrapper(region="it-it", max_results=3)
search = DuckDuckGoSearchRun(api_wrapper=wrapper)

@tool
def ricerca_ricette_mediterranee(query: str):
    """Cerca ricette mediterranee basate RIGOROSAMENTE sugli ingredienti forniti. 
    Esempio query: 'ricetta mediterranea solo con pasta, fagioli e olio'."""
    print(f"--- [TOOL] Ricerca Mediterranea per: {query} ---")
    try:
        return search.run(f"ricetta mediterranea originale {query}")
    except Exception:
        return "Errore di connessione. Chef, usa la tua conoscenza interna seguendo i vincoli dell'utente."

tools = [ricerca_ricette_mediterranee]
