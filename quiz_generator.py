
from crewai import Agent, Task, Crew, Process, LLM

# Connect to local Llama 3.2
llm = LLM(
    model="ollama/llama3.2",
    base_url="http://localhost:11434",
    temperature=0.2
)


def generate_quiz(document_text, number_of_questions=5):

    quiz_agent = Agent(
        role="AI Quiz Generator",
        goal="Create accurate MCQ questions from study material.",
        backstory=(
            "You are an academic quiz creator. "
            "You create useful exam-oriented MCQs "
            "based only on the given study material."
        ),
        llm=llm,
        verbose=True
    )

    task = Task(
        description=f"""
        Read the following study material carefully.

        Generate exactly {number_of_questions} multiple-choice questions.

        Rules:
        1. Use only the provided study material.
        2. Each question must have four options (A, B, C, D).
        3. Provide only one correct answer per question.
        4. Clearly mention the correct answer.
        5. Give a short explanation.
        6. Use simple English.
        7. Avoid repeating questions.

        Follow this format:

        Q1. Question

        A) Option 1
        B) Option 2
        C) Option 3
        D) Option 4

        Correct Answer: B

        Explanation: Short explanation.

        Study Material:
        {document_text}
        """,
        expected_output=(
            "Exactly the requested number of MCQs, "
            "with four options, correct answers and explanations."
        ),
        agent=quiz_agent
    )

    crew = Crew(
        agents=[quiz_agent],
        tasks=[task],
        process=Process.sequential,
        verbose=True
    )

    result = crew.kickoff()

    return str(result)
