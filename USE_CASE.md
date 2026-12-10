# AI-Based Study Material and Quiz Generator

### 1. Use Case
An Agentic AI-based application that helps students generate study notes and multiple-choice questions (MCQs) from uploaded PDF study materials.

### 2. Business Problem
Students spend considerable time reading lengthy study materials and preparing notes and practice questions manually. Teachers also need to review learning materials before students use them.

### 3. Objective
- Generate short and useful study notes from PDF documents.
- Automatically create MCQs based on the uploaded content.
- Evaluate students' answers and calculate their scores.
- Allow teachers to review and approve the generated materials.

### 4. Proposed Orchestration and Workflow
1. Student uploads a PDF through the Streamlit interface.
2. The Content Analyst Agent extracts and analyses the document.
3. The Quiz Creator Agent generates study notes and MCQs.
4. The Accuracy Reviewer Agent checks the generated content.
5. The student attempts the quiz and receives a score.
6. The teacher reviews and approves the generated material.
7. The approved result can be saved and shared through email.

**Orchestration:** LangGraph manages the workflow and agent coordination. A2A enables communication with a separate specialist agent, while n8n handles automation and notifications.

### 5. Technology Used
- Python
- CrewAI – Agent creation and task management
- LangGraph – Workflow orchestration
- A2A Protocol – Agent-to-agent communication
- RAG – Document-based information retrieval
- Streamlit – User interface
- n8n – Workflow automation
- GitHub – Version control and project hosting

### 6. Test Cases and Expected Outcome

| Test Case | Expected Outcome |
|---|---|
| Upload a valid PDF | Text is extracted successfully |
| Generate study notes | Notes are created from the document |
| Generate quiz | MCQs are generated |
| Submit quiz answers | Score is calculated correctly |
| Teacher approval | Approval confirmation is displayed |

### 7. Conclusion
The proposed system aims to simplify student learning by automating study-note preparation and quiz generation. It also introduces agent coordination and teacher review to support a more organised learning process.

### 8. Documents
**GitHub Repository:**  
https://github.com/jayashree7126/AI-Study-Material-Quiz-Generator
