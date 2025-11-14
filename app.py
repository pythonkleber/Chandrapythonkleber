import streamlit as st
from chandra import ChandraOCR

st.title("Chandra OCR – Web App")
uploaded_file = st.file_uploader("Upload an image or PDF", type=["jpg", "jpeg", "png", "pdf"])

if uploaded_file:
    with st.spinner("Loading..."):
        ocr = ChandraOCR()
        result = ocr(uploaded_file)
        st.subheader("Extracted Text")
        st.write(result["text"])
