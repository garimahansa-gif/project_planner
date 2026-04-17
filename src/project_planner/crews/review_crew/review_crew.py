from crewai import Agent, Crew, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.llm import LLM

@CrewBase
class ReviewCrew:
    agents_config = "config/agents.yaml"
    tasks_config = "config/tasks.yaml"

    def __init__(self):
        self.llm = LLM(model="claude-sonnet-4-5", max_tokens=1000)

    @agent
    def planner(self) -> Agent:
        return Agent(
            config=self.agents_config["planner"],
            llm=self.llm,
            verbose=True,
        )

    @task
    def review_task(self) -> Task:
        return Task(
            config=self.tasks_config["review_task"],
            agent=self.planner(),
        )

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents=[self.planner()],
            tasks=[self.review_task()],
            verbose=False,
        )

    def kickoff(self, inputs: dict) -> str:
        result = self.crew().kickoff(inputs=inputs)
        return result.raw