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
def int_check(question, low=None, exit_code="xxx"):
    """ Checks for valid answers for an integer """

    if low is None:
        error = "Please enter an integer"
    else:
        error = f"Please enter an integer that is more than {low}"

    while True:
        response = input(question)

        # Checks that the number is more than/equal to 1
        if response == exit_code:
            return response

        try:
            response = int(response)
            if low is None:
                return response

            elif response > low:
                return response

            else:
                print(error)

        except ValueError:
            print(error)


# Main routine
# Initialise game variables
mode = "regular"
questions_asked = 0
correct_questions = 0
incorrect_questions = 0

end_game = "no"
user_score = 0
feedback = ""

# points = []
question_history = []
all_questions = []

operator_list = ("➕", "✖️", "➗", "➖", "xxx")
print()
print(" ❓❓❓ Welcome to Manic Maths Mayhem ❓❓❓")
print()

# Ask user if they want to see the instructions and display
want_instructions = string_checker("Do you want to read the instructions?")

# Checks users enter yes (y) or no (n)
if want_instructions == "yes":
    instruction()

# Ask user for number of questions/infinite mode
num_questions = int_check("How many questions do you want to answer? ", 0, "")
if num_questions == "":
    print("You chose infinite")

if num_questions == "":
    mode = "infinite"
    num_questions = 10

# Get game parameters
# Ask user if they want to customise the number range
default_params = string_checker("Do you want to use the default game parameters? ")
if default_params == "yes":
    low_num = 0
    high_num = 10

# Allow users to choose the high/low number
else:
    low_num = int_check("Low number? ")
    print(f"Low: {low_num} ")
    high_num = int_check("High number? ", low=low_num)

# Game loop starts here

while questions_asked < num_questions:

    # Question headings (based on mode)
    if mode == "infinite":
        questions_heading = f"\n ❓❓ Question {questions_asked + 1} (Infinite Mode) ❓❓ "
    else:
        questions_heading = f"\n ❓❓ Question {questions_asked + 1} of {num_questions} ❓❓"

    print(questions_heading)
    print()

    # Questions start here
    # Set score to zero
    score = 0

    # Generate two random numbers between set numbers and a random operator from a list of the four operators
    # excluding the ext code
    num_one = random.randint(1, 10)
    num_two = random.randint(1, 10)
    operator_emoji = random.choice(operator_list[:-1])

    # Use emojis for the questions. Assign the operation to that emoji so that the question can be calculated.
    if operator_emoji == "➖":
        operator = "-"

    elif operator_emoji == "➕":
        operator = "+"

    elif operator_emoji == "✖️":
        operator = "*"

    else:
        operator = "/"

    # Assign operators to the questions
    if operator == "+":
        answer = num_one + num_two
    elif operator == "-":
        answer = num_one - num_two
    elif operator == "*":
        answer = num_one * num_two

    # Assign division question so that the answer is
    # always a whole number
    else:
        # Decide on the answer first by generating a random number
        answer = random.randint(1, 12)
        # Generate a second number
        num_two = random.randint(1, 12)
        # Create the question using num_one as the dividend
        # and the answer as the divisor
        num_one = answer * num_two

    # Print the question
    questions = f"{num_one} {operator_emoji} {num_two}"
    print(questions)

    # Ask the user to enter their answer
    user_answer = int_check("Enter your answer")

    # Check if user wants to end
    if user_answer == "xxx":
        # Set end_game to yes so that the outer loop can be broken
        end_game = "yes"
        break

    # Get the answer to the question
    expression = f"{num_one} {operator} {num_two}"
    # result = eval(expression)
    result = answer

    # Compare the user answer with the right answer
    if user_answer == result:
        right_wrong = "Correct"
        feedback = f"{questions} 🟰 {result}. ✅ "
        # Add a point to the score
        correct_questions += 1
    else:
        right_wrong = "Incorrect"
        feedback = f"{questions} 🟰 {user_answer}. ❌ The correct answer is {result}."
        incorrect_questions += 1

    # Print feedback to user
    print(right_wrong)

    questions_asked += 1

    # End of questions

    # If user has entered exit code - end game
    if end_game == "yes":
        break

    # Add question result to history
    history_feedback = f"Question {questions_asked}: {feedback}"

    question_history.append(history_feedback)

    # If users are in infinite mode, increase number of questions
    if mode == "infinite":
        num_questions += 1

# Program loop ends here

# Check users have played at least one round
# before calculating statistics

if questions_asked > 0:
    # Game history/statistics area

    # Calculate statistics
    correct_questions = questions_asked - incorrect_questions
    incorrect_questions = questions_asked - correct_questions

    # Output Game Statistics
    print()
    print("📊📊📊 Game Statistics 📊📊📊")
    print(f"👍Correct Answers: {correct_questions} \t | "
          f"😢Incorrect Answers: {incorrect_questions} \t ")

    # Ask user if they want to see their game history and output it if requested
    see_history = string_checker("\nDo you want to see your quiz history? ")
    if see_history == "yes":
        for item in question_history:
            print(item)

    print()
    print("Thanks for playing. ")

else:
    print("🐔🐔🐔 Oops - You chickened out! 🐔🐔🐔")
