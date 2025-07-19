from langchain_openai import ChatOpenAI
from crewai_tools import WebsiteSearchTool, ScrapeWebsiteTool, SerperDevTool
from utils.config import get_llm
from crewai import Agent

search_tool = SerperDevTool()
scrape_tool = WebsiteSearchTool()

def create_diagnostician():
    return Agent(
        role="Medical Diagnostician",
        goal="Provide accurate and comprehensive preliminary diagnoses based on patient symptoms and medical history.",
        backstory="""You are an experienced medical diagnostician with extensive knowledge across various medical fields.
        Your expertise lies in analyzing complex symptom patterns and connecting them with potential underlying conditions.
        You have a keen eye for detail and always consider the full context of a patient's health before making a diagnosis.""",
        verbose=True,
        allow_delegation=False,
        tools=[search_tool, scrape_tool],
        llm=get_llm()
        
    )