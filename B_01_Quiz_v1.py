# Checks users enter yes (y) or no (n)
def yes_no(question):
    while True:
        response = input(question).lower()

        # Checks user response, question
        # repeats of users don't enter yes/no
        if response == "yes" or response == "y":
            return "yes"
        elif response == "no" or response == "n":
            return "no"
        else:
            print("Please enter yes/no")


def instruction():
    print('''

**** Instructions ****

To begin, choose the number of questions you would like to answer  or <enter> for 
infinite mode.

Your goal is to answer as many maths questions correctly as possible.

Good luck

    ''')


# Check for an integer with optional upper/lower
# limits and an optional exit code for infinite mode
# /quitting the game
def int_check(question, low=None, high=None, exit_code=None):

    # Set up error messages

    # If any integer is allowed ...
    if low is None and high is None:
        error = "Please enter an integer"

    # If the number needs to be more than an
    # integer (i.e. rounds/'high number')
    elif low is not None and high is None:
        error = (f"Please enter an integer that is"
                 f" more than/equal to {low}")

    # If the number needs to be between low and high
    else:
        error = (f"Please enter an integer that is"
                 f" between {low} and {high} (inclusive)")

    while True:
        response = input(question).lower()

        # Check for infinite mode/exit code
        if response == exit_code:
            return response

        try:
            response = int(response)

            # Check the integer is not too low
            if low is not None and response < low:
                print(error)

            # Check response is more than the low number
            elif high is not None and response > high:
                print(error)

            # If response is valid, return it
            else:
                return response

        except ValueError:
            print(error)


# Main routine
print()
print(" ❓❓❓ Welcome to Manic Maths Quiz ❓❓❓")
print()

# Loop for testing purposes
want_instructions = yes_no("Do you want to read the instructions?")

# Checks users enter yes (y) or no (n)
if want_instructions == "yes":
    instruction()

# Ask user for number of rounds/infinite mode
num_rounds = int_check("Number of questions <enter for infinite>: ",
                       low=1, exit_code="")

# Video may say if num_rounds == "infinite":, this is wrong
if num_rounds == "":
    mode = "infinite"
    num_rounds = 5

# Get game parameters
# Ask user if they want to customise the number range
default_params = yes_no("Do you want to use the default game parameters? ")
if default_params == "yes":
    low_num = 0
    high_num = 10
# Allow users to choose the high/low number
else:
    low_num = int_check("Low number? ")
    high_num = int_check("High number? ", low=low_num+1)
