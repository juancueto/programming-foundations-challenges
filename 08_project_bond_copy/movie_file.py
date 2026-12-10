import csv

def parse_movie_row(row):
  if len(row) != 3:
    return None
  
  actor, title, release_year = row
  actor = actor.strip()
  title = title.strip()
  release_year = release_year.strip()
          
  if not (release_year.isdigit() and len(release_year) == 4):
    return None
  if len(actor) == 0: return None
  if len(title) == 0: return None
  return [actor, title, release_year]

def add_new_movie(filename, actor, title, release_year):
  with open(filename, "a", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([actor, title, release_year])
  
def load_valid_movies(filename):
  movies = []
  with open(filename, "r", encoding="utf-8", newline="") as file:
    reader = csv.reader(file)
    
    header = next(reader, None)
    if not header:
      raise ValueError(f"The file {filename} is empty or does not have a header.")
    
    for row in reader:
      sanitized_row = parse_movie_row(row)
      if sanitized_row is not None :
        movies.append(sanitized_row)
        
  return header, movies

def write_clean_movies_file(filename, header, rows):
  with open(filename, "w", encoding="utf-8", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(header)
    writer.writerows(rows)
  