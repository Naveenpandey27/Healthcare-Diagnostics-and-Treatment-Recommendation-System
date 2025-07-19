from crewai import Task

def create_treatment_task(agent):
    return Task(
        description="""
        1. Review the diagnosis provided by the Medical Diagnostician
        2. Analyze the patient's current symptoms: {symptoms}
        3. Consider the patient's medical history: {medical_history}
        4. Develop a personalized treatment plan addressing:
           a) Immediate symptom relief
           b) Long-term management of diagnosed condition(s)
           c) Preventive measures to avoid complications
        5. For each recommended treatment:
           a) Explain the purpose and expected benefits
           b) Discuss potential side effects and how to manage them
           c) Provide dosage information (if applicable)
        6. Suggest lifestyle modifications to support recovery and overall health
        7. Outline a follow-up care plan, including:
           a) Recommended check-ups
           b) Milestones for assessing treatment effectiveness
        8. Address potential drug interactions or contraindications based on the patient's history
        9. Provide patient education resources related to the diagnosis and treatment
        """,
        expected_output="""A detailed, personalized treatment plan including:
        - Specific treatments with explanations
        - Medication recommendations (if applicable)
        - Lifestyle modification suggestions
        - Follow-up care schedule
        - Patient education resources""",
        agent=agent
    )