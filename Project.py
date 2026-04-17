# QAPAS - Quiz Assessment & Performance Analytics System

import json

# ------------------ Quiz Data ------------------
quiz = [
    {
        "question": "What is the capital of India?",
        "options": ["A. Mumbai", "B. Delhi", "C. Kolkata", "D. Chennai"],
        "answer": "B"
    },
    {
        "question": "Which language is used for AI?",
        "options": ["A. Python", "B. HTML", "C. CSS", "D. SQL"],
        "answer": "A"
    },
    {
        "question": "2 + 2 = ?",
        "options": ["A. 3", "B. 4", "C. 5", "D. 6"],
        "answer": "B"
    }
]

# ------------------ Function to Conduct Quiz ------------------
def conduct_quiz():
    score = 0
    user_answers = []

    print("\n--- Welcome to QAPAS Quiz ---\n")

    for i, q in enumerate(quiz):
        print(f"Q{i+1}: {q['question']}")
        for opt in q["options"]:
            print(opt)

        answer = input("Enter your answer (A/B/C/D): ").upper()
        user_answers.append(answer)

        if answer == q["answer"]:
            score += 1
        print()

    return score, user_answers

# ------------------ Performance Analysis ------------------
def analyze_performance(score, total):
    percentage = (score / total) * 100

    print("\n--- Result ---")
    print(f"Score: {score}/{total}")
    print(f"Percentage: {percentage:.2f}%")

    if percentage >= 80:
        print("Performance: Excellent")
    elif percentage >= 50:
        print("Performance: Good")
    else:
        print("Performance: Needs Improvement")

# ------------------ Save Results ------------------
def save_results(score, total):
    data = {
        "score": score,
        "total": total,
        "percentage": (score / total) * 100
    }

    with open("results.json", "w") as file:
        json.dump(data, file)

# ------------------ Main Program ------------------
def main():
    score, user_answers = conduct_quiz()
    analyze_performance(score, len(quiz))
    save_results(score, len(quiz))

    print("\nResults saved successfully!")

# Run program
if __name__ == "__main__":
    main()