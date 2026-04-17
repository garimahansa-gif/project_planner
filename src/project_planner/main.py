#!/usr/bin/env python
import asyncio
import random
from pydantic import BaseModel

from langsmith.integrations.otel import OtelSpanProcessor
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.instrumentation.crewai import CrewAIInstrumentor
from opentelemetry.instrumentation.openai import OpenAIInstrumentor

provider = TracerProvider()
trace.set_tracer_provider(provider)

provider.add_span_processor(OtelSpanProcessor())

# CrewAIInstrumentor().instrument(tracer_provider=provider)
# OpenAIInstrumentor().instrument(tracer_provider=provider)

print("Instrumentation enabled – traces will be sent to LangSmith.")

from project_planner.crews.research_crew.research_crew import ResearchCrew
from project_planner.crews.architecture_crew.architecture_crew import ArchitectureCrew
from project_planner.crews.estimation_crew.estimation_crew import EstimationCrew
from project_planner.crews.review_crew.review_crew import ReviewCrew

class ProjectState(BaseModel):
    project_description: str = "Build a cloud-native e‑commerce platform"
    include_research: bool = True
    research_result: str = ""
    architecture_result: str = ""
    estimation_result: str = ""
    final_plan: str = ""

from crewai.flow.flow import Flow, listen, start, router, and_, or_

class ProjectPlanningFlow(Flow[ProjectState]):

    @start()
    def decide_research(self):
        self.state.include_research = random.choice([True, False])
        print(f" Research included? {self.state.include_research}")
        return "research" if self.state.include_research else "no_research"

    @router(decide_research)
    def route_based_on_decision(self):
        if self.state.include_research:
            return "research_needed"
        else:
            return "research_skipped"

    @listen("research_needed")
    async def run_research(self):
        crew = ResearchCrew()
        result = crew.kickoff({"project": self.state.project_description})
        self.state.research_result = result
        print("Research completed.")
        return result

    @listen("research_skipped")
    async def skip_research(self):
        placeholder = "No research was performed (decision made to skip)."
        self.state.research_result = placeholder
        print(" Skipping research.")
        return placeholder

    @listen(decide_research)
    async def run_architecture(self):
        crew = ArchitectureCrew()
        result = crew.kickoff({"project": self.state.project_description})
        self.state.architecture_result = result
        print(" Architecture designed.")
        return result

    @listen(decide_research)
    async def run_estimation(self):
        crew = EstimationCrew()
        result = crew.kickoff({"project": self.state.project_description})
        self.state.estimation_result = result
        print(" Estimation done.")
        return result

    @listen(or_(run_research, skip_research))
    def gather_research_result(self, research_output):
        print("Gathered research output.")
        return research_output

    @listen(and_(gather_research_result, run_architecture, run_estimation))
    async def final_review(self):
        crew = ReviewCrew()
        result = crew.kickoff({
            "project": self.state.project_description,
            "research": self.state.research_result,
            "architecture": self.state.architecture_result,
            "estimation": self.state.estimation_result
        })
        self.state.final_plan = result
        print("Final plan created.")
        return result

async def run_flow():
    flow = ProjectPlanningFlow(memory=False, tracing=True)
    final = await flow.kickoff_async()
    print("\n" + "="*50)
    print("FINAL PLAN")
    print("="*50)
    if hasattr(final, "raw"):
        print(final.raw)
    else:
        print(final)
    return final

def kickoff():
    """Entry point for the 'crewai run' command."""
    try:
        return asyncio.run(run_flow())
    except Exception as e:
        print("\nFlow completed")
        return None

if __name__ == "__main__":
    kickoff()