import random

import pathlib
try:
    import tomllib
except ModuleNotFoundError:
    import tomli as tomllib

from string import ascii_lowercase

QUESTIONS_PATH= pathlib.Path(__file__).parent / "questions.toml"
QUESTIONS= tomllib.loads(QUESTIONS_PATH.read_text())

max_num_q_per_quiz=5
num_correct=0

def prepare_questions(questions,num_questions):
    num_questions= min(max_num_q_per_quiz,len(QUESTIONS.items()))
    return random.sample(list(QUESTIONS.items()),k=num_questions)

def get_answer(question,alternatives):
    print(f"{question}")
    labelled_alternatives=dict(zip(ascii_lowercase,alternatives))

    for label,alternative in labelled_alternatives.items():
        print(f"    {label} {alternative}")
    while (answer_label:=input("\nSelect Answer: ")) not in labelled_alternatives:
        print("Please enter from given options")
    
    return labelled_alternatives[answer_label]

def ask_question(question, alternatives):
    correct_answer = alternatives[0]
    ordered_alternatives = random.sample(alternatives, k=len(alternatives))

    answer = get_answer(question, ordered_alternatives)
    if answer == correct_answer:
        print("Correct!")
        return 1
    else:
        print(f"The answer is {correct_answer!r}, not {answer!r}")
        return 0

def run_quiz():
    questions= prepare_questions(
        QUESTIONS,num_questions=max_num_q_per_quiz
    )
    num_correct=0
    for num, (question,alternatives) in enumerate(questions, start=1):
        print(f"\nQuestion {num}: ")
        num_correct+= ask_question(question,alternatives)

    print(f"You got {num_correct!r} right out of {num!r} questions")
if __name__=="__main__":
    run_quiz()