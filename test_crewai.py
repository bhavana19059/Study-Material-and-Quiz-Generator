
from crewai import Agent, Task, Crew, Process, LLM

# Connect CrewAI to local Ollama model
llm = LLM(
    model="ollama/llama3.2",
    base_url="http://localhost:11434",
    temperature=0.2
)

# Create an AI agent
agent = Agent(
    role="Study Assistant",
    goal="Explain study topics in simple English",
    backstory="You are a helpful academic study assistant.",
    llm=llm,
    verbose=True
)

# Give the agent a task
task = Task(
    description="Explain what Artificial Intelligence is in 3 simple sentences.",
    expected_output="A simple explanation in 3 sentences.",
    agent=agent
)

# Run CrewAI
crew = Crew(
    agents=[agent],
    tasks=[task],
    process=Process.sequential,
    verbose=True
)

result = crew.kickoff()

print("\nGenerated Answer:")
print(result)
