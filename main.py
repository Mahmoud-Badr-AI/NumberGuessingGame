# Import the random module to generate a random number
import random
secret_number = random.randint(1, 100) # Generate a secret number between 1 and 100
attempts = 0   # Counter to track number of attempts
print("Welcome to the Number Guessing Game!")
# Start the guessing loo
while True:
    try:
          # Ask the user to guess the number
        number_guess = int(input("Guess the number (1-100): "))
        # Check if the number is outside the valid range
        if number_guess > 100 or number_guess < 1:
            print("Please enter a number between 1 and 100")
            attempts += 1
            # If the guess is higher than the secret number
        elif number_guess > secret_number:
            print("Too high!")
            attempts += 1
            # If the guess is lower than the secret number
        elif number_guess < secret_number:   
            print("Too low!")               
            attempts += 1
        else: # If the guess is correct
            attempts += 1
            print(f"Congratulations! You guessed it in {attempts} attempts")
            break          # Exit the loop when guessed correctly
    # Handle invalid (non-numeric) input
    except ValueError:
        print("Invalid input! Please enter a number")