from crewai import Agent, Crew, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.llm import LLM

@CrewBase
class ResearchCrew:
    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    def __init__(self):
        self.llm = LLM(model="claude-sonnet-4-5", max_tokens=2000)

    @agent
    def researcher(self) -> Agent:
        return Agent(
            config=self.agents_config["researcher"],
            llm=self.llm,
            verbose=True,
        )

    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config["research_task"],
            agent=self.researcher(),
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=[self.researcher()],
            tasks=[self.research_task()],
            verbose=False,
        )

    def kickoff(self, inputs: dict) -> str:
        result = self.crew().kickoff(inputs=inputs)
        return result.raw