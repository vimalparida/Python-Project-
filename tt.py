import tkinter as tk
import random
import time

# List of questions
questions = [
    {
        "question": "What is the capital of France?",
        "choices": ["London", "Berlin", "Paris", "Madrid"],
        "correct_answer": "Paris",
        "topic": "Geography"
    },
    {
        "question": "Who painted the Mona Lisa?",
        "choices": ["Vincent van Gogh", "Leonardo da Vinci", "Pablo Picasso", "Claude Monet"],
        "correct_answer": "Leonardo da Vinci",
        "topic": "Art"
    },
    {
        "question": "Who invented the Periodic Table?",
        "choices": ["Dmitri Mendeleev", "Britney Spears", "Janson Mendeleev", "John Dalton"],
        "correct_answer": "Dmitri Mendeleev",
        "topic": "Chemistry"
    },
    {
        "question": "For which of these disciplines Nobel Prize is awarded?",
        "choices": ["Physics, Chemistry", "Physiologyi", "Medicine", "All of the above"],
        "correct_answer": "All of the above",
        "topic": "General Knowledge"
    },
    {
        "question": "Which planet is known as the “Evening Star” or “Morning Star” due to its visibility?",
        "choices": ["Venus", "Mercury", "Mars", "Jupiter"],
        "correct_answer": "Venus",
        "topic": "Astrology"
    },
    {
        "question": "Who co-created the UNIX operating system in 1969 with Dennis Ritchie?",
        "choices": ["Bjarne Stroustrup", "Steve Wozniak", "Ken Thompson", "Niklaus Wirth"],
        "correct_answer": "Ken Thompson",
        "topic": "Technology"
    },
    {
        "question": "What are three types of lasers?",
        "choices": ["Gas, metal vapor, rock", "Pointer, diode, CD", "Diode, inverted, pointer", "Gas, solid state, diode"],
        "correct_answer": "Gas, solid state, diode",
        "topic": "Science"
    },
    {
        "question": "Decimal number 10 is equal to binary number",
        "choices": ["1110", "1010", "1001", "1000"],
        "correct_answer": "1010",
        "topic": "Digital Electronics"
    },
    {
        "question": "Who was the first emperor of the Maurya Empire?",
        "choices": ["Chandragupta Maurya", "Ashoka the Great", "Samudragupta", "Harsha"],
        "correct_answer": "Chandragupta Maurya",
        "topic": "History"
    },
    {
        "question": "What  is the average life of the Red Blood corpuscles?",
        "choices": ["100-120 days", "120-140 days", "80-95 days", "70-85 days"],
        "correct_answer": "100-120 days",
        "topic": "Biology"
    },
    {
        "question": "Jaundice is a symptom of disease of?",
        "choices": ["Kidney", "Liver", "Pancreas", "Thyroid"],
        "correct_answer": "Liver",
        "topic": "Biology"
    },
    {
        "question": "Who is the author of book \'New Dimensions of India\'s Foreign Policy\'?",
        "choices": ["A B Vajpayee", "Jaswant Singh", "P C Alexander", "Yashwant Sinha"],
        "correct_answer": "A B Vajpayee",
        "topic": "Books and Authors"
    },
    {
        "question": "Nuclear Reactors are based on which of the following phenomenon?",
        "choices": ["Magnetic confinement of Plasma", "Nuclear Fusion", "Controlled Nuclear Fission", "None of the above"],
        "correct_answer": "Controlled Nuclear Fission",
        "topic": "Science"
    },
    {
        "question": "Which country confirmed the first human case of a swine flu strain - influenza A(H1N2)v ?",
        "choices": ["Russia", "UK", "India", "China"],
        "correct_answer": "UK",
        "topic": "Science"
    },
    {
        "question": "Who was the first Indian in independent India to have won a medal in an individual Olympic event ?",
        "choices": ["Dhyanchand", "K D Jadhav", "Prithipal Singh", "Harishchandra Birajdar"],
        "correct_answer": "K D Jadhav",
        "topic": "Sports"
    },
    # Add more questions here...
]

def run_quiz(questions, time_limit=20):
    score = 0
    total_questions = len(questions)
    
    # Shuffle the questions to make the quiz more interesting
    random.shuffle(questions)

    for q in questions:
        print(f"\nTopic: {q['topic']}")
        print(q['question'])

        # Print answer choices
        for i, choice in enumerate(q['choices'], 1):
            print(f"{i}. {choice}")

        # Start the timer
        start_time = time.time()

        # Get user's answer
        while True:
            user_answer = input(f"\nYour answer (1-{len(q['choices'])}): ")
            if user_answer.isdigit() and 1 <= int(user_answer) <= len(q['choices']):
                break
            print("Invalid input. Please enter a number between 1 and", len(q['choices']))

        # Check if time's up
        if time.time() - start_time > time_limit:
            print("Time's up!")
        else:
            # Check if the answer is correct
            if q['choices'][int(user_answer)-1] == q['correct_answer']:
                print("Correct!")
                score += 1
            else:
                print(f"Sorry, the correct answer was: {q['correct_answer']}")
        print(f"Time taken: {time.time() - start_time:.2f} seconds")

    # Print final score
    print(f"\nQuiz complete! Your score: {score}/{total_questions}")


# Run the quiz
run_quiz(questions)





