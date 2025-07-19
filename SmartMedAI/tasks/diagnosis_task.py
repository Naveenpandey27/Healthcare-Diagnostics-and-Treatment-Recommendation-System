from crewai import Task

def create_diagnosis_task(agent):
    return Task(
        description="""
        1. Carefully analyze the patient's reported symptoms: {symptoms}
        2. Review the patient's medical history in detail: {medical_history}
        3. Consider potential interactions between symptoms and pre-existing conditions
        4. Develop a list of possible diagnoses, ranked by likelihood
        5. For each potential diagnosis, provide:
        a) Key symptoms supporting this diagnosis
        b) Any contradicting factors
        c) Recommended follow-up tests or examinations to confirm or rule out the diagnosis
        6. Summarize your findings in a clear, concise manner
        7. If multiple conditions could be present, discuss possible comorbidities
        8. Highlight any red flags or urgent concerns that require immediate attention
        """,
        expected_output="""A comprehensive preliminary diagnosis report including:
        - Ranked list of potential conditions
        - Supporting evidence for each diagnosis
        - Recommended follow-up actions
        - Summary of key findings and any urgent concerns""",
        agent=agent
    )