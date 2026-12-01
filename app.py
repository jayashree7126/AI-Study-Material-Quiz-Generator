import streamlit as st

st.set_page_config(
    page_title="AI Study Material and Quiz Generator",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI Study Material and Quiz Generator")

st.write(
    "Upload your study materials to generate "
    "study notes and multiple-choice questions."
)

st.sidebar.header("Project Menu")

menu = st.sidebar.selectbox(
    "Choose an option",
    ["Home", "Study Notes", "Quiz Generator", "Teacher Approval"]
)

if menu == "Home":
    st.subheader("Welcome!")
    st.info("Upload your PDF study material to get started.")

    uploaded_file = st.file_uploader(
        "Upload your study material",
        type=["pdf"]
    )

    if uploaded_file:
        st.success("PDF uploaded successfully!")

elif menu == "Study Notes":
    st.subheader("Study Notes")
    st.write("Your generated study notes will appear here.")

elif menu == "Quiz Generator":
    st.subheader("Quiz Generator")
    st.write("Your generated MCQ questions will appear here.")

elif menu == "Teacher Approval":
    st.subheader("Teacher Approval")
    st.write("Teacher approval will be managed here.")
