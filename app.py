import streamlit as st

# Page settings
st.set_page_config(
    page_title="NeuroSense AI",
    page_icon="🧠",
    layout="wide"
)

# Title section
st.markdown("""

# 🧠 NeuroSense AI

### AI that listens beyond words

NeuroSense AI is a human-centered stress insight assistant powered by Gemma.

""")

st.markdown("---")

# Metrics
col1,col2,col3=st.columns(3)

with col1:

    st.metric(
    "AI Model",
    "Gemma"
    )

with col2:

    st.metric(
    "Privacy",
    "Focused"
    )

with col3:

    st.metric(
    "Mode",
    "Human-Centered"
    )

st.markdown("---")

# Features
st.subheader(
"Features"
)

st.info(
"""
💬 Emotional analysis

📊 Dashboard insights

🔒 Privacy-first approach

🧠 Context understanding
"""
)
st.markdown("---")

st.subheader(
"System Architecture"
)

st.code("""

User
   ↓
NeuroSense Interface
   ↓
Gemma AI Processing
   ↓
Emotion Analysis
   ↓
Stress Insights
   ↓
Dashboard Visualization

""")

st.markdown("---")

st.write(
"""
NeuroSense AI helps users express thoughts naturally while generating emotional insights and recommendations.
"""
)