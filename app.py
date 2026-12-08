import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.set_page_config(
    page_title="Awaaz360 | Citizen Intelligence",
    page_icon="🎙️",
    layout="wide"
)

BASE = Path(__file__).resolve().parent

CATEGORY_PATH = BASE / "outputs/category_model/category_model.joblib"
SENTIMENT_PATH = BASE / "outputs/sentiment_model/sentiment_model.joblib"
DATA_PATH = BASE / "data/processed/multilingual_balanced_360.csv"

DEPARTMENTS = {
    "Roads & Infrastructure": "Public Works Department",
    "Water Supply": "Water & Sanitation Agency",
    "Electricity": "Electricity Distribution Department",
    "Sanitation": "Waste Management Department",
    "Healthcare": "Health Department",
    "Education": "School Education Department",
    "Traffic": "Traffic Police",
    "General Complaints": "Relevant Public Service Department"
}

st.markdown("""
<style>
.stApp {background:#0b1016;color:#edf2f7;}
[data-testid="stSidebar"] {background:#111923;}
.block-container {padding-top:2rem;max-width:1450px;}
h1,h2,h3 {color:#f3f6fa;}
.metric-card {
    background:#151f2b;border:1px solid #293747;
    padding:20px;border-radius:13px;
}
.small-muted {color:#9aabba;font-size:13px;}
.result-card {
    background:#151f2b;border:1px solid #344456;
    padding:18px;border-radius:12px;margin-bottom:10px;
}
</style>
""", unsafe_allow_html=True)

@st.cache_resource
def load_models():
    return (
        joblib.load(CATEGORY_PATH),
        joblib.load(SENTIMENT_PATH)
    )

@st.cache_data
def load_data():
    if DATA_PATH.exists():
        return pd.read_csv(DATA_PATH)
    return pd.DataFrame()

def assess_priority(text):
    t = text.lower()

    urgent_words = [
        "fire", "accident", "emergency", "danger",
        "life threatening", "electric shock",
        "آگ", "حادثہ", "خطرہ", "ایمرجنسی"
    ]
    high_words = [
        "severe", "major", "blocked", "outage",
        "several days", "no water", "no electricity",
        "بہت خراب", "کئی دن", "بند"
    ]

    if any(word in t for word in urgent_words):
        return "Urgent", "Possible immediate safety risk"
    if any(word in t for word in high_words):
        return "High", "Potential major service disruption"
    return "Medium", "Routine assessment required"

st.sidebar.markdown("# 🎙️ Awaaz360")
st.sidebar.caption("Citizen Feedback Intelligence")
page = st.sidebar.radio(
    "NAVIGATION",
    ["Overview", "Analyze Feedback", "Dataset Explorer"]
)
st.sidebar.divider()
st.sidebar.caption("AI-powered multilingual feedback analysis")

try:
    category_model, sentiment_model = load_models()
except Exception as e:
    st.error(f"Could not load trained models: {e}")
    st.stop()

data = load_data()

if page == "Overview":
    st.title("Citizen Intelligence Overview")
    st.caption("A multilingual AI workspace for understanding public feedback.")

    total = len(data) if not data.empty else 0
    categories = data["category"].nunique() if "category" in data.columns else 0
    languages = data["language"].nunique() if "language" in data.columns else 0

    c1, c2, c3 = st.columns(3)
    c1.metric("Dataset Samples", total)
    c2.metric("Complaint Categories", categories)
    c3.metric("Languages", languages)

    st.markdown("### Dataset insights")
    if not data.empty:
        left, right = st.columns(2)
        with left:
            st.markdown("**Category distribution**")
            st.bar_chart(data["category"].value_counts())
        with right:
            st.markdown("**Language distribution**")
            st.bar_chart(data["language"].value_counts())

        if "sentiment" in data.columns:
            st.markdown("**Sentiment distribution**")
            st.bar_chart(data["sentiment"].value_counts())

    st.info(
        "The current dataset is synthetic and intended for development "
        "and model experimentation. It does not represent verified citizen complaints."
    )

elif page == "Analyze Feedback":
    st.title("Analyze Citizen Feedback")
    st.caption("Enter feedback in English, Urdu or Roman Urdu.")

    text_input = st.text_area(
        "Citizen feedback",
        height=150,
        placeholder="Example: Hamare ilaqay mein pani ki supply band hai..."
    )

    use_transformer = st.checkbox(
        "Also run multilingual Transformer comparison (slower)",
        value=False
    )

    if st.button("Analyze Feedback", type="primary", use_container_width=True):
        if not text_input.strip():
            st.warning("Please enter feedback first.")
        else:
            category = category_model.predict([text_input])[0]
            sentiment = sentiment_model.predict([text_input])[0]
            priority, reason = assess_priority(text_input)
            department = DEPARTMENTS.get(category, "Relevant Department")

            category_conf = None
            sentiment_conf = None

            if hasattr(category_model, "predict_proba"):
                category_conf = float(category_model.predict_proba([text_input]).max())
            if hasattr(sentiment_model, "predict_proba"):
                sentiment_conf = float(sentiment_model.predict_proba([text_input]).max())

            st.markdown("### Analysis results")
            a, b, c = st.columns(3)
            a.metric("Predicted Category", category)
            b.metric("Predicted Sentiment", sentiment)
            c.metric("Suggested Priority", priority)

            st.markdown(f"""
            <div class="result-card">
                <b>Recommended Department</b><br>
                {department}<br><br>
                <b>Priority explanation</b><br>
                {reason}
            </div>
            """, unsafe_allow_html=True)

            x, y = st.columns(2)
            x.metric(
                "Category model confidence",
                f"{category_conf:.1%}" if category_conf is not None else "N/A"
            )
            y.metric(
                "Sentiment model confidence",
                f"{sentiment_conf:.1%}" if sentiment_conf is not None else "N/A"
            )

            st.caption(
                "Priority is a preliminary keyword-based heuristic, not a trained or human-verified prediction. "
                "Model confidence is not the same as accuracy."
            )

            if use_transformer:
                with st.spinner("Loading multilingual Transformer..."):
                    try:
                        from transformers import pipeline
                        transformer = pipeline(
                            "sentiment-analysis",
                            model="cardiffnlp/twitter-xlm-roberta-base-sentiment"
                        )
                        result = transformer(text_input, truncation=True)[0]
                        st.markdown("### Transformer comparison")
                        st.metric(
                            "Transformer sentiment",
                            result["label"].capitalize(),
                            f"Confidence: {result['score']:.1%}"
                        )
                        st.caption(
                            "Experimental result. Validate Urdu and Roman Urdu predictions before operational use."
                        )
                    except Exception as e:
                        st.error(f"Transformer could not run: {e}")

elif page == "Dataset Explorer":
    st.title("Dataset Explorer")
    st.caption("Explore the multilingual development dataset.")

    if data.empty:
        st.warning("Dataset file not found.")
    else:
        st.metric("Total records", len(data))
        if "language" in data.columns:
            selected_language = st.selectbox(
                "Filter by language",
                ["All"] + sorted(data["language"].dropna().unique().tolist())
            )
            if selected_language != "All":
                data = data[data["language"] == selected_language]

        st.dataframe(data, use_container_width=True, hide_index=True)
        st.download_button(
            "Download displayed records",
            data=data.to_csv(index=False).encode("utf-8-sig"),
            file_name="awaaz360_dataset.csv",
            mime="text/csv"
        )
