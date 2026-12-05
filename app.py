
import streamlit as st
from document_processor import process_document, split_text

st.set_page_config(
    page_title="Study Material and Quiz Generator",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Study Material and Quiz Generator")

st.write(
    "Upload your course material to generate "
    "study notes and quizzes using AI."
)

st.divider()

st.subheader("Upload Course Material")

uploaded_file = st.file_uploader(
    "Choose your study material",
    type=["pdf", "docx", "pptx", "txt"]
)

if uploaded_file is not None:

    st.success(f"Uploaded: {uploaded_file.name}")

    if st.button("Extract Content"):

        with st.spinner("Extracting document content..."):

            extracted_text = process_document(uploaded_file)

            if extracted_text.strip():

                st.session_state["document_text"] = extracted_text
                st.session_state["document_name"] = uploaded_file.name

                chunks = split_text(extracted_text)

                st.session_state["chunks"] = chunks

                st.success("Content extracted and divided into chunks!")

            else:
                st.warning("No readable text found in this document.")

if "document_text" in st.session_state:

    st.divider()

    st.subheader("Extracted Document Content")

    st.text_area(
        "Document Text",
        value=st.session_state["document_text"],
        height=250
    )

    st.subheader("Text Chunking Results")

    chunks = st.session_state["chunks"]

    st.write(f"**Total chunks created:** {len(chunks)}")

    for i, chunk in enumerate(chunks, start=1):

        with st.expander(f"Chunk {i}"):

            st.write(chunk)

    st.download_button(
        "Download Extracted Text",
        data=st.session_state["document_text"],
        file_name="extracted_content.txt",
        mime="text/plain"
    )
