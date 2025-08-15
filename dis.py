def get_user_symptoms():
    """Asks the user about their symptoms and returns a list of 'yes' answers."""
    symptoms = {
        'fever': False,
        'cough': False,
        'sore_throat': False,
        'headache': False,
        'fatigue': False,
        'body_aches': False,
        'nausea': False,
        'shortness_of_breath': False,
        'rash': False
    }

    print("Please answer 'yes' or 'no' to the following questions about your symptoms.")
    for symptom in symptoms:
        while True:
            response = input(f"Do you have a {symptom.replace('_', ' ')}? (yes/no): ").lower()
            if response in ['yes', 'no']:
                if response == 'yes':
                    symptoms[symptom] = True
                break
            else:
                print("Invalid input. Please enter 'yes' or 'no'.")
    
    return symptoms

def diagnose_condition(symptoms):
    """Diagnoses a possible condition based on the provided symptoms."""
    
    # Rule 1: Common Cold
    if symptoms['cough'] and symptoms['sore_throat'] and symptoms['fatigue'] and not symptoms['fever']:
        return "You might have the common cold. Consider resting and staying hydrated."
    
    # Rule 2: Flu (Influenza)
    if symptoms['fever'] and symptoms['body_aches'] and symptoms['headache'] and symptoms['fatigue'] and symptoms['cough']:
        return "You might have the flu. It's recommended to see a doctor for a proper diagnosis."

    # Rule 3: Allergies
    if symptoms['sore_throat'] and symptoms['fatigue'] and not symptoms['fever'] and not symptoms['body_aches']:
        return "Your symptoms could be due to seasonal allergies."
        
    # Rule 4: General Illness
    if symptoms['fever'] and symptoms['headache'] and symptoms['fatigue']:
        return "Your symptoms are general and could indicate a number of illnesses. A doctor's consultation is advised."
        
    # If no specific condition is matched
    return "Based on your symptoms, a specific condition couldn't be determined. Please consult a healthcare professional."

def main():
    print("Welcome to the simple disease detector program.")
    user_symptoms = get_user_symptoms()
    diagnosis = diagnose_condition(user_symptoms)
    print("\n--- Diagnosis ---")
    print(diagnosis)
    print("------------------")
    print("Remember: This program is for informational purposes only. Always consult a healthcare professional for a real diagnosis.")

if __name__ == "__main__":
    main()
