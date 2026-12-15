
import streamlit as st
from document_processor import process_document, split_text
from notes_generator import generate_study_notes

# Page configuration
st.set_page_config(
    page_title="Study Material & Quiz Generator",
    page_icon="📚",
    layout="wide"
)


# Custom CSS
st.markdown("""
<style>

/* Background */
.stApp {
    background-color: #f5f7fb;
}

/* Main dashboard title */
.main-title {
    font-size: 64px;
    font-weight: 700;
    color: #243b64;
}

/* Subtitle */
.subtitle {
    font-size: 48px;
    color: #64748b;
}

/* Normal text */
.stMarkdown p,
.stMarkdown li {
    font-size: 30px !important;
}

/* Headings */
h1 {
    font-size: 48px !important;
}

h2 {
    font-size: 42px !important;
}

h3 {
    font-size: 36px !important;
}

/* Dashboard metric cards */
div[data-testid="stMetric"] {
    background: white;
    padding: 28px;
    border-radius: 14px;
    border: 1px solid #e2e8f0;
}

/* Metric labels */
div[data-testid="stMetric"] [data-testid="stMetricLabel"] * {
    font-size: 32px !important;
    font-weight: 600 !important;
}

/* Metric numbers */
div[data-testid="stMetric"] [data-testid="stMetricValue"] * {
    font-size: 48px !important;
    font-weight: 700 !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #eaf0fa;
}

section[data-testid="stSidebar"] * {
    font-size: 30px !important;
}

/* Buttons */
.stButton button {
    font-size: 30px !important;
    padding: 30px 30px;
}

/* Upload and text area labels */
.stFileUploader label,
.stTextArea label {
    font-size: 30px !important;
}

/* Input fields */
.stTextInput input,
.stTextArea textarea {
    font-size: 30px !important;
}

/* Four feature card descriptions */
div[data-testid="stAlert"] [data-testid="stMarkdownContainer"] p {
    font-size: 30px !important;
    line-height: 1.6 !important;
}

/* Four feature card titles */
div[data-testid="stAlert"] [data-testid="stMarkdownContainer"] strong {
    font-size: 34px !important;
    font-weight: 700 !important;
}


/* Make file uploader text bigger */
div[data-testid="stFileUploader"] label,
div[data-testid="stFileUploader"] section,
div[data-testid="stFileUploader"] button,
div[data-testid="stFileUploader"] small {
    font-size: 22px !important;
}

/* File uploader description */
div[data-testid="stFileUploader"] {
    font-size: 22px !important;
}


/* Increase file uploader text size */
[data-testid="stFileUploader"] * {
    font-size: 22px !important;
}

/* Increase upload button text */
[data-testid="stFileUploader"] button {
    font-size: 22px !important;
    padding: 10px 20px !important;
}

/* Increase uploader label */
[data-testid="stFileUploader"] label {
    font-size: 24px !important;
    font-weight: 600 !important;
}

</style>
""", unsafe_allow_html=True)



# Sidebar
st.sidebar.title("📚 StudyGen AI")
st.sidebar.write("Your Smart Learning Assistant")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Upload Material", "Study Notes", "Quiz"]
)

st.sidebar.divider()
st.sidebar.caption("AI Powered Learning Platform")


# Dashboard
if page == "Dashboard":

    st.markdown(
        '<div class="main-title">Welcome to StudyGen AI 👋</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">Learn smarter with AI-generated study materials and quizzes.</div>',
        unsafe_allow_html=True
    )

    st.divider()

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Documents Uploaded",
            1 if "document_text" in st.session_state else 0
        )

    with col2:
        st.metric(
            "Text Chunks",
            len(st.session_state.get("chunks", []))
        )

    with col3:
        st.metric("Quiz Attempts", 0)

    st.divider()

    st.subheader("🚀 What You Can Do")

    col1, col2 = st.columns(2)

    with col1:
        st.info(
            "📄 **Upload Material**\n\n"
            "Upload PDF, DOCX, PPTX or TXT study materials."
        )

        st.info(
            "📝 **Generate Study Notes**\n\n"
            "Create easy-to-understand notes from your material."
        )

    with col2:
        st.info(
            "❓ **Create Quizzes**\n\n"
            "Practice multiple-choice questions."
        )

        st.info(
            "📊 **Track Progress**\n\n"
            "Review your learning performance."
        )



# Upload Material
elif page == "Upload Material":

    st.title("📄 Upload Study Material")

    uploaded_file = st.file_uploader(
    "Choose your course material",
    type=["pdf", "docx", "pptx", "txt"],
    help="Upload your PDF, DOCX, PPTX or TXT file."
)

    if uploaded_file is not None:

        st.success(f"Selected: {uploaded_file.name}")

        if st.button("Extract Content", type="primary"):

            with st.spinner("Processing document..."):

                try:
                    extracted_text = process_document(uploaded_file)

                    if extracted_text.strip():

                        chunks = split_text(extracted_text)

                        st.session_state["document_text"] = extracted_text
                        st.session_state["document_name"] = uploaded_file.name
                        st.session_state["chunks"] = chunks

                        st.success("Document processed successfully!")

                    else:
                        st.warning(
                            "No readable text found in this document."
                        )

                except Exception as e:
                    st.error(f"Error processing document: {e}")

    if "document_text" in st.session_state:

        st.divider()
        st.subheader("Extracted Content")

        st.write(
            f"**Document:** {st.session_state['document_name']}"
        )

        st.write(
            f"**Total chunks:** {len(st.session_state['chunks'])}"
        )

        with st.expander("View extracted text"):

            st.markdown("""
            <style>
            div[data-testid="stTextArea"] textarea {
                font-size: 22px !important;
                line-height: 1.6 !important;
            }
            </style>
            """, unsafe_allow_html=True)

            st.text_area(
                "Document Content",
                value=st.session_state["document_text"],
                height=400,
                key="extracted_text_display"
            )

        st.download_button(
            "Download Extracted Text",
            st.session_state["document_text"],
            file_name="extracted_content.txt"
        )
# Study Notes
elif page == "Study Notes":

    st.title("📝 AI Study Notes Generator")

    if "document_text" in st.session_state:

        st.success("Your study material is ready.")

        st.write(
            "**Uploaded Document:**",
            st.session_state["document_name"]
        )

        if st.button("✨ Generate AI Study Notes", type="primary"):

            with st.spinner("AI is generating your study notes..."):

                try:
                    notes = generate_study_notes(
                        st.session_state["document_text"]
                    )

                    st.session_state["generated_notes"] = notes

                    st.success("Study notes generated successfully!")

                except Exception as e:
                    st.error(f"Error generating notes: {e}")

        if "generated_notes" in st.session_state:

            st.divider()
            st.subheader("📚 Generated Study Notes")

            st.markdown(st.session_state["generated_notes"])

            st.download_button(
                "📥 Download Study Notes",
                data=st.session_state["generated_notes"],
                file_name="study_notes.md",
                mime="text/markdown"
            )

    else:
        st.warning("Please upload study material first.")

# Quiz
elif page == "Quiz":

    st.title("❓ Quiz Generator")

    if "document_text" in st.session_state:

        st.success(
            "Your study material is ready for quiz generation."
        )

        st.info(
            "AI-based quiz generation will be added "
            "in the next development step."
        )

    else:
        st.warning("Please upload study material first.")
