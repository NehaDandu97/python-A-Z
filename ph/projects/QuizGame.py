from Quize_database import Question_bank
from Quize_database import options

print("**************")

print("Welcome to My Quiz Game!!!")


score=0
def check_answer(user_guess,correct_answer):
    if user_guess==correct_answer:
        return True
    else:
        return False

for question_num in range(len(Question_bank)):
    print("***********************")
    print(Question_bank[question_num]["text"])
    for i in options[question_num]:
        print(i)

    guess=input("Enter your answer(A/B/C/D): ").upper()
    is_correct=check_answer(guess,Question_bank[question_num]["answer"])
    if is_correct:
        print("Correct Answer")
        score+=1
    else:
        print("Wrong Answer")
        print(f"The Correct answer is {Question_bank[question_num]['answer']}")
    print(f"Your current score is {score}/{question_num+1}")
print(f"Your have given {score} correct answer")
print(f"Your Score is {(score/len(Question_bank))*100}%")