import streamlit as st
import sentry_sdk

from utils.gemma_api import analyze_with_gemma
from utils.database import save_history
import utils.sentry_config


st.title("💬 NeuroSense Chat")

st.subheader(
    "Express your thoughts naturally"
)

text = st.text_area(
    "How are you feeling today?",
    height=150
)


if st.button("Analyze"):

    if not text.strip():

        st.warning(
            "Please enter how you are feeling."
        )

    else:

        try:

            with st.spinner(
                "Analyzing emotional patterns..."
            ):

                result = analyze_with_gemma(text)

                save_history(
                    text,
                    result["explanation"],
                    result["stress_level"],
                    result["emotion"]
                )

            st.success(
                "Analysis Complete"
            )

            st.markdown("---")

            st.subheader("Stress Level")

            st.info(
                result["stress_level"]
            )

            st.subheader("Emotion")

            st.info(
                result["emotion"]
            )

            st.subheader("Explanation")

            st.write(
                result["explanation"]
            )

            st.subheader("Recommendations")

            st.write(
                result["recommendations"]
            )

        except Exception as e:

            sentry_sdk.capture_exception(e)

            st.error(
                "AI analysis failed. Please try again."
            )