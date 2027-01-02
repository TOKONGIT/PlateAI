
"""
PlateAI - Graphical User Interface

Interactive interface for AI-powered image analysis.
"""

import streamlit as st
from PIL import Image
from vision import load_model, predict_image

st.set_page_config(
    page_title="PlateAI",
    page_icon="🍽️",
    layout="centered"
)

# Cache the model to prevent unnecessary reloading.
@st.cache_resource
def initialize_model():
    return load_model()


st.title("🍽️ PlateAI")
st.caption("AI-powered meal analysis")

model, weights, device = initialize_model()

st.sidebar.header("System Information")
st.sidebar.write(f"Device: {device}")
st.sidebar.write("Model: ResNet-50")

uploaded_file = st.file_uploader(
    "Upload a photograph of your meal",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    st.image(image, caption="Uploaded meal", width=400)

    if st.button("Analyze Meal", type="primary"):

        with st.spinner("Analyzing your meal..."):
            predictions = predict_image(
                image, model, weights, device
            )

        st.success("Analysis complete!")

        st.subheader("AI Predictions")

        for prediction in predictions:

            label = prediction["label"]
            confidence = prediction["confidence"]

            st.write(f"{label.title()}: {confidence * 100:.2f}%")
            st.progress(confidence)
