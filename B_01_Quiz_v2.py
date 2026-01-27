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
    print('''

**** Instructions ****

To begin, choose the number of questions you would like to answer  or <enter> for 
infinite mode.

Your goal is to answer as many maths questions correctly as possible.

Good luck

    ''')


# Check that users have entered a valid
# option based on a list
def int_check(question):

    while True:
        error = "Please enter an integer that is 1 or more"

        to_check = input(question)

        # Check for infinite mode
        if to_check == "":
            return "infinite"

        try:
            response = int(to_check)

            # Checks that the number is more than/equal to 1
            if response < 1:
                print(error)

            else:
                return response

        except ValueError:
            print(error)


# Main routine
# Initialise game variables
mode = "regular"
questions_asked = 0

# am_list = ["addition", "multiplication", "xxx"]
print()
print(" ❓❓❓ Welcome to Manic Maths Quiz ❓❓❓")
print()

# Ask user if they want to see the instructions and display
want_instructions = string_checker("Do you want to read the instructions?")

# Checks users enter yes (y) or no (n)
if want_instructions == "yes":
    instruction()

# Ask user for number of questions/infinite mode
num_questions = int_check("Number of questions? Press <enter> for infinite mode: ")

if num_questions == "infinite":
    mode = "infinite"
    num_rounds = 5

# Game loop starts here
while questions_asked < num_questions:

    # Question headings (based on mode)
    if mode == "infinite":
        questions_heading = f"\n ❓❓ Question {questions_asked + 1} (Infinite Mode) ❓❓ "
    else:
        questions_heading = f"\n ❓❓ Question {questions_asked + 1} of {num_questions} ❓❓"

    print(questions_heading)
    print()

    # Allow users to choose two numbers
    first_num = int_check("First number? ")
    second_num = int_check("Second number? ")

    questions_asked += 1

    # Calculate addition sum
    answer = first_num + second_num
    # Display output
    print(f"{first_num} + {second_num} = {answer}")
    print()
