
from crewai import Agent, Task, Crew, Process, LLM

# Connect to local Llama 3.2 model
llm = LLM(
    model="ollama/llama3.2",
    base_url="http://localhost:11434",
    temperature=0.2
)


def generate_notes_for_chunk(text, chunk_number):

    # Create a fresh agent for each section
    notes_agent = Agent(
        role="AI Study Notes Generator",
        goal="Generate clear, accurate and easy-to-understand study notes.",
        backstory=(
            "You are an experienced academic assistant. "
            "You convert study materials into simple notes "
            "that help college students understand and revise topics."
        ),
        llm=llm,
        verbose=True
    )

    task = Task(
        description=f"""
        Read the following study material carefully.

        Generate study notes using ONLY the information
        provided in the material.

        Include:
        1. Topic headings
        2. Simple explanations
        3. Important points in bullet format
        4. Key definitions
        5. Important concepts for exams
        6. A short revision summary

        Use simple English that college students can understand.
        Do not invent facts or add unrelated information.

        Study Material (Part {chunk_number}):
        {text}
        """,
        expected_output=(
            "Well-organized study notes with headings, "
            "simple explanations, important points, definitions "
            "and a revision summary."
        ),
        agent=notes_agent
    )

    crew = Crew(
        agents=[notes_agent],
        tasks=[task],
        process=Process.sequential,
        verbose=True
    )

    result = crew.kickoff()

    return str(result)


def generate_study_notes(document_text):

    if not document_text or not document_text.strip():
        return "No document content available."

    chunk_size = 4000
    overlap = 300

    chunks = []
    start = 0

    while start < len(document_text):

        end = start + chunk_size
        chunk = document_text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= len(document_text):
            break

        start = end - overlap

    generated_notes = []

    for index, chunk in enumerate(chunks, start=1):

        notes = generate_notes_for_chunk(chunk, index)

        generated_notes.append(
            f"# Study Notes - Part {index}\n\n{notes}"
        )

    final_notes = "\n\n".join(generated_notes)

    return final_notes
