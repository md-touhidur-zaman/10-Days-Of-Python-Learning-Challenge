class QuizBrain:
    def __init__(self, quizList):
        self.quiz_number = 0
        self.quiz_list = quizList
        self.score = 0

    def is_remaining_question(self):
        return self.quiz_number < len(self.quiz_list)

    def next_question(self): 
        
        current_question = self.quiz_list[self.quiz_number]

        self.quiz_number += 1

        user_answer = input(f"Q.{self.quiz_number} {current_question.text} (True/False): ")
        self.check_answer(user_answer, current_question.answer)

    def check_answer(self, user_answer, correct_answer):
        if user_answer.lower() == correct_answer.lower():
            print("Your Answer is Correct!!")
            self.score += 1
        else:
            print("Your Answer is Wrong!!")

        print(f"The correct answer was {correct_answer}")
        print(f"Your score have now: {self.score}/{self.quiz_number}")
        print("\n")



    