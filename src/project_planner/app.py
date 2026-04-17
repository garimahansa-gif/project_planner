import asyncio

import streamlit as st
from crewai.flow.flow import Flow, listen, router, start, and_, or_

from project_planner.crews.architecture_crew.architecture_crew import ArchitectureCrew
from project_planner.crews.estimation_crew.estimation_crew import EstimationCrew
from project_planner.crews.research_crew.research_crew import ResearchCrew
from project_planner.crews.review_crew.review_crew import ReviewCrew
from project_planner.main import ProjectState


class ProjectPlanningAppFlow(Flow[ProjectState]):
    def __init__(self, project_description: str, include_research: bool):
        super().__init__(memory=False, tracing=False)
        self.project_description = project_description
        self.include_research = include_research

    @start()
    def decide_research(self):
        self.state.project_description = self.project_description
        self.state.include_research = self.include_research
        return "research" if self.include_research else "no_research"

    @router(decide_research)
    def route_based_on_decision(self):
        if self.state.include_research:
            return "research_needed"
        return "research_skipped"

    @listen("research_needed")
    def run_research(self):
        crew = ResearchCrew()
        result = crew.kickoff({"project": self.state.project_description})
        self.state.research_result = result
        return result

    @listen("research_skipped")
    def skip_research(self):
        placeholder = "No research was performed (decision made to skip)."
        self.state.research_result = placeholder
        return placeholder

    @listen(decide_research)
    def run_architecture(self):
        crew = ArchitectureCrew()
        result = crew.kickoff({"project": self.state.project_description})
        self.state.architecture_result = result
        return result

    @listen(decide_research)
    def run_estimation(self):
        crew = EstimationCrew()
        result = crew.kickoff({"project": self.state.project_description})
        self.state.estimation_result = result
        return result

    @listen(or_(run_research, skip_research))
    def gather_research_result(self, research_output):
        return research_output

    @listen(and_(gather_research_result, run_architecture, run_estimation))
    def final_review(self):
        crew = ReviewCrew()
        result = crew.kickoff(
            {
                "project": self.state.project_description,
                "research": self.state.research_result,
                "architecture": self.state.architecture_result,
                "estimation": self.state.estimation_result,
            }
        )
        self.state.final_plan = result
        return result


def run_async(coro):
    try:
        loop = asyncio.get_event_loop()
    except RuntimeError:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)

    if loop.is_running():
        new_loop = asyncio.new_event_loop()
        return new_loop.run_until_complete(coro)

    return loop.run_until_complete(coro)


def main():
    st.set_page_config(page_title="Project Planner", page_icon="📋", layout="wide")

    st.title("Project Planner Workflow")
    st.write(
        "Enter a project prompt and run the full CrewAI planning workflow. "
        "The app will display the research, architecture, estimation, and final planning outputs."
    )

    with st.form("project_prompt_form"):
        prompt = st.text_area(
            "Project prompt",
            value="Build a cloud-native e-commerce platform",
            help="Describe the project you want the planning workflow to execute against.",
            height=150,
        )
        include_research = st.checkbox(
            "Include research step",
            value=True,
            help="Enable or disable the research crew in the workflow.",
        )
        submit = st.form_submit_button("Run workflow")

    if submit:
        if not prompt.strip():
            st.warning("Please enter a project prompt before running the workflow.")
            return

        with st.spinner("Executing the project planning workflow..."):
            try:
                workflow = ProjectPlanningAppFlow(prompt, include_research)
                result = run_async(workflow.kickoff_async())
            except Exception as exc:
                st.error(f"Workflow failed: {exc}")
                return

        st.success("Workflow completed successfully.")

        st.subheader("Workflow inputs")
        st.markdown(f"**Project prompt:** {prompt}")
        st.markdown(f"**Include research:** {include_research}")

        st.subheader("Workflow results")
        if include_research:
            with st.expander("Research output", expanded=False):
                st.markdown(workflow.state.research_result)
        else:
            st.info("Research step was skipped.")

        with st.expander("Architecture output", expanded=False):
            st.markdown(workflow.state.architecture_result)

        with st.expander("Estimation output", expanded=False):
            st.markdown(workflow.state.estimation_result)

        with st.expander("Final plan", expanded=True):
            st.markdown(workflow.state.final_plan)

        st.subheader("Raw final output")
        st.markdown(workflow.state.final_plan)

        st.write("---")
        st.write(
            "Note: This app runs your existing project workflow and uses the same crew definitions from `src/project_planner/main.py`."
        )


if __name__ == "__main__":
    main()
