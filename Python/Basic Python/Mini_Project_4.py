def run_quiz():
    questions = [
        {
            "question": "What is the capital of France?",
            "options": ["A) Berlin", "B) Madrid", "C) Paris", "D) Rome"],
            "answer": "C) Paris"
        },
        {
            "question": "What is 2 + 2?",
            "options": ["A) 3", "B) 4", "C) 5", "D) 6"],
            "answer": "B) 4"
        },
        {
            "question": "What is the largest ocean on Earth?",
            "options": ["A) Atlantic Ocean", "B) Indian Ocean", "C) Arctic Ocean", "D) Pacific Ocean"],
            "answer": "D) Pacific Ocean"
        },
        {
            "question": "Who wrote 'Romeo and Juliet'?",
            "options": ["A) Charles Dickens", "B) William Shakespeare", "C) Mark Twain", "D) Jane Austen"],
            "answer": "B) William Shakespeare"
        },
        {
            "question": "What is the chemical symbol for water?",
            "options": ["A) O2", "B) H2O", "C) CO2", "D) NaCl"],
            "answer": "B) H2O"
        }
    ]

    score = 0

    for index,q in enumerate(questions):
        print(f"Question {index + 1}:", q["question"])
        for option in q["options"]:
            print(option)
        
        user_answer = input("Please enter the letter of your answer: ")
        if user_answer.strip().upper() == q["answer"][0]:
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! The correct answer was {q['answer'][0]}.\n")
    print(f"You scored {score} out of {len(questions)}.")


run_quiz()