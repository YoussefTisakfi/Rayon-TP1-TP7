import pandas as pd
import streamlit as st

from ui.client import analyse, call

st.set_page_config(page_title="Rayon | Avis", page_icon="🚲", layout="wide")
st.caption("RAYON   /   SERVICE CLIENT")
st.title("Les retours de l’atelier")
try:
    st.sidebar.success("API prête · " + call("/health")["model"])
except ValueError as exc:
    st.sidebar.error(str(exc))
st.sidebar.markdown(
    "**Priorité**  \nTraitez les avis négatifs puis relisez les avis incertains. Le score indique la confiance du modèle."
)
one, many = st.tabs(["Un avis", "Importer un lot"])
with one:
    value = st.text_area(
        "Avis du cycliste", placeholder="La pompe fuit dès la première utilisation…", max_chars=2000
    )
    if st.button("Analyser", type="primary"):
        row = analyse(value)
        if row["erreur"]:
            st.error(row["erreur"])
        else:
            label = row["verdict"]
            if label == "INDETERMINE":
                st.warning("Avis incertain · à faire vérifier par un humain")
            elif label == "NEGATIVE":
                st.error("Avis négatif · contacter le client")
            else:
                st.success("Avis positif")
            st.metric("Confiance", f"{row['score']:.1%}")
with many:
    upload = st.file_uploader("CSV UTF-8 avec une colonne text (100 avis maximum)", type="csv")
    if upload:
        try:
            table = pd.read_csv(upload, dtype=str, keep_default_na=False, nrows=101)
            if "text" not in table or not 1 <= len(table) <= 100:
                raise ValueError("Vérifiez la colonne text et le nombre de lignes.")
            if st.button("Traiter le lot"):
                result = pd.DataFrame([analyse(t) for t in table.text])
                st.dataframe(result, use_container_width=True)
                st.bar_chart(result.verdict.value_counts())
                result["text"] = result.text.map(
                    lambda t: "'" + t if t.lstrip().startswith(("=", "+", "-", "@")) else t
                )
                st.download_button(
                    "Exporter les résultats",
                    result.to_csv(index=False).encode("utf-8-sig"),
                    "avis.csv",
                    "text/csv",
                )
        except ValueError as exc:
            st.error(str(exc))
