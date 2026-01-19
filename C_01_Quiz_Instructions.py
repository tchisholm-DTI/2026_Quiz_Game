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


# Main routine
print()
print(" ❓❓❓ Welcome to Manic Maths Quiz ❓❓❓")
print()

# Loop for testing purposes
want_instructions = yes_no("Do you want to read the instructions?")

# Checks users enter yes (y) or no (n)
if want_instructions == "yes":
    instruction()

print("Program continues")
