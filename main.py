"""Maths quiz with varying difficulties.

Easy to follow prompts throughout.
The user needs to read what is on the screen and answer the ten maths questions.
Following this the quiz will return a score and feedback.
"""

# Created with Python version 3.14.7

from datetime import datetime as dt
import user_greeting
import questions
import welcome_screen

current_hour = dt.now().hour
question_count = 0
correct_count = 0

# print(welcome_screen)

print("📝 Welcome to the maths quiz! 🧠")

user_name = input("My name is Bamboozle 🤓, what can I call you? ").title()
print(f"\n{user_greeting.greeting_message()} {user_name}. This is a maths quiz for all abilities. I will ask you ten questions, the difficulty is up to you!")

while True:
    difficulty_level = input(f"\n{user_name}, what level of difficulty would you like? \nFor easy enter 1 \nFor medium enter 2 \nFor hard enter 3 \n")
    if difficulty_level in ("1", "2", "3"):
        break
    print("❗Unexpected answer, please try again.")

try:
    if difficulty_level == "1":
        while question_count <10:
            try:
                if questions.easy_questions():
                    correct_count += 1
                question_count += 1
            except ValueError:
                print("❗Unexpected answer, try again\n")
        
    elif difficulty_level == "2":
        while question_count <10:
            try:
                if questions.medium_questions():
                    correct_count += 1
                question_count += 1
            except ValueError:
                print("❗Unexpected answer, try again\n")

    elif difficulty_level == "3":
        while question_count <10:
            try:
                if questions.hard_questions():
                    correct_count += 1
                question_count += 1
            except ValueError:
                print("❗Unexpected answer, try again\n")
except ValueError:
    print("❗Incorrect value entered\n")
except NameError:
    print("❗Incorrect value entered\n")

percentage_score = correct_count * 10

print(f"You got {correct_count} questions correct")

if percentage_score == 0 and difficulty_level == "1":
    print(f"That is {percentage_score}% Maybe this isn't the test for you {user_name} 😔")
elif percentage_score == 0:
    print(f"That is {percentage_score}% have another go at an easier level 🤔")
elif percentage_score <= 25:
    print(f"{percentage_score}% Keep practicing and try again 😵‍💫")
elif percentage_score <= 50:
    print(f"Hmmm {percentage_score}% Definitely room for improvement, keep trying 🥉")
elif percentage_score <= 75:
    print(f"You achieved {percentage_score}% Not bad at all, have another attempt {user_name}, lets see how high you can score 🥈")
elif percentage_score <= 100 and difficulty_level != "3":
    print(f"Wow! {percentage_score}% This is too easy for you {user_name}, jump up to the next level 🥇")
elif percentage_score < 100 and difficulty_level == "3":
    print(f"{percentage_score}% is an amazing score for the hard level. Well done {user_name} - try again for 100% 🥇")
else:
    print(f"{user_name} you have reached genius level! With {percentage_score}% on the hard questions I am super impressed.\nKeep an eye out for our insane level expansion pack, coming soon for only £9.99 🚀")