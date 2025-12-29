import random

def greet_user():
    name=input("Please enter your name ")
    print(f"Hello {name} welcome to the Quiz game! \n")
   
def generate_number():
    numbers = [0,1,2,3,4,5,6,7,8,9,10,11,12]
    random_number = random.choice(numbers)
    return random_number

def user_choice():
 while True:
        choice = input(
            "What mathematical operation would you like: multiplication or addition? "
            "Enter 'q' to quit: "
        ).lower()

        if choice in ("multiplication", "addition", "q"):
            return choice
        print("Invalid option, please try again.")



def multiplication():
    random_number1 = generate_number()
    random_number2 = generate_number()
    answer = random_number1 * random_number2 

    print(f"This is the first number: {random_number1}")
    print(f"This is the second number: {random_number2}")

    for attempt in range(1, 4):  # Gives the user 3 attempts to try and guess the correct answer
        try:
            user_answer = int(input("What is the product of both numbers? "))
        except ValueError: # Validates the input, ensuring its a whole number
            print("Please enter a whole number.")
            continue

        if user_answer == answer:
            print(f"CORRECT! You got it in {attempt} attempts.")
            break
        else:
            if attempt == 3:
                print("You are out of attempts. Try again later.")
            else:
                print("INCORRECT! Try again. ")



def addition():
    random_number1 = generate_number()
    random_number2 = generate_number()

    answer = random_number1 + random_number2

    print(f"This is the first number: {random_number1}")
    print(f"This is the second number: {random_number2}")

    for attempt in range(1, 4):  
        try:
            user_answer = int(input("What is the sum of both numbers? "))
        except ValueError:
            print("Please enter a whole number.")
            continue

        if user_answer == answer:
            print(f"CORRECT! You got it in {attempt} attempt.")
            break
        else:
            if attempt == 3:
                print("You are out of attempts. Try again later.")
            else:
                print("INCORRECT! Try again. ")


def game_loop():
    
    greet_user()
    while True:
        choice = user_choice()  # get a valid choice each round

        if choice == "multiplication":
            multiplication()  # loop continues after this
        elif choice == "addition":
            addition()        # loop continues after this
        elif choice == "q":
            print("Thanks for playing! Goodbye.")
            break             # exit the loop and end the game

        


game_loop()