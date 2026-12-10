# AI-Based Study Material and Quiz Generator

### 1. Use Case
A smart application that helps students generate study notes and multiple-choice questions (MCQs) from uploaded PDF study materials.

### 2. Business Problem
Students spend considerable time reading lengthy study materials and preparing notes and practice questions manually. Teachers also need to review learning materials before students use them.

### 3. Objective
- Generate study notes from PDF documents.
- Create MCQs based on uploaded content.
- Evaluate students' answers and calculate scores.
- Allow teachers to review and approve generated materials.

### 4. Proposed Orchestration and Workflow
1. Student uploads a PDF through the Streamlit interface.
2. The application extracts text from the PDF.
3. The extracted content is processed to generate study notes.
4. MCQs are generated from the study material.
5. The student attempts the quiz and receives a score.
6. The teacher reviews the generated material and approves it.

**Proposed Agentic AI Enhancement:** CrewAI can manage specialised agents, LangGraph can coordinate the workflow, and A2A can support communication between agents. RAG and n8n can be explored for document retrieval and workflow automation.

### 5. Technology Used

**Currently Implemented:**
- Python – Application development.
- Streamlit – User interface.
- PyPDF – PDF text extraction.
- GitHub – Version control and project hosting.

**Proposed Technologies:**
- CrewAI – Agent creation and task management.
- LangGraph – Workflow orchestration.
- A2A Protocol – Agent-to-agent communication.
- RAG – Document-based information retrieval.
- n8n – Workflow automation.

### 6. Test Cases and Expected Outcome

| Test Case | Expected Outcome |
|---|---|
| Upload a valid PDF | Text is extracted successfully |
| Generate study notes | Study notes are displayed |
| Generate quiz | MCQs are generated |
| Submit quiz answers | Score is calculated |
| Teacher approval | Approval confirmation is displayed |

### 7. Conclusion
The AI-Based Study Material and Quiz Generator simplifies learning by helping students prepare study notes and practice questions from PDF documents. It also provides quiz evaluation and a teacher approval feature. Future Agentic AI integration can improve automation and coordination.

### 8. Documents
**GitHub Repository:**  
https://github.com/jayashree7126/AI-Study-Material-Quiz-Generator
