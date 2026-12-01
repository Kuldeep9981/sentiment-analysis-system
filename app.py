import requests
import streamlit as st

API_URL = "https://imdb-sentiment-analysis-api-wkuk.onrender.com/predict"

st.set_page_config(
    page_title="Sentiment Analysis System",
    page_icon="🧠",
    layout="centered"
)

# ---------------- CSS STYLING ----------------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #0f1020, #19152f, #101827);
    color: white;
}

.block-container {
    max-width: 850px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}
.hero {
    text-align: center;
    padding: 25px 10px 15px 10px;
}
.hero-title {
    font-size: 42px;
    font-weight: 800;
    color: #ffffff;
}
.hero-title span {
    color: #a78bfa;
}
.hero-subtitle {
    color: #b8b8ca;
    font-size: 17px;
    margin-top: 10px;
}
.info-card {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.10);
    border-radius: 16px;
    padding: 18px;
    text-align: center;
    margin-bottom: 15px;
}
.result-card {
    padding: 25px;
    border-radius: 18px;
    text-align: center;
    margin-top: 20px;
    font-size: 22px;
    font-weight: 700;
}
.positive {
    background: rgba(34,197,94,0.12);
    border: 1px solid rgba(34,197,94,0.4);
    color: #4ade80;
}
.negative {
    background: rgba(248,113,113,0.12);
    border: 1px solid rgba(248,113,113,0.4);
    color: #f87171;
}
.footer {
    text-align: center;
    color: #8f91a5;
    font-size: 13px;
    padding-top: 30px;
}
div.stButton > button {
    width: 100%;
    border-radius: 12px;
    border: none;
    height: 48px;
    background: linear-gradient(90deg, #7c3aed, #6366f1);
    color: white;
    font-weight: 700;
    transition: 0.2s;
}
div.stButton > button:hover {
    border: 1px solid #a78bfa;
    color: white;
    background: linear-gradient(90deg, #6d28d9, #4f46e5);
}
.stTextArea textarea {
    color: #FFFFFF !important;
    background-color: #23243A !important;
    caret-color: #A78BFA !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #555575 !important;
    border-radius: 12px !important;
}
.stTextArea textarea::placeholder {
    color: #B8B8CA !important;
    opacity: 1 !important;
}
.stTextArea textarea:focus {
    border: 1px solid #A78BFA !important;
    box-shadow: 0 0 0 2px rgba(167, 139, 250, 0.20) !important;
}

/* Try an example expander: keep its label visible in all states */
[data-testid="stExpander"] details summary {
    background-color: #23243A !important;
    color: #FFFFFF !important;
    border: 1px solid #555575 !important;
    border-radius: 12px !important;
}
[data-testid="stExpander"] details summary:hover,
[data-testid="stExpander"] details summary:focus,
[data-testid="stExpander"] details summary:focus-visible {
    background-color: #2D2D48 !important;
    color: #FFFFFF !important;
    outline: none !important;
}
[data-testid="stExpander"] details summary p,
[data-testid="stExpander"] details summary span,
[data-testid="stExpander"] details summary svg {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
}

</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------
st.markdown("""
<div class="hero">
    <div class="hero-title">🧠 Sentiment <span>Analysis System</span></div>
    <div class="hero-subtitle">
        Understand the sentiment behind your text using Machine Learning.
    </div>
</div>
""", unsafe_allow_html=True)


# ---------------- INFO ----------------
st.markdown("""
<div class="info-card">
    ✨ Machine Learning &nbsp; | &nbsp; 🧠 Natural Language Processing &nbsp; | &nbsp; ⚡ Sentiment Prediction
</div>
""", unsafe_allow_html=True)


# ---------------- INTRO ----------------
st.markdown("""\n### What can you analyze?
Enter a text expressing an opinion, experience, or feedback. The system will analyze the wording and predict its sentiment.

- 🎬 Movie reviews and opinions
- 💬 Comments and personal experiences
- 🛍️ Product or service feedback
""")


# ---------------- INPUT ----------------
st.markdown("### ✍️ Enter your text")

positive_example = "I absolutely loved this movie! The story was beautiful, the acting was brilliant, and every moment kept me entertained. I would definitely watch it again."
negative_example = "This movie was incredibly boring. The story was weak, the acting was disappointing, and I regret wasting my time watching it."

with st.expander("💡 Try an example"):
    st.caption("Select an example to copy it into the text box.")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("😊 Load positive example"):
            st.session_state["sentiment_text"] = positive_example
    with col2:
        if st.button("😞 Load negative example"):
            st.session_state["sentiment_text"] = negative_example

review = st.text_area(
    "Enter your text below",
    placeholder="Type or paste your text here... For example: I really enjoyed this! It was a wonderful experience.",
    height=180,
    label_visibility="collapsed",
    key="sentiment_text"
)


# ---------------- PREDICTION ----------------
if st.button("🔍 Analyze Sentiment"):
    if not review.strip():
        st.warning("Please enter some text first.")
    else:
        try:
            with st.spinner("🤖 Analyzing your text..."):
                response = requests.post(
                    API_URL,
                    json={"review": review},
                    timeout=90
                )

            if response.status_code == 200:
                result = response.json()
                prediction = result["prediction"].lower()

                if prediction == "positive":
                    st.markdown("""
                    <div class="result-card positive">
                        😊 Positive Sentiment<br>
                        <span style="font-size:16px;font-weight:normal;">
                        This text expresses a positive sentiment.
                        </span>
                    </div>
                    """, unsafe_allow_html=True)
                elif prediction == "negative":
                    st.markdown("""
                    <div class="result-card negative">
                        😞 Negative Sentiment<br>
                        <span style="font-size:16px;font-weight:normal;">
                        This text expresses a negative sentiment.
                        </span>
                    </div>
                    """, unsafe_allow_html=True)
                else:
                    st.warning(f"Unexpected prediction: {prediction}")
            else:
                st.error(f"API Error: {response.status_code}")
                st.write(response.text)

        except requests.exceptions.Timeout:
            st.error("The API took too long to respond. Please try again.")
        except requests.exceptions.RequestException as e:
            st.error("Unable to connect to the sentiment API.")
            st.caption(str(e))
        except (ValueError, KeyError):
            st.error("The API returned an unexpected response format.")


# ---------------- FOOTER ----------------
st.markdown("""
<div class="footer">
    Built with Python · Streamlit · FastAPI · Machine Learning
</div>
""", unsafe_allow_html=True)

