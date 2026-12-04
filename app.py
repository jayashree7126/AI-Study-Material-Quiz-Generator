import streamlit as st
import re
import random
from collections import Counter
from pypdf import PdfReader

# Page configuration
st.set_page_config(
    page_title="AI Study Material and Quiz Generator",
    page_icon="📚",
    layout="wide"
)

st.title("📚 AI Study Material and Quiz Generator")
st.write(
    "Upload your study PDF to generate study notes "
    "and multiple-choice questions."
)

# Initialize session state
if "study_text" not in st.session_state:
    st.session_state.study_text = ""

if "notes" not in st.session_state:
    st.session_state.notes = []

if "questions" not in st.session_state:
    st.session_state.questions = []

# Extract text from PDF
def extract_text(pdf_file):
    reader = PdfReader(pdf_file)
    text = ""

    for page in reader.pages:
        content = page.extract_text()
        if content:
            text += content + "\n"

    return text


# Generate study notes
def generate_notes(text):
    paragraphs = [
        p.strip()
        for p in text.split("\n")
        if len(p.strip()) > 30
    ]

    if not paragraphs:
        return ["No readable paragraphs found in the PDF."]

    return [
        "• " + paragraph
        for paragraph in paragraphs[:30]
    ]


# Generate MCQ questions
def generate_quiz(text, number):
    sentences = re.split(r'(?<=[.!?])\s+', text)

    stop_words = {
        "about", "above", "after", "again", "against",
        "being", "below", "between", "could", "does",
        "during", "every", "first", "from", "further",
        "have", "having", "here", "into", "itself",
        "might", "other", "ours", "same", "should",
        "their", "there", "these", "those", "through",
        "under", "until", "using", "very", "were",
        "which", "while", "where", "would", "your",
        "the", "and", "that", "this", "with", "will",
        "then", "than", "they", "them", "when", "what"
    }

    all_words = re.findall(
        r'\b[A-Za-z][A-Za-z-]{4,}\b', text
    )

    candidates = [
        word for word in all_words
        if word.lower() not in stop_words
    ]

    if len(set(w.lower() for w in candidates)) < 4:
        return []

    frequency = Counter(w.lower() for w in candidates)

    questions = []
    used_answers = set()

    for sentence in sentences:
        if len(questions) >= number:
            break

        words = re.findall(
            r'\b[A-Za-z][A-Za-z-]{4,}\b', sentence
        )

        possible = [
            word for word in words
            if word.lower() not in stop_words
            and word.lower() not in used_answers
        ]

        if not possible:
            continue

        answer = max(
            possible,
            key=lambda word: frequency[word.lower()]
        )

        question_text = re.sub(
            r'\b' + re.escape(answer) + r'\b',
            "____",
            sentence,
            count=1,
            flags=re.IGNORECASE
        )

        distractors = list({
            word for word in candidates
            if word.lower() != answer.lower()
        })

        if len(distractors) < 3:
            continue

        options = random.sample(distractors, 3)
        options.append(answer)
        random.shuffle(options)

        questions.append({
            "question": question_text,
            "options": options,
            "answer": answer
        })

        used_answers.add(answer.lower())

    return questions


# Sidebar menu
menu = st.sidebar.selectbox(
    "Choose an option",
    [
        "Home",
        "Study Notes",
        "Quiz Generator",
        "Teacher Approval"
    ]
)


# HOME PAGE
if menu == "Home":

    st.header("🏠 Welcome!")

    st.info("Upload your PDF study material to get started.")

    uploaded_file = st.file_uploader(
        "Upload your study material",
        type=["pdf"]
    )

    if uploaded_file is not None:

        if st.button("Upload PDF"):

            try:
                extracted_text = extract_text(uploaded_file)

                if extracted_text.strip():
                    st.session_state.study_text = extracted_text
                    st.session_state.notes = []
                    st.session_state.questions = []

                    st.success("PDF uploaded successfully!")

                    st.write(
                        "Extracted characters:",
                        len(extracted_text)
                    )

                    st.info(
                        "Now select Study Notes or Quiz Generator "
                        "from the sidebar."
                    )

                else:
                    st.error(
                        "No readable text found. "
                        "Please upload a text-based PDF."
                    )

            except Exception as error:
                st.error(f"PDF upload error: {error}")


# STUDY NOTES PAGE
elif menu == "Study Notes":

    st.header("📖 Study Notes Generator")

    if not st.session_state.study_text:

        st.warning("Please upload a PDF in the Home section first.")

    else:

        if st.button("Generate Study Notes"):

            st.session_state.notes = generate_notes(
                st.session_state.study_text
            )

        if st.session_state.notes:

            st.subheader("Generated Study Notes")

            for note in st.session_state.notes:
                st.write(note)

            st.download_button(
                label="Download Study Notes",
                data="\n\n".join(st.session_state.notes),
                file_name="study_notes.txt",
                mime="text/plain"
            )


# QUIZ GENERATOR PAGE
elif menu == "Quiz Generator":

    st.header("📝 MCQ Quiz Generator")

    if not st.session_state.study_text:

        st.warning("Please upload a PDF in the Home section first.")

    else:

        number = st.slider(
            "Select number of questions",
            min_value=5,
            max_value=20,
            value=10
        )

        if st.button("Generate Quiz"):

            st.session_state.questions = generate_quiz(
                st.session_state.study_text,
                number
            )

        if st.session_state.questions:

            st.subheader("Answer the following questions")

            with st.form("quiz_form"):

                for i, question in enumerate(
                    st.session_state.questions
                ):

                    st.write(
                        f"*Q{i+1}. {question['question']}*"
                    )

                    st.radio(
                        "Select your answer",
                        question["options"],
                        key=f"answer_{i}",
                        index=None
                    )

                submitted = st.form_submit_button(
                    "Submit Answers"
                )

            if submitted:

                score = 0

                st.subheader("📊 Quiz Results")

                for i, question in enumerate(
                    st.session_state.questions
                ):

                    selected = st.session_state.get(
                        f"answer_{i}"
                    )

                    if selected == question["answer"]:

                        score += 1
                        st.success(f"Question {i+1}: Correct!")

                    else:

                        st.error(
                            f"Question {i+1}: "
                            f"Correct answer: {question['answer']}"
                        )

                st.success(
                    f"Your final score is {score}/"
                    f"{len(st.session_state.questions)}"
                )

        elif st.session_state.questions == []:
            st.info(
                "Click Generate Quiz to create questions."
            )


# TEACHER APPROVAL PAGE
elif menu == "Teacher Approval":

    st.header("👩‍🏫 Teacher Approval")

    st.write(
        "Teachers can review the generated study notes "
        "and quiz questions."
    )

    if not st.session_state.study_text:

        st.warning("Upload a PDF first.")

    else:

        st.success("Study material is available.")

        st.write(
            "Generated notes:",
            len(st.session_state.notes)
        )

        st.write(
            "Generated questions:",
            len(st.session_state.questions)
        )

        if st.session_state.notes:

            with st.expander("View Study Notes"):
                for note in st.session_state.notes:
                    st.write(note)

        if st.session_state.questions:

            with st.expander("View Quiz Questions"):
                for i, question in enumerate(
                    st.session_state.questions
                ):
                    st.write(
                        f"Q{i+1}. {question['question']}"
                    )
                    st.write(
                        "Correct answer:",
                        question["answer"]
                    )

        approved = st.checkbox(
            "I have reviewed and approve this material."
        )

        if st.button("Submit Approval"):

            if approved:
                st.success("Material approved successfully!")

            else:
                st.warning(
                    "Please select the approval checkbox."
                )
