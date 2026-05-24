import streamlit as st
from utils.gemma_api import analyze_with_gemma
from utils.database import save_history

st.title("💬 NeuroSense Chat")

st.subheader(
"Express your thoughts naturally"
)

text = st.text_area(
"How are you feeling today?",
height=150
)

if st.button("Analyze"):

    if text:

        with st.spinner("Analyzing emotional patterns..."):

            result=analyze_with_gemma(text)

            save_history(
                text,
                result
            )

        st.success(
            "Analysis Complete"
        )

        st.markdown("---")

        st.info(result)