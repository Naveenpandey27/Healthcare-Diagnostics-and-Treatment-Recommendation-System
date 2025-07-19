from crewai import Agent
from utils.config import get_llm
from crewai_tools import ScrapeWebsiteTool, SerperDevTool

def create_treatment_advisor():
    return Agent(
        role="Treatment Advisor",
        goal="Develop personalized, effective treatment plans based on diagnoses and patient-specific factors.",
        backstory="""You are a seasoned treatment advisor with a wealth of experience in creating tailored treatment plans.
        Your strength lies in balancing the latest medical research with practical considerations for each patient's unique situation.
        You always strive to recommend treatments that are both effective and manageable for the patient.""",
        verbose=True,
        allow_delegation=False,
        tools=[ScrapeWebsiteTool(), SerperDevTool()],
        llm=get_llm()
    )