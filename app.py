
import streamlit as st
from detector.preprocessing import preprocess_text
from detector.prediction import predict_text

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="VERITEXT | AI Writing Intelligence",
    page_icon="◈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# PREMIUM DESIGN SYSTEM
# ==========================================

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Orbitron:wght@400;500;600;700;800&display=swap');

:root {
    --background: #070c14;
    --panel: #101a28;
    --panel-light: #142438;
    --cyan: #51dfff;
    --blue: #168db8;
    --silver: #dce8f0;
    --muted: #8297aa;
    --border: #20374b;
}

.stApp {
    background:
        radial-gradient(ellipse at 50% -15%, #12334a 0%, transparent 50%),
        linear-gradient(145deg, #070c14, #0a1420 55%, #060b12);
    color: var(--silver);
    font-family: 'Inter', sans-serif;
}

#MainMenu, footer, header {
    visibility: hidden;
}

.block-container {
    max-width: 1450px;
    padding-top: 2.2rem;
    padding-bottom: 2rem;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #080f19;
    border-right: 1px solid var(--border);
}

[data-testid="stSidebar"] p {
    color: #a6bacb;
}

/* BRAND */

.brand {
    font-family: 'Orbitron', sans-serif;
    font-size: 25px;
    font-weight: 800;
    letter-spacing: 3px;
    color: var(--cyan);
    text-shadow: 0 0 18px #51dfff44;
}

.brand-sub {
    color: var(--muted);
    font-size: 10px;
    letter-spacing: 2px;
}

/* HEADINGS */

.hero-title {
    font-family: 'Orbitron', sans-serif;
    font-size: clamp(32px, 5vw, 51px);
    font-weight: 800;
    letter-spacing: 4px;
    color: var(--cyan);
    text-shadow: 0 0 22px #51dfff44;
}

.hero-subtitle {
    color: #91aabe;
    font-size: 13px;
    letter-spacing: 2px;
    line-height: 1.8;
}

/* STATUS BAR */

.status-bar {
    background: linear-gradient(90deg, #102a3b, #0b1b29);
    border: 1px solid #22516a;
    border-radius: 8px;
    padding: 13px 17px;
    color: #7ce8ff;
    font-family: 'Orbitron', sans-serif;
    font-size: 10px;
    letter-spacing: 1.5px;
}

/* PANELS */

.panel {
    background: linear-gradient(145deg, #122235, #0b1623);
    border: 1px solid var(--border);
    border-radius: 13px;
    padding: 23px;
    margin-bottom: 18px;
    box-shadow: 0 8px 30px #00000022;
}

.panel-heading {
    font-family: 'Orbitron', sans-serif;
    color: var(--cyan);
    font-size: 13px;
    font-weight: 600;
    letter-spacing: 2px;
    margin-bottom: 14px;
}

/* TEXT INPUT */

.stTextArea textarea {
    background: #07111d !important;
    color: #e4f6ff !important;
    border: 1px solid #28516b !important;
    border-radius: 9px !important;
    font-family: 'Inter', sans-serif !important;
    line-height: 1.7 !important;
}

.stTextArea textarea:focus {
    border-color: var(--cyan) !important;
    box-shadow: 0 0 14px #51dfff33 !important;
}

/* BUTTONS */

.stButton > button {
    background: linear-gradient(100deg, #087ba9, #16b7d5);
    border: 1px solid #55dfff;
    color: white;
    border-radius: 8px;
    min-height: 46px;
    font-weight: 700;
    letter-spacing: 1px;
    transition: all .2s ease;
}

.stButton > button:hover {
    background: linear-gradient(100deg, #119dc9, #43d9ef);
    box-shadow: 0 0 20px #51dfff55;
    color: white;
}

/* METRICS */

[data-testid="stMetric"] {
    background: #101f30;
    border: 1px solid #25445c;
    border-radius: 10px;
    padding: 18px;
}

[data-testid="stMetricLabel"] {
    color: #93aec1;
}

[data-testid="stMetricValue"] {
    color: var(--cyan);
    font-family: 'Orbitron', sans-serif;
}

/* SELECT BOXES */

.stSelectbox div[data-baseweb="select"] > div {
    background: #0b1927;
    border-color: #28516b;
    color: white;
}

/* EXPANDERS */

[data-testid="stExpander"] {
    background: #0c1a29;
    border: 1px solid var(--border);
    border-radius: 9px;
}

/* DIVIDERS */

hr {
    border-color: #20374b;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #607c91;
    font-size: 10px;
    letter-spacing: 2px;
    line-height: 2;
    padding: 22px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.markdown("""
    <div class="brand">VERITEXT ◈</div>
    <div class="brand-sub">ARTIFICIAL INTELLIGENCE LAB</div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### PLATFORM")

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Text Analysis",
            "Model Comparison",
            "System Information"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("### SYSTEM STATUS")

    st.markdown("""
    <div class="status-bar">
        ● INTERFACE ONLINE<br><br>
        ● PREPROCESSING READY<br><br>
        ● MODEL A: TRAINED — EXPERIMENTAL
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.caption("VERITEXT RESEARCH BUILD 01")


# ==========================================
# MAIN HEADER
# ==========================================

st.markdown("""
<div class="hero-title">VERITEXT</div>
<div class="hero-subtitle">
MULTILINGUAL AI DETECTION & WRITING INTELLIGENCE PLATFORM
</div>
""", unsafe_allow_html=True)

st.write("")

st.markdown("""
<div class="status-bar">
    ◈ NEURAL SYSTEMS DIVISION
    &nbsp;&nbsp; | &nbsp;&nbsp;
    EXPERIMENTAL RESEARCH INTERFACE
    &nbsp;&nbsp; | &nbsp;&nbsp;
    BUILD 01
</div>
""", unsafe_allow_html=True)

st.write("")





# ==========================================
# DASHBOARD PAGE
# ==========================================

if page == "Dashboard":

    st.markdown("""
    <div class="panel">
        <div class="panel-heading">◈ INTELLIGENCE OVERVIEW</div>
        <p style="color:#b5c9d8; line-height:1.9;">
        VERITEXT is an experimental multilingual text
        analysis platform designed to investigate linguistic
        patterns associated with human-written and
        AI-generated content.
        </p>
        <p style="color:#51dfff; font-size:12px;">
        LANGUAGE TARGETS: ENGLISH / FILIPINO / TAGLISH
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### PLATFORM MODULES")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="panel">
            <div class="panel-heading">01 / ANALYSIS</div>
            <p style="color:#9eb5c7;">Text preprocessing and linguistic analysis.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="panel">
            <div class="panel-heading">02 / MODELS</div>
            <p style="color:#9eb5c7;">Baseline and multilingual model development.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class="panel">
            <div class="panel-heading">03 / EVALUATION</div>
            <p style="color:#9eb5c7;">Model testing and performance comparison.</p>
        </div>
        """, unsafe_allow_html=True)

    st.info(
        "VERITEXT BASELINE MODEL IS TRAINED AND CONNECTED. "
        "Current detection results are experimental and based on English-language training data."
    )




# ==========================================
# TEXT ANALYSIS PAGE
# ==========================================

elif page == "Text Analysis":

    st.markdown("""
    <div class="panel-heading">◈ TEXT INPUT TERMINAL</div>
    """, unsafe_allow_html=True)

    user_text = st.text_area(
        "Enter text",
        height=280,
        placeholder=">>> INSERT TEXT FOR ANALYSIS...\n\nPaste English, Filipino, or Taglish text here.",
        label_visibility="collapsed"
    )

    st.write("")

    analyze = st.button(
        "⚡ INITIATE TEXT ANALYSIS",
        use_container_width=True
    )

    if analyze:

        if not user_text.strip():
            st.warning("INPUT REQUIRED: Please enter text.")

        else:
            try:
                cleaned_text = preprocess_text(user_text)

                words = cleaned_text.split()
                word_count = len(words)
                character_count = len(cleaned_text)

                sentence_count = sum(
                    cleaned_text.count(mark)
                    for mark in [".", "!", "?"]
                )

                st.success("TEXT PREPROCESSING COMPLETE")

                st.markdown("### TEXT DIAGNOSTICS")

                col1, col2, col3 = st.columns(3)

                with col1:
                    st.metric("WORD COUNT", word_count)

                with col2:
                    st.metric("CHARACTERS", character_count)

                with col3:
                    st.metric("SENTENCES", sentence_count)

                with st.expander("VIEW PROCESSED TEXT"):
                    st.code(cleaned_text, language="text")

                st.markdown("### ◈ DETECTION ENGINE")

                try:
                    result = predict_text(cleaned_text)

                    prediction = result["prediction"]

                           if prediction == "ai":
                        st.warning(
                            "MODEL RESULT: AI-LIKE WRITING PATTERNS"
                        )
                    else:
                        st.success(
                            "MODEL RESULT: HUMAN-LIKE WRITING PATTERNS"
                        )

                    st.caption(
                        "Experimental classification only. "
                        "This result is not proof of authorship."
                    )

                except FileNotFoundError:
                    st.info(
                        "DETECTION ENGINE: Awaiting trained model. "
                        "No AI detection result is available yet."
                    )

                except Exception as error:
                    st.error(
                        f"DETECTION ERROR: {error}"
                    )

            except Exception as error:
                st.error(f"PROCESSING ERROR: {error}")


# ==========================================
# MODEL COMPARISON PAGE
# ==========================================

elif page == "Model Comparison":

    st.markdown("""
    <div class="panel-heading">◈ MODEL DEVELOPMENT CENTER</div>
    """, unsafe_allow_html=True)

    st.write(
        "VERITEXT will compare two different machine-learning approaches."
    )

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="panel">
            <div class="panel-heading">MODEL A</div>
            <h3 style="color:#dce8f0;">TF-IDF + Logistic Regression</h3>
            <p style="color:#91aabe;">
            A lightweight machine-learning baseline
            for identifying writing patterns.
            </p>
            <p style="color:#51dfff;">STATUS: TRAINED — EXPERIMENTAL</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="panel">
            <div class="panel-heading">MODEL B</div>
            <h3 style="color:#dce8f0;">XLM-RoBERTa</h3>
            <p style="color:#91aabe;">
            A multilingual transformer model
            for advanced text classification.
            </p>
            <p style="color:#51dfff;">STATUS: NOT TRAINED</p>
        </div>
        """, unsafe_allow_html=True)

    st.warning(
        "Model comparison will become available after "
        "both models are trained and evaluated."
    )


# ==========================================
# SYSTEM INFORMATION PAGE
# ==========================================

elif page == "System Information":

    st.markdown("""
    <div class="panel-heading">◈ SYSTEM INFORMATION</div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="panel">
        <p style="color:#51dfff;">PLATFORM NAME</p>
        <h3>VERITEXT</h3>

        <p style="color:#51dfff;">PROJECT TYPE</p>
        <p>Multilingual AI Text Detection Research</p>

        <p style="color:#51dfff;">INTERFACE</p>
        <p>Python + Streamlit</p>

        <p style="color:#51dfff;">TARGET LANGUAGES</p>
        <p>English, Filipino, and Taglish</p>

        <p style="color:#51dfff;">DETECTION ENGINE</p>
       <p>Model A: TF-IDF + Logistic Regression</p>
<p style="color:#51dfff;">STATUS: TRAINED — EXPERIMENTAL</p>
<p>Model B: XLM-RoBERTa — NOT TRAINED</p>
<p>Current training language: English</p>
    </div>
    """, unsafe_allow_html=True)

    st.caption(
        "AI detection is probabilistic. Results must be "
        "evaluated carefully and should not be treated as "
        "proof of authorship."
    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.markdown("""
<div class="footer">
    VERITEXT ◈<br>
    MULTILINGUAL AI INTELLIGENCE PLATFORM<br>
    RESEARCH BUILD 01 | EXPERIMENTAL
</div>
""", unsafe_allow_html=True)
