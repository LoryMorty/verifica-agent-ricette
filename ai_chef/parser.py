from langchain_groq import ChatGroq
from state import CucinaState
import os

def aggiorna_stato_cucina(scambio: str, stato_attuale: CucinaState) -> CucinaState:
    # Usiamo 8b per l'estrazione: è velocissimo e non blocca l'interfaccia
    llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)
    structured_llm = llm.with_structured_output(CucinaState)
    
    prompt = f"""Analizza lo scambio e aggiorna il profilo cucina.
    Dati da mappare: ingredienti, allergie, preferenze, numero_persone (int), livello_abilita.
    
    Stato Attuale: {stato_attuale.json()}
    Ultimo Scambio: {scambio}
    """
    try:
        return structured_llm.invoke(prompt)
    except:
        return stato_attuale
