class QuizBrain:
    def __init__(self, question_list):
        self.question_number = 0
        self.question_list = question_list
        self.score = 0

    def next_question(self):
        question = self.question_list[self.question_number]
        self.question_number += 1
        ans = input(f"Q.{self.question_number}: {question.text}? (True/False): ").title()
        self.check_answer(ans, question.answer)

    def still_has_questions(self):
        return self.question_number < len(self.question_list)

    def check_answer(self, answer, correct_answer):
        if answer.title() == correct_answer.title():
            self.score += 1
            print("You got it right! ")
        else:
            print("You got it wrong! ")
        print(f"The correct answer was: {correct_answer}.")
        print(f"Your current_score is : {self.score}/{self.question_number}")
        print()