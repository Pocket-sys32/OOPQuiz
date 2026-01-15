class QuizBrain:
    def __init__(self, question_list):
        self.question_number = 0
        self.question_list = question_list
        self.score = 0

    def next_question(self):
        selection = self.question_list[self.question_number]
        self.question_number += 1
        user_answer = input(f"{self.question_number}: {selection.text}, True  or False?")
        self.check_answer(user_answer, selection.answer)

    def still_has_questions(self):
        if self.question_number < (len(self.question_list)):
            return True
        else:
            return False

    def check_answer(self, user_input, correct_answer):
        if user_input.lower() == correct_answer.lower():
            print("You got it right!")
            self.score += 1
        else:
            print("You got it wrong!")
        print(f"Your current score is: {self.score}/{self.question_number}")
        print(f"The correct answer was {correct_answer}!")
        print("\n")