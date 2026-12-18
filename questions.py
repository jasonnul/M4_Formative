"""Questions module for Maths quiz.

Called by main.py to create and ask maths questions at a user selected difficulty level.
Provides printed feedback for each question and returns a Boolean for scoring purposes.

Contains three functions for easy, medium or hard questions.
"""

import random as rd

correct_count = 0

def easy_questions():
    """Ask one addition question and generate a response based on the users input.
    
    Select two random integers from 1 to 10, prompt the user to input an answer to a printed sum,
    and output the result and the correct answer.
    
    Return a Boolean value of True if the user is correct and False otherwise.

    Raises a ValueError if the user does not input an integer.
    """

    num_a = rd.randint(1, 10)
    num_b = rd.randint(1, 10)

    easy_answer = num_a + num_b
    easy_guess = int(input(f"What is {num_a} + {num_b}? "))

    if easy_guess == easy_answer:
        print(f"✅ Correct! {num_a} + {num_b} is {easy_answer}\n")
        return True
    else:
        print(f"❌️ Wrong! {num_a} + {num_b} equals {easy_answer}\n")
        return False


def medium_questions():
    """Ask one addition or subtraction question and generate a response based on the users input.
    
    Select two random integers from 1 to 20, prompt the user to input an answer to a printed sum,
    and output the result and the correct answer.
    
    Return a Boolean value of True if the user is correct and False otherwise.

    Raises a ValueError if the user does not input an integer.
    """
    
        
    num_a = rd.randint(1, 20)
    num_b = rd.randint(1, 20)
    operator = rd.choice(["+", "-"])

    if operator == "+":
        medium_answer = num_a + num_b
    else:
        medium_answer = num_a - num_b

    if medium_answer < num_a:
        medium_guess = int(input(f"What is {num_a} - {num_b}? "))
    else:    
        medium_guess = int(input(f"What is {num_a} + {num_b}? "))
    
    if medium_guess == medium_answer:
        print(f"✅ Correct! {num_a} {operator} {num_b} is {medium_answer}\n")
        return True
    else:
        print(f"❌️ Wrong! {num_a} {operator} {num_b} equals {medium_answer}\n")
        return False

def hard_questions():
    """Ask one maths question and generate a response based on the users input.
    
    Select two random integers from 1 to 1000, prompt the user to input an answer to a printed sum,
    and output the result and the correct answer. 
    
    Floor division is used to avoid the need for decimal places.
    Division sums will always place the largest number divided by the smallest.
    
    Return a Boolean value of True if the user is correct and False otherwise.

    Raises a ValueError if the user does not input an integer.
    """

    num_a = rd.randint(1, 1000)
    num_b = rd.randint(1, 1000)
    operator = rd.choice(["+", "-", "//", "*"])

    if operator == "+":
        hard_answer = num_a + num_b
    elif operator == "-":
        hard_answer = num_a - num_b
    elif operator == "*":
        hard_answer = num_a * num_b
    else:
        try:
            hard_answer = num_a // num_b
        except ValueError:
            hard_answer = num_b // num_a

    if operator == "-":
        hard_guess = int(input(f"What is {num_a} - {num_b}? "))
    elif operator == "+":    
        hard_guess = int(input(f"What is {num_a} + {num_b}? "))
    elif operator == "*":
        hard_guess = int(input(f"What is {num_a} * {num_b}? "))
    elif operator == "//" and num_a > num_b:
        hard_guess = int(input(f"What is {num_a} / {num_b} (rounded down to the nearest whole number)? "))
    else:
        hard_guess = int(input(f"What is {num_b} / {num_a} (rounded down to the nearest whole number? "))
    
    if operator == "//" and num_a < num_b and hard_guess == hard_answer:
        print(f"✅ Correct! {num_b} / {num_a} is {hard_answer}\n")
        return True
    elif operator == "//" and num_a < num_b and hard_guess != hard_answer:
        print(f"❌️ Wrong! {num_b} / {num_a} equals {hard_answer}\n")
        return False
    elif hard_guess == hard_answer:
        print(f"✅ Correct! {num_a} {operator} {num_b} is {hard_answer}\n")
        return True
    else:
        print(f"❌️ Wrong! {num_a} {operator} {num_b} equals {hard_answer}\n")
        return False