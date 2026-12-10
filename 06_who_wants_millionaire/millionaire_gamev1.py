
"""
Who Wants to Be a Millionaire? - Python CodeLab

A menu-driven quiz game that reads general knowledge questions
from a CSV file and presents ten rounds of increasing difficulty.

Complete the three function stubs to implement the game:

    Task 1 - load_questions()
    Task 2 - show_question()
    Task 3 - play_game()
"""

import time
import csv
import random

total_questions = 10
questions_file = "questions.csv"

def show_main_menu():
    print("\n======= WHO WANTS TO BE A MILLIONAIRE? =======\n")
    print("1. Play Game")
    print("2. Exit")

def get_option(lower, upper):
    """Get and validate a numerical menu option."""

    option = input("Enter option: ")

    while not option.isdigit() or int(option) < lower or int(option) > upper:
        print("Invalid option.")
        option = input("Enter option: ")

    return int(option)

def get_answer():
    answer = input("Your the answer: ").strip().upper()
    
    while answer not in (['A', 'B', 'C', 'D']):
        print("Invalid answer.")
        answer = input("Your the answer: ").strip().upper()
    
    return answer

def load_questions():
    """
    TASK 1

    Read questions from questions.csv.
    Store each question as a dictionary within a list.
    Return the list of questions.
    Include appropriate exception handling.
    """

    questions = []
    try:
        with open(questions_file, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                question = {
                    "level": int(row[0]),
                    "question": row[1],
                    "a": row[2],
                    "b": row[3],
                    "c": row[4],
                    "d": row[5],
                    "answer": row[6],
                }
                
                questions.append(question)
   
        add_graphic_effects("\nLoading questions ")
    except FileNotFoundError:
        print("Error: The file could not be found")
    except PermissionError:
        print("Error: You do not have permissions to read this file")
    except Exception as error:
        print("An unexpected error occurred: ", error) 
        
    return questions

def show_question(level, prompt, a, b, c, d):
    """
    TASK 2

    Display the question number, question prompt
    and four possible answers.
    """
    print(f"{'=' * 10} QUESTION {'=' * 10}")
    print(f"\nQuestion {level} of {total_questions}\n")
    print(f"{prompt}\n")
    print(f"A. {a}")
    print(f"B. {b}")
    print(f"C. {c}")
    print(f"D. {d}")
    print("")

def show_game_result(total_questions_answered):
    print("======= GAME OVER =======\n")
    print(f"Questions answered correctly: {total_questions_answered} out of {total_questions}")
    
    if total_questions_answered == total_questions:
        print("Congratulations! You're a millionaire!")
    else:
        print("Better luck next time!")

def get_random_question_by_level(questions, level):
    available_questions = []
    for question in questions:
        if question["level"] == level:
            available_questions.append(question)
    
    if not available_questions:
        print(f"Not available question for level {level}")
        return None
    
    return random.choice(available_questions)

def verify_answer(answer, real_answer):
    add_graphic_effects("\nLocking in answer")
    
    print() # new line
    
    if answer == real_answer:
        print("That's the right answer.\n")
    else:
        print(f"Sorry, the correct answer was {real_answer}\n")
    return answer == real_answer

def play_game(questions):
    """
    TASK 3

    Manage the ten rounds of the game.
    Randomly select a question for each difficulty level.
    Display the question and validate the player's answer.
    End the game if an incorrect answer is given.
    Display the final result.
    """
    questions_completed = 0
    
    for level in range(1, total_questions + 1):
        
        question = get_random_question_by_level(questions, level)
        
        if not question:
            return
        
        show_question(question["level"], 
                    question["question"], 
                    question["a"], 
                    question["b"], 
                    question["c"], 
                    question["d"])
        
        answer = get_answer()
        
        is_correct = verify_answer(answer, question["answer"])
        if is_correct: 
            questions_completed = level
        else: 
            break

    show_game_result(questions_completed)
        
def add_graphic_effects(message):
    """Display an animated sequence of dots."""

    print(message, end="", flush=True)

    for i in range(3):
        time.sleep(1)
        print(".", end="", flush=True)

    print()

def main():

    questions = load_questions()

    # Check that questions have been successfully loaded
    if not questions:
        print("Unable to load questions.")
        return

    option = 0

    # Continue until the player selects Exit
    while option != 2:

        show_main_menu()
        
        print() # new line
        
        option = get_option(lower=1, upper=2)

        print() # new line
        
        match option:
            case 1:
                play_game(questions)
            case 2:
                print("\nThanks for playing!\n")

main()