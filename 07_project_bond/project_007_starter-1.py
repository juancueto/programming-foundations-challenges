import csv

RAW_FILE = "bond_movies.csv"
CLEAN_FILE = "clean_bond_movies.csv"


def parse_movie_row(row):
    """Helper function: Returns the row with 3 fields. Returns None if validation rules failes."""
    if len(row) != 3:
        return None
    
    actor, title, year = row
    
    actor = actor.strip() 
    title = title.strip() 
    year = year.strip()
    
    if actor == "" or title == "" or not (year.isdigit() and len(year) == 4):
        return None
    
    return [ actor, title, year]

def load_valid_movies(filename):
    """Reads a CSV file and returns both the header, and the valid rows."""
    valid_rows = []
    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.reader(file)
        
        header = next(reader)
        
        for row in reader:
            sanitized_row = parse_movie_row(row)
            if sanitized_row is not None:
                valid_rows.append(sanitized_row)
            
    return header, valid_rows

def save_clean_archive(filename, header, rows):
    """Writes the header and validated rows to a new CSV file."""
    with open(filename, "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(header)
        writer.writerows(rows)
        
def display_actor_counts(filename):
    """Reads the clean archive and prints total movies per actor."""
    actor_movies = dict()
    _, rows = load_valid_movies(filename)
    for actor, _, _ in rows:
        actor_movies[actor] = actor_movies.get(actor, 0) + 1
        
    print("\n--- JAMES BOND Actor Movie Counts ---")
    for key, value in actor_movies.items():
        print(f"{key}: {value} movie(s)")


def search_by_actor(filename):
    """Prompts for an actor's name, checks against the passed file, and displays all matching movies."""
    ( _, rows) = load_valid_movies(filename)
    search_name = input("Enter actor's name to search: ").strip().lower()
    found = False
    
    print(f"--- Movies starring {search_name.title()} ---")
    
    for actor, movie, year in rows:
        if search_name == actor.lower():
            found = True
            print(f"- {movie} ({year})")
    
    if not found:
        print("Not found.")
    
def add_new_movie(filename):
    """Prompts user for a new movie, validates it, and appends it to the CSV."""
    
    actor = input("Enter actor's name: ").strip().title()
    movie = input("Enter movie's name: ").strip().title()
    year = input("Enter release year: ").strip()
    
    row = [actor, movie, year]
    sanitized_row = parse_movie_row(row)
    
    if sanitized_row is not None:
        with open(filename, "a", encoding="utf-8", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(sanitized_row)
        print(f"SUCCESS: {movie} ({year}) added to persisten storage.")
    else:
        print(f"Validation Error: Ensure fields filled correctly.")
        
def main():
    """Main program loop for the MI6 Bond Movie Archive."""
        
    try:
        header, valid_movies = [], [] 
        (header, valid_movies) = load_valid_movies(RAW_FILE)
        save_clean_archive(CLEAN_FILE, header, valid_movies)
        print(f"MI6 Archive initialized ({len(valid_movies)} valid records loaded).")

        while True:
            print("\n=== MI6 ARCHIVE SYSTEM ===")
            print("1. View Actor Movie Counts")
            print("2. Search Movies by Actor")
            print("3. Add a New Bond Movie")
            print("4. Exit")

            choice = input("Select an option (1-4): ").strip()

            if choice == "1":
                display_actor_counts(CLEAN_FILE)
            elif choice == "2":
                search_by_actor(CLEAN_FILE)
            elif choice == "3":
                add_new_movie(CLEAN_FILE)
            elif choice == "4":
                print("Closing MI6 Archives. Goodbye 007.")
                break
            else:
                print("Invalid selection. Please enter 1, 2, 3, or 4.")
    except FileNotFoundError:
        print("Error: File not found")
    except PermissionError:
        print("Error: You do not have permissions to access to the file")

main()