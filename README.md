# 📚 StudyGen AI – Study Material & Quiz Generator

## 📌 About the Project

StudyGen AI is an AI-powered web application designed to help students prepare for exams more easily. It generates study notes and multiple-choice questions (MCQs) from uploaded study materials.

Users can upload documents in PDF, DOCX, PPTX, and TXT formats. The application extracts the text and uses Agentic AI to analyze the content, generate structured study notes, and create quiz questions.

The project integrates CrewAI and Ollama with the Llama 3.2 model to provide an AI-powered learning experience.

## ✨ Features

- **Document Upload:** Upload study materials in PDF, DOCX, PPTX, and TXT formats.
- **Text Extraction:** Extracts text from uploaded documents.
- **AI Study Notes:** Generates organized and easy-to-understand study notes.
- **AI Quiz Generation:** Creates multiple-choice questions from study materials.
- **Interactive Quiz:** Allows students to attempt generated quizzes.
- **Score Calculation:** Displays quiz results and scores.
- **Agentic AI Integration:** Uses CrewAI to coordinate specialized AI agents.
- **Local AI Model:** Uses Ollama to run Llama 3.2 locally.

## 🏗️ System Architecture

The following diagram represents the overall workflow of StudyGen AI.

```mermaid
flowchart TD
    A[User Uploads Document] --> B[Streamlit Application]
    B --> C[Document Processor]
    C --> D[Text Extraction and Chunking]
    D --> E[CrewAI Agentic AI]

    E --> F[Document Analyzer Agent]
    E --> G[Study Notes Generator Agent]
    E --> H[Quiz Generator Agent]

    F --> I[Ollama - Llama 3.2]
    G --> I
    H --> I

    I --> J[Generated Study Notes]
    I --> K[Generated MCQs]
    K --> L[Interactive Quiz]
    L --> M[Quiz Results and Score]
```

## 🤖 Agentic AI Integration

This project integrates **Agentic AI using CrewAI** to perform different tasks through specialized AI agents.

Instead of using a single AI operation for everything, CrewAI helps organize tasks among different agents.

### AI Agents

**1. Document Analyzer Agent**
- Analyzes extracted document content.
- Identifies important topics and key information.
- Helps understand the study material.

**2. Study Notes Generator Agent**
- Generates structured study notes.
- Organizes important concepts.
- Makes the content easier for students to understand.

**3. Quiz Generator Agent**
- Generates multiple-choice questions (MCQs).
- Creates answer options based on the study material.
- Helps students practice and test their knowledge.

### How Agentic AI Works

1. The user uploads a study document.
2. The document processor extracts text from the uploaded file.
3. The extracted content is passed to the CrewAI workflow.
4. CrewAI coordinates the specialized agents to perform their assigned tasks.
5. Ollama runs the Llama 3.2 model locally to process AI requests.
6. The generated study notes and quiz questions are returned to the application.
7. Students can view the notes and attempt the interactive quiz.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Streamlit | Web application interface |
| CrewAI | Agent orchestration |
| Ollama | Runs the AI model locally |
| Llama 3.2 | Large Language Model (LLM) |
| SQLite | Database management |
| PyPDF | PDF text extraction |
| python-docx | DOCX file processing |
| python-pptx | PPTX file processing |

## 🧠 What is Agentic AI?

Agentic AI refers to AI systems that use agents to perform specific tasks with a certain level of autonomy.

In this project, CrewAI is used to coordinate specialized agents. Each agent has a specific responsibility, such as analyzing documents, generating study notes, or creating quiz questions.

## 🐳 Docker Integration

Docker is used to package an application and its required dependencies into a container.

A Dockerfile contains the instructions needed to build the application's Docker image.

This helps maintain a consistent application environment and makes deployment easier.

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/bhavana19059/Study-Material-and-Quiz-Generator.git
```

### 2. Navigate to the Project Folder

```bash
cd Study-Material-and-Quiz-Generator
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Install Ollama and Download the Model

Download Ollama from:

https://ollama.com/

Pull the Llama 3.2 model:

```bash
ollama pull llama3.2
```

Make sure Ollama is running before using the AI features.

### 7. Run the Application

```bash
streamlit run app.py
```

## 🎯 Project Objective

The main objective of StudyGen AI is to simplify students' exam preparation by automatically generating study notes and practice questions from their learning materials.

By combining document processing, Large Language Models, and Agentic AI, the application provides an easier and more interactive way to learn.

## 🚀 Future Enhancements

- Support for additional document formats.
- More personalized learning features.
- Improved AI-generated explanations.
- Additional quiz types and difficulty levels.
- Cloud deployment for wider accessibility.

## 👩‍💻 Project Information

**Project Name:** StudyGen AI – Study Material & Quiz Generator

**Domain:** Artificial Intelligence and Data Science

**Technologies:** Python, Streamlit, CrewAI, Ollama, Llama 3.2, Docker

**GitHub Repository:**  
https://github.com/bhavana19059/Study-Material-and-Quiz-Generator

---

⭐ If you find this project useful, feel free to explore the repository!
