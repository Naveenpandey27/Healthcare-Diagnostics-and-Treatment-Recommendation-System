import streamlit as st
from utils.styling import setup_page_style
from utils.config import load_config
from crew_setup import initialize_crew

def main():
    # Setup app configuration
    setup_page_style()
    load_config()
    
    # Display header
    st.markdown("<h1 style='text-align: center; color: Black;'>SmartMed AI</h1>", unsafe_allow_html=True)
    st.markdown("""
        <p class='big-font'>Welcome to SmartMedAI...</p>
    """, unsafe_allow_html=True)
    
    # Get user input
    patient_info = get_patient_input()
    
    # Process when button clicked
    if st.button("Get Diagnosis and Treatment Plan"):
        if validate_input(patient_info):
            process_request(patient_info)
    
    # Show disclaimer
    show_disclaimer()

def get_patient_input():
    col1, col2 = st.columns(2)
    patient_info = {}
    
    with col1:
        st.subheader("Patient Information")
        patient_info['gender'] = st.selectbox('Select Gender', ('Male', 'Female', 'Other'))
        patient_info['age'] = st.number_input('Enter Age', min_value=0, max_value=120, value=25)
    
    with col2:
        st.subheader("Medical Details")
        patient_info['symptoms'] = st.text_area('Enter Symptoms', placeholder='e.g., fever, cough, headache')
        patient_info['medical_history'] = st.text_area('Enter Medical History', placeholder='e.g., diabetes, hypertension')
    
    return patient_info

def validate_input(patient_info):
    if not patient_info['symptoms'] or not patient_info['medical_history']:
        st.warning("Please enter both symptoms and medical history before proceeding.")
        return False
    return True

def process_request(patient_info):
    with st.spinner('Generating recommendations... This may take a few minutes.'):
        crew = initialize_crew()
        result = crew.kickoff(inputs={
            "symptoms": patient_info['symptoms'],
            "medical_history": patient_info['medical_history']
        })
        
        st.subheader("AI-Generated Diagnosis and Treatment Plan")
        st.markdown(f"<div class='big-font'>{result}</div>", unsafe_allow_html=True)

def show_disclaimer():
    st.markdown("""
        <div style='background-color: #ffcccc; padding: 10px; border-radius: 5px;'>
            <p class='big-font'><strong>Disclaimer:</strong> This AI-generated diagnosis...</p>
        </div>
    """, unsafe_allow_html=True)

if __name__ == "__main__":
    main()