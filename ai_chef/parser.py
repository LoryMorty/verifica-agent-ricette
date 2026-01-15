from langchain_groq import ChatGroq
from state import CucinaState
import os

def aggiorna_stato_cucina(scambio: str, stato_attuale: CucinaState) -> CucinaState:
    llm = ChatGroq(model="llama-3.1-8b-instant", temperature=0)
    structured_llm = llm.with_structured_output(CucinaState)
    
    prompt = f"""Analizza lo scambio per aggiornare il profilo cucina.
    - Estrai ingredienti, persone, allergie e abilità.
    - Se l'utente specifica quantità o scadenze, aggiorna i dati esistenti.
    
    Stato Attuale: {stato_attuale.json()}
    Ultimo Scambio: {scambio}
    """
    try:
        return structured_llm.invoke(prompt)
    except:
        return stato_attuale
