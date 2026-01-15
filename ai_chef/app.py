import streamlit as st
import re
from agent import inizializza_chef
from parser import aggiorna_stato_cucina
from state import CucinaState
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

st.set_page_config(page_title="Chef Mediterraneo", page_icon="🍳", layout="wide")

if "messages" not in st.session_state:
    st.session_state.messages = []
if "cucina" not in st.session_state:
    st.session_state.cucina = CucinaState()

with st.sidebar:
    st.title("👤 Profilo Mediterraneo")
    st.write(f"👥 Persone: {st.session_state.cucina.numero_persone or '?'}")
    st.write(f"🎓 Livello: {st.session_state.cucina.livello_abilita or '?'}")
    st.markdown("---")
    st.subheader("🛒 Dispensa Reale")
    for ing in st.session_state.cucina.dispensa:
        st.write(f"- {ing.nome} ({ing.quantita})")
    
    if st.button("Reset"):
        st.session_state.messages = []
        st.session_state.cucina = CucinaState()
        st.rerun()

st.title("🍳 Chef AI: Solo Mediterraneo & Reale")

for m in st.session_state.messages:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

if prompt_user := st.chat_input("Cosa cuciniamo di mediterraneo?"):
    st.session_state.messages.append({"role": "user", "content": prompt_user})
    with st.chat_message("user"):
        st.markdown(prompt_user)

    with st.chat_message("assistant"):
        placeholder = st.empty()
        placeholder.markdown("👨‍🍳 *Lo Chef sta verificando i vincoli mediterranei...*")
        
        try:
            chef = inizializza_chef()
            # Context Construction (Pag. 253) - Passiamo solo gli ingredienti reali
            stato_json = st.session_state.cucina.json()
            sys_msg = f"DISPENSA UTENTE: {stato_json}. NON usare ingredienti fuori da questa lista."
            
            input_msgs = [SystemMessage(content=sys_msg)]
            for m in st.session_state.messages[-4:]:
                role = "user" if m["role"] == "user" else "assistant"
                input_msgs.append(HumanMessage(content=m["content"]) if role == "user" else AIMessage(content=m["content"]))
            
            risposta = chef.invoke({"messages": input_msgs}, config={"recursion_limit": 5})
            output = risposta["messages"][-1].content
            
            placeholder.markdown(output)
            st.session_state.messages.append({"role": "assistant", "content": output})
            
            # Aggiornamento stato (Slide 21)
            scambio = f"U: {prompt_user}\nA: {output}"
            st.session_state.cucina = aggiorna_stato_cucina(scambio, st.session_state.cucina)
            
        except Exception as e:
            placeholder.error(f"Errore tecnico: {str(e)}")
    st.rerun()
