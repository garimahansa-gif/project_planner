from crewai import Agent, Crew, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.llm import LLM

@CrewBase
class EstimationCrew:
    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    def __init__(self):
        self.llm = LLM(model="claude-sonnet-4-5", max_tokens=2000)

    @agent
    def estimator(self) -> Agent:
        return Agent(
            config=self.agents_config["estimator"],
            llm=self.llm,
            verbose=True,
        )

    @task
    def estimation_task(self) -> Task:
        return Task(
            config=self.tasks_config["estimation_task"],
            agent=self.estimator(),
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=[self.estimator()],
            tasks=[self.estimation_task()],
            verbose=False,
        )

    def kickoff(self, inputs: dict) -> str:
        result = self.crew().kickoff(inputs=inputs)
        return result.raw