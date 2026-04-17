from crewai import Agent, Crew, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.llm import LLM

@CrewBase
class ArchitectureCrew:
    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    def __init__(self):
        self.llm = LLM(model="claude-sonnet-4-5", max_tokens=2000)

    @agent
    def architect(self) -> Agent:
        return Agent(
            config=self.agents_config["architect"],
            llm=self.llm,
            verbose=True,
        )

    @task
    def architecture_task(self) -> Task:
        return Task(
            config=self.tasks_config["architecture_task"],
            agent=self.architect(),
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=[self.architect()],
            tasks=[self.architecture_task()],
            verbose=False,
        )

    def kickoff(self, inputs: dict) -> str:
        result = self.crew().kickoff(inputs=inputs)
        return result.raw