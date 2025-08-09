def run_quiz(questions):
    score = 0
    for q in questions:
        print("\n"+q["question"])
        for option in q["options"]:
            print(option)
        answer=input("Enter your answer (A/B/C/D):").strip().upper()
        if answer == q["answer"]:
            print("correct!")
            score+=1
        else:
            print(f"❌ Wrong! The correct answer is {q['answer']}")
    print(f"\nYour final score:{score}/{len(questions)}")
quiz_questions=[
    {
        "question":"1.What is the Capital of France?",
        "options":["A.Paris","B.London","C.Berlin","D.Madrid"],
        "answer":"A"
    },
    {
        "question":"2.Which language is known as the language of the web?",
        "options":["A.Python","B.Javascript","C.C++","D.Java"],
        "answer":"B"
    },
    {
        "question":"3.What is 5+7?",
        "options":["A.10","B.11","C.12","D.13"],
        "answer":"C"
    }
]
run_quiz(quiz_questions)