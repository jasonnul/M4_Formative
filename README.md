# IFSCP M4_Formative - Maths Quiz 🧠

## User Documentation 📰
This is a ten question maths quiz with user selected difficulty levels ranging from easy to hard.

![Image showing the introduction screen of the quiz game. Simple text saying Maths Quiz](images/splash_screenshot.png)

### How to use the app ⌨️
1. Run the app (see [Technical Documentation](https://github.com/jasonnul/M4_Formative/edit/main/README.md#technical-documentation-%EF%B8%8F) for more info).
2. Wait for the title screen to disappear.
3. In the terminal follow the on-screen prompts.
4. First you can select your user name, which will be used to refer to you throughout the program.
5. Next you will be asked to select a difficulty level. 1 = Easy; 2 = Medium; 3 = Hard.
    - Easy Questions are simple addition questions with numbers ranging between 1 and 10.
    - Medium Questions are slightly trickier addition and subtraction questions, with numbers ranging from 1-20.
    - Hard Questions are much more difficult. With numbers ranging from 1 - 1000 these questions could be anything from addition, to subtraction, to multiplication and division.
>[!IMPORTANT]
>Division questions **DO NOT** use any decimal places. All answers should be rounded **down** to the nearest whole number.
5. Once you have selected your difficulty you will be asked ten (10) questions. Answer each question as they come up using **numbers only (0-9)**. Answering with text will throw up an error and you will be set a new question.
6. Once you have completed your ten questions you will receive your score and a message based on how well you did.

#

## Technical Documentation 🖥️
Built and tested using Python 3.14.7 and Visual Studio Code v1.151.0.  
All efforts have been taken to align with PEP 257 for DocString conventions, and the prescriptive Pythonic naming conventions.

### Minimum recommended requirements ⌨️
- Python 3.9 or newer (tested on Python 3.14.7).
- A physical or on-screen keyboard to allow text input.
  
>[!NOTE]
>A terminal that supports UTF-8/emoji is desirable for correct formatting of messages, but not essential.

### How to run the app 🏃
1. Install Python version 3.9 or newer from [python.org](https://www.python.org/downloads/) based on your OS.
2. Download the repository from GitHub.
    - To download the zip [CLICK HERE](https://github.com/jasonnul/M4_Formative/archive/refs/heads/main.zip)
    - To clone using the web URL [CLICK HERE](https://github.com/jasonnul/M4_Formative.git)
3. Open and run main.py in your chosen terminal.

### Code Structure 🌳
This is a procedural, imperative Python program.
This program contains the script **_main.py_** and three modules; **_questions.py_**, **_user_greeting.py_** and **_welcome_screen.py_**.

#### main.py
This is the actionable program that calls on imported functions and modules, and defines variables .
The functions, modules and variables are as referenced in the below table:

| Type | Name | Description |
| --- | --- | --- |
| Module | user_greeting.py | Module used to return a greeting based on the hour of the day |
| Module | questions.py | Module used to print questions based on the difficulty level selected |
| Module | welcome_screen.py | Module used to build a welcome screen to be displayed before the game starts |
| Variable | question_count | Keeps count of the number of questions asked |
| Variable | correct_count | Keeps count of the number of correct responses (BOOL = True) |
| Variable | user_name | Stores the user name - the .title function capitalises the initial character |
| Variable | difficulty_level | Restricted difficulty choice using a tuple ("1", "2", "3") and a while loop |
| Variable | percentage_score | Integer calculated by correct_count * 10 |

>[!IMPORTANT]
>As this game allows the user to type free text there is the possibility of returning ValueError and NameError. This has been resolved by restricting users with a while True: loop, that calls on a user to select from a tuple for difficulty choice.
>There are also try: and except: segments that deal with erroneous inputs.

#### questions.py
This is the most important module for the program. It is where the numbers are generated for the questions, where the questions are set for the user and contains messages printed to the screen to show if the answer was correct or not.
Modules, functions and variables contained in the questions module are shown below:

| Type | Name | Description |
| --- | --- | --- |
| Module | random | Imported as rd, this is a Python installed module and is used to assign random integers to num_a and num_b |
| num_a | Variable | This stores a random integer assigned by randint, randint endpoints are based on the difficulty of the question |
| num_b | Variable | This stores a random integer assigned by randint, randint endpoints are based on the difficulty of the question |
| Function | easy_questions() | Creates an easy question using randint(1, 10) to assign a random integer to variables num_a and num_b and returns a response to the user and a Boolean used for counting answers |
| Variable | easy_answer | Stores a variable (integer) calculated by summing num_a and num_b |
| Variable | easy_guess | Stores a variable (integer) input by the user |
| Function | medium_questions() | Creates a medium question using randint(1, 20) to assign a random integer to variables num_a and num_b and returns a response to the user and a Boolean used for counting answers |
| Variable | medium_answer | Stores a variable (integer) calculated by summing num_a and num_b or subtracting num_b from num_a|
| Variable | medium_guess | Stores a variable (integer) input by the user |
| Function | hard_questions() | Creates a hard question using randint(1, 1000) to assign a random integer to variables num_a and num_b and returns a response to the user and a Boolean used for counting answers |
| Variable | hard_answer | Stores a variable (integer) calculated by summing, multiplying, subtracting or floor division of num_a and num_b |
| Variable | hard_guess | Stores a variable (integer) input by the user |

>[!IMPORTANT]
>This module has the ability to return ValueError due to the user input and calculations permitted. These have been resolved by try: and except: segments, and by forcing the program to only divide the larger number by the smaller for floor division by checking num_a < num_b and returning the correct sum based on the result

#### user_greeting.py
A simple module used solely to calculate the time of day by the hour and return a short greeting message based on the hour integer.
Modules, functions and variables contained in the questions module are shown below:

| Type | Name | Description |
| --- | --- | --- |
| Module | datetime.datetime | imported as dt This is used to return the local hour integer |
| Variable | user_hour | Variable used to store the current hour in local time as an integer |
| Function | greeting_message() | Compares user_hour against integers to assign a message based on whether the local time is morning (<12), afternoon (<17) or night (else) |

#### welcome_screen.py
A module built with turtle to create a game introduction screen.
Modules, functions and variables contained in the questions module are shown below:

| Type | Name | Description |
| --- | --- | --- |
| Module | turtle | imported as tn this module is a graphics module used for drawing |

>[!NOTE]
>All other functions in welcome.screen.py are normal Python turtle functions available in the [Python Library](https://docs.python.org/3/library/turtle.html)

>[!WARNING]
>This app has not undergone UAT.
>Please report any bugs to [sykes.jas@nulondon.ac.uk](mailto:sykes.jas@nulondon.ac.uk?subject=M4%20Formative%20Bugs)
