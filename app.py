import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv
import PyPDF2

# Load API key
load_dotenv()
genai.configure(api_key=os.getenv("API_KEY"))

# Load Gemini model
model = genai.GenerativeModel("gemini-flash-latest")

st.title("Aniruddha's AI Smart Workplace Assistant")

# Function to read PDF
def read_pdf(file):
    text = ""
    pdf_reader = PyPDF2.PdfReader(file)
    for page in pdf_reader.pages:
        text += page.extract_text()
    return text


# File upload
uploaded_file = st.file_uploader("Upload PDF", type="pdf")

document_text = ""

if uploaded_file:
    document_text = read_pdf(uploaded_file)
    st.success("PDF uploaded successfully")


# User input
user_input = st.text_input("Ask question:")

if st.button("Submit"):

    if document_text:
        prompt = f"""
        Use this document to answer question.

        Document:
        {document_text}

        Question:
        {user_input}
        """
    else:
        prompt = user_input

    # Generate response
    response = model.generate_content(prompt)

    st.write("Assistant's Response:")
    st.write(response.text)