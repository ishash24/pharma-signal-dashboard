import json
import pandas as pd
import streamlit as st

# ---------- DATA LOADING ----------

@st.cache_data
def load_data():
    # Make sure this name matches your file in the data/ folder
    json_path = "data/drug-event-0007-of-0029.json"

    with open(json_path) as f:
        raw = json.load(f)

    # Flatten reactions per patient
    df = pd.json_normalize(
        raw["results"],
        record_path=["patient", "reaction"],
        meta=["safetyreportid", "serious", "receivedate"],
        errors="ignore"
    )

    # Basic cleaning
    df["receivedate"] = pd.to_datetime(df["receivedate"], format="%Y%m%d", errors="coerce")

    serious_map = {
        "1": "Serious",
        "2": "Non-serious"
    }
    df["serious_label"] = df["serious"].astype(str).map(serious_map)

    return df


st.title("🩺 Drug Safety Signal Dashboard")
st.caption("Subset of FDA FAERS drug adverse event reports")

# Load data with safety net
try:
    df_reactions = load_data()
except Exception as e:
    st.error(f"Error loading data: {e}")
    st.stop()

st.write(f"Loaded **{len(df_reactions):,}** reaction records from FDA data.")

# Show a small preview so you can see it's real
st.subheader("Data preview")
st.dataframe(df_reactions.head(), use_container_width=True)

# Simple top reactions chart (no filters yet)
st.subheader("Top 15 reaction terms")

top_reactions = (
    df_reactions["reactionmeddrapt"]
    .value_counts()
    .head(15)
    .rename_axis("Reaction")
    .reset_index(name="Count")
)

st.bar_chart(top_reactions.set_index("Reaction")["Count"])
