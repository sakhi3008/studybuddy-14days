# Experiment 1
from studybuddy.llm import get_llm

llm = get_llm(temperature=0.3)

question = "Explain overfitting in Machine Learning in 3 sentences."

personas = {
    "Patient Teacher": "You are a patient teacher who explains concepts in simple language.",

    "Strict Examiner": "You are a strict examiner who expects precise and technically accurate answers.",

    "Cricket Friend": "You are a friendly tutor who explains every concept using cricket examples."
}

for role, system_message in personas.items():

    response = llm.invoke([
        ("system", system_message),
        ("human", question)
    ])

    print(f"\n{'=' * 50}")
    print(f"ROLE: {role}")
    print("=" * 50)
    print(response.content)

#Experiment 2
print("\n===== TEMPERATURE COMPARISON =====")

system_message = "You are a friendly Machine Learning teacher."

question = "Explain overfitting in Machine Learning using an analogy."

for temp in [0, 1]:

    llm = get_llm(temperature=temp)

    response = llm.invoke([
        ("system", system_message),
        ("human", question)
    ])

    print(f"\nTemperature: {temp}")
    print("-" * 50)
    print(response.content)