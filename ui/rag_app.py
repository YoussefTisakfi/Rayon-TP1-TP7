import streamlit as st

from ui.client import call

st.set_page_config(page_title="Rayon | Cours")
st.caption("RAYON   /   BIBLIOTHÈQUE")
st.title("Interroger les TP")
q = st.text_input("Question sur le cours", max_chars=500)
tp = st.selectbox("Limiter les sources", ["Tous"] + [f"TP{i}" for i in range(1, 8)])
try:
    if st.button("Chercher", type="primary"):
        with st.spinner("Recherche des passages…"):
            r = call("/v1/rag/ask", {"question": q, "tp": None if tp == "Tous" else tp})
        if r["abstention"]:
            st.warning(r["motif"])
        st.write(r["reponse"])
        for c in r["citations"]:
            name, _, section = c["source"].partition("@")
            st.caption(
                f"Source · {name} · passage {int(section) + 1}" if section.isdigit() else name
            )
            if c["extrait"] != r["reponse"]:
                st.text(c["extrait"])
    with st.expander("Index du cours"):
        if st.button("État de l’index"):
            st.json(call("/v1/rag/stats"))
        if st.button("Réindexer le corpus local"):
            st.json(call("/v1/rag/ingest", {}))
except ValueError as exc:
    st.error(str(exc))
