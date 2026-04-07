import streamlit as st
from core.loop import run_pipeline

st.title("🧠 Autonomous AI Research Scientist")

query = st.text_input("Enter research question:")

if st.button("Run"):
    result = run_pipeline(query)

    st.subheader("💡Sources")
    st.write(result["sources"])

    st.subheader("🧠 Reasoning Process")
    for step, text, latency in result["log"]:
        st.markdown("f### {step} (⏱{latency}s)")
        st.write(text)

    st.subheader("📊 scores")
    st.write(result["scores"])