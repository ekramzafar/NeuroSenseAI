import streamlit as st
from utils.database import get_history
import pandas as pd
import plotly.express as px

st.title("📊 NeuroSense Dashboard")

history=get_history()

count=len(history)

col1,col2,col3=st.columns(3)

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

if count>0:

    stress=[]

    score=30

    for i in range(count):

        score=min(
        score+8,
        100
        )

        stress.append(score)

    df=pd.DataFrame({

    "Session":
    range(
    1,
    count+1
    ),

    "Stress":
    stress

    })

    fig=px.area(

    df,

    x="Session",

    y="Stress",

    title="Stress Trend Analysis"

    )

    st.plotly_chart(
    fig,
    use_container_width=True
    )