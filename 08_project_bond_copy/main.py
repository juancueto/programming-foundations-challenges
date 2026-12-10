from collections import Counter
import time
import movie_file

MOVIES_FILE = "bond_movies.csv"
CLEAN_MOVIES_FILE = "clean_bond_movies.csv"

def display_actor_counts(filename):
  _, movies = movie_file.load_valid_movies(filename)
  
  # Using Counter
  counter = Counter(movie[0] for movie in movies)
  
  print("===== JAMES BOND Actor Movie Counts =====\n")
  for actor, count in counter.items():
    print(f"{actor}: {count} movie(s).")
  # End Using Counter
  
  # Using dictionary and count manually
  
  # counter = dict()
  # for movie in movies:
  #   actor = movie[0]
  #   actor_dict = { actor: counter.get(actor, 0) + 1 }
  #   counter.update(actor_dict) 
  
  # print("=== JAMES BOND Actor Movie Counts ===\n")
  # for key, value in counter.items():
  #   print(f"{key}: {value} movie(s).")

  # End using dictionary and count manually
  
def display_movies_by_actor(filename):
  movies_by_actor = []
  
  search_actor = prompt_non_empty_text("Enter actor's name to search: ")
  
  _, movies = movie_file.load_valid_movies(filename)
  
  for movie in movies:
    actor, title, release_year = movie
    if search_actor.lower() == actor.lower():
      movies_by_actor.append([title, release_year])
  
  print(f"\n=== Movies Starring '{search_actor.title()}' ===\n")
  if len(movies_by_actor) == 0:
    print("Movies not found")
  
  for movie in movies_by_actor:
    title, release_year = movie
    print(f"- {title} ({release_year})")

def prompt_and_add_movie(filename):
  actor = prompt_non_empty_text("Enter the actor's name: ").title()
  title = prompt_non_empty_text("Enter the movie's title: ").title()
  release_year = prompt_release_year("Enter the release year: ")
  
  movie_file.add_new_movie(filename, actor, title, release_year)
  
  print("The movie was successfully added.")

def prompt_non_empty_text(message):
  while True:
    input_text = input(message).strip()
    
    if len(input_text) > 0:
      return input_text

    print("Invalid text. Try again") 

def prompt_release_year(message):
  while True:
    release_year = input(message).strip()
    
    if release_year.isdigit() and len(release_year) == 4:
      return release_year
    else:
      print("Invalid year. Try again")

def get_menu_choice(message, available_options):
  while True:
    choice = input(message).strip()
    if choice not in available_options:
      options_message = f"{', '.join(option for option in available_options[:-1])} or {available_options[-1]}"
      print(f"Invalid selection. Please enter {options_message}.")
    else: 
      return choice

def add_loading_effect(message):
  print(message, end="", flush=True)
  
  for i in range(3):
    time.sleep(1)
    print(".", end="", flush=True)
  
  print()
  
def main():
  try:
    add_loading_effect("\nLoading movies file ")
    header, movies = movie_file.load_valid_movies(MOVIES_FILE)
    movie_file.write_clean_movies_file(CLEAN_MOVIES_FILE, header, movies)
    print("\nThe file was successfully created!")
    
    while True:
      print(f"\n{'=' * 10} MI6 ARCHIVE SYSTEM {'=' * 10}\n")
      print("1. View Actor Movie Counts")
      print("2. Search Movies by Actor")
      print("3. Add a New Bond Movie")
      print("4. Exit")
      
      choice = get_menu_choice("\nSelection an option (1-4): ", ['1', '2', '3', '4'])
      
      print(f"\n{'-' * 41}\n")
      
      match choice:
        case "1":
          display_actor_counts(CLEAN_MOVIES_FILE)
        case "2":
          display_movies_by_actor(CLEAN_MOVIES_FILE)
        case "3":
          prompt_and_add_movie(CLEAN_MOVIES_FILE)
        case "4":
          print("Closing MI6 Archives. Goodbye 007.\n")
          break
      
      print(f"\n{'-' * 41}")
          
  except FileNotFoundError:
    print("Error: File not found")
  except PermissionError:
    print("Error: You do not have permissions to access to the file.")
  except Exception as error:
    print("Error: An error occurred", error)

main()