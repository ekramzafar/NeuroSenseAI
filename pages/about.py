import streamlit as st

st.title("ℹ️ About NeuroSense AI")

st.markdown("---")

st.header("What is NeuroSense AI?")

st.write("""

NeuroSense AI is a human-centered stress insight assistant powered by Gemma.

The goal of NeuroSense AI is not to create a medical diagnosis system.

Instead, the project aims to:

• Understand conversational tone

• Identify emotional patterns

• Estimate stress indicators

• Generate supportive recommendations

• Encourage privacy-focused AI experiences

""")

st.markdown("---")

st.header("Problem Statement")

st.write("""

Students and professionals frequently experience:

• examination stress

• project deadlines

• mental exhaustion

• emotional pressure

Traditional chat systems usually generate generic responses and often fail to understand emotional context.

Example:

User:

"I have exams tomorrow and I feel overwhelmed"

Typical response:

"Stay positive"

NeuroSense AI attempts to provide more meaningful contextual understanding.

""")

st.markdown("---")

st.header("Why Gemma?")

st.write("""

Gemma was selected because:

✅ Strong contextual understanding

✅ Human-like reasoning capability

✅ Flexible deployment possibilities

✅ Efficient model family

✅ Potential for privacy-focused experiences

Rather than relying only on keyword matching, Gemma enables more meaningful emotional insight generation.

""")

st.markdown("---")

st.header("System Architecture")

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

st.header("Future Improvements")

st.write("""

Potential future improvements:

• Voice emotion analysis

• Multilingual support

• Mobile application version

• Wearable integration

• Personalized recommendations

• Long-term emotional trend analysis

""")

st.markdown("---")

st.success(
"Built with ❤️ using Gemma and Streamlit"
)