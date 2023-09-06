from data import question_data
from question_model import Question
from quiz_brain import QuizBrain

question_bank = []

for q in question_data:
    question_bank.append(Question(q["text"], q["answer"]))

Quiz = QuizBrain(question_bank)
Quiz.next_question()

while Quiz.still_has_questions():
    Quiz.next_question()

print("You have completed the quiz")
print(f"Your final score was: {Quiz.score}/{Quiz.question_number}")
