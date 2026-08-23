import streamlit as st
from utils.database import get_history
import pandas as pd
import plotly.express as px


st.title("📊 NeuroSense Dashboard")

history = get_history()

count = len(history)


col1, col2, col3 = st.columns(3)


with col1:
    st.metric(
        "Total Sessions",
        count
    )


with col2:
    st.metric(
        "AI Model",
        "Gemma"
    )


with col3:
    st.metric(
        "Privacy",
        "Focused"
    )


if count > 0:

    stress_mapping = {
        "Low": 33,
        "Moderate": 66,
        "High": 100
    }

    rows = []

    for session in history:

        session_id = session[0]
        stress_level = session[3]
        emotion = session[4]

        if stress_level in stress_mapping:

            rows.append({
                "Session": session_id,
                "Stress Level": stress_level,
                "Emotion": emotion,
                "Stress": stress_mapping[stress_level]
            })


    if rows:

        df = pd.DataFrame(rows)


        fig = px.area(
            df,
            x="Session",
            y="Stress",
            hover_data=[
                "Stress Level",
                "Emotion"
            ],
            title="Stress Trend Analysis"
        )


        fig.update_yaxes(
            tickvals=[33, 66, 100],
            ticktext=[
                "Low",
                "Moderate",
                "High"
            ],
            range=[0, 100]
        )


        st.plotly_chart(
            fig,
            width="stretch"
        )

    else:

        st.info(
            "No valid stress analysis available yet."
        )