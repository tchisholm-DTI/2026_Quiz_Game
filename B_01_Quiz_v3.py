import random


# Check that users have entered a valid
# option based on a list
def string_checker(question, valid_ans=("yes", "no")):
    """ Checks for valid answers yes/no or a/m, otherwise returns an error asking for the correct response."""

    error = f"Please enter a valid option from the following list: {valid_ans}"

    while True:

        # Get user response and make sure it's lowercase
        user_response = input(question).lower()

        for item in valid_ans:
            # Check if the user response is a word in the list
            if item == user_response:
                return item

            # Check of the user response is the same as
            # the first letter of an item in the list
            elif user_response == item[0]:
                return item

        # Print error if user does not enter something that is valid
        print(error)
        print()


def instruction():
    """ Gives the instructions for the program"""
    print('''

**** Instructions ****

To begin, choose the number of questions you would like to answer  or <enter> for 
infinite mode.

Your goal is to answer as many maths questions correctly as possible.

Good luck

    ''')


# Check that users have entered a valid
# option based on a list
def int_check(question, allow_string="no"):
    """ Checks for valid answers for an integer that is 1 or more """

    while True:
        error = "Please enter an integer that is 1 or more"

        to_check = input(question)

        # Check for infinite mode
        if allow_string == "yes" and to_check == "":
            return "infinite"
        elif allow_string == "yes" and to_check == "xxx":
            return "xxx"
        else:
            pass

        try:
            response = int(to_check)

            # Checks that the number is more than/equal to 1
            if response < 1:
                print(error)

            else:
                return response

        except ValueError:
            print(error)


# Compares the user's answer with the correct answer for the question
def maths_compare(user, comp):
    """ Compares the user's answer with the correct answer"""
    if user == comp:
        answer = "correct"
    else:
        answer = "incorrect"
    return answer


# Main routine
# Initialise game variables
mode = "regular"
questions_asked = 0
user_score = 0

am_list = ["a", "m", "xxx"]
print()
print(" ❓❓❓ Welcome to Manic Maths Mayhem ❓❓❓")
print()

# Ask user if they want to see the instructions and display
want_instructions = string_checker("Do you want to read the instructions?")

# Checks users enter yes (y) or no (n)
if want_instructions == "yes":
    instruction()

# Ask user for number of questions/infinite mode
num_questions = int_check("Number of questions? Press <enter> for infinite mode: ", "")

if num_questions == "":
    mode = "infinite"
    num_questions = 10

# Game loop starts here

while questions_asked < num_questions:

    # Question headings (based on mode)
    if mode == "infinite":
        questions_heading = f"\n ❓❓ Question {questions_asked + 1} (Infinite Mode) ❓❓ "
    else:
        questions_heading = f"\n ❓❓ Question {questions_asked + 1} of {num_questions} ❓❓"

    # Get user choice
    operator_choice = string_checker("Choose either addition(a) or multiplication (m) or xxx to end the quiz: ", am_list)
    print("You chose", operator_choice)

    print(questions_heading)
    print()

    # Generate two random numbers
    num_one = random.randint(1, 2)
    num_two = random.randint(1, 2)

    # Check if user wants to end
    if operator_choice == "xxx":
        break
    elif operator_choice == "a":

        print(f"{num_one} + {num_two} ")
        right_answer = num_one + num_two

    else:
        print(f"{num_one} * {num_two}")
        right_answer = num_one * num_two

    # Ask the user to enter their answer
    user_answer = int_check("Enter your answer", "xxx")

    # Compare the user answer with the right answer
    if user_answer == right_answer:
        print("Your answer is correct")
        # Add a point to the score
        # user_score +=
        # print(f"Your now have {user_score} points")

    else:
        print("Your answer is incorrect")

    questions_asked += 1

print()
print("Thanks for playing. ")
