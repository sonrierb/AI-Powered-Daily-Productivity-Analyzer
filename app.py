import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from processor import ocr_image
from llm_analyzer import analyze_productivity
import numpy as np
import tempfile

st.set_page_config(page_title="AI-Powered Productivity Analyzer", layout="wide")

st.title("🧠 AI-Powered Daily Productivity Analyzer")
st.write("Upload a screenshot or desktop capture — the system will extract text "
         "and analyze your productivity level using an LLM model.")

uploaded_image = st.file_uploader("📤 Upload Screenshot", type=["png", "jpg", "jpeg"])

if uploaded_image is not None:
    with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as tmp:
        tmp.write(uploaded_image.getbuffer())
        tmp_path = tmp.name

    with st.spinner("Extracting text from image..."):
        extracted_text = ocr_image(tmp_path)

    st.subheader("📝 Extracted Text:")
    st.text_area("OCR Output", extracted_text, height=200)

    if st.button("🔍 Analyze Productivity"):
        with st.spinner("Analyzing using LLM..."):
            result = analyze_productivity(extracted_text)

        st.subheader("📊 Productivity Report")
        st.json(result)

        score = result.get("score", 0)

        fig, ax = plt.subplots(figsize=(4, 3))
        ax.barh(["Productivity Score"], [score])
        ax.set_xlim([0, 100])
        ax.set_xlabel("Score (0–100)")
        ax.set_title(result.get("classification", "Unknown"))
        st.pyplot(fig)

        st.markdown(f"### 🧩 Reasoning:\n{result.get('reasoning', '')}")
        st.markdown(f"### 🧾 Summary:\n{result.get('summary', '')}")
