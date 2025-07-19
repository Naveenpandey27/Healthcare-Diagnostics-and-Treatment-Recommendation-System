from agents.diagnostician import create_diagnostician
from agents.treatment_advisor import create_treatment_advisor
from tasks.diagnosis_task import create_diagnosis_task
from tasks.treatment_task import create_treatment_task
from crewai import Crew


def initialize_crew():
    # Create agents
    diagnostician = create_diagnostician()
    treatment_advisor = create_treatment_advisor()
    
    # Create tasks
    diagnosis_task = create_diagnosis_task(diagnostician)
    treatment_task = create_treatment_task(treatment_advisor)
    
    # Setup crew
    return Crew(
        agents=[diagnostician, treatment_advisor],
        tasks=[diagnosis_task, treatment_task],
        verbose=True
    )