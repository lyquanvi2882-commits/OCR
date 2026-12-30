import streamlit as st
from PIL import Image


def recognize(image, text_type):
    """Return a fake result until the real OCR is ready."""
    return f"(fake result) {text_type}, image size {image.size}"


st.title("Vietnamese OCR")
uploaded_file = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png"])
text_type = st.radio("Text type", ["Printed", "Handwritten"])

if uploaded_file is not None:
    image = Image.open(uploaded_file).convert("RGB")
    st.image(image)
    if st.button("Recognize"):
        st.text_area("Result", recognize(image, text_type), height=150)