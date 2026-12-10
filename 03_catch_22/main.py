import re
# 1. Output the full text to screen
# 2. Output the number of lines 
# 3. Output the number of words 
# 4. Output the number of characters 
# 5. Output the number of times the main character's name (Yossarian) is referenced in the text.
# 6. Output the number of times the letter a is used. 
# 7. Redact the word Yossarian from the complete text and replace with ---------   (output the redacted text to an new file Catch22Redacted.txt.

# 8. Check if the redaction has been successful... check that Yossarian no longer appears in the new text.  
def main():

  with open("Catch 22.txt", "r", encoding="utf-8", errors="ignore") as file:
    text = file.read()
  
  print("FULL TEXT")
  print(f"{'-' * 10}")
  print(text)  
  
  print(f"{'-' * 40}")
  print("TEXT ANALYSIS")
  print(f"{'-' * 40}")
  print()
  lines = text.splitlines()
  print(f"Number of lines\t\t: {len(lines)}")
  words = text.split()
  print(f"Number of words\t\t: {len(words)}")
  number_characters = len(text)
  print(f"Number of characters\t: {number_characters}")
  number_yossarian = text.count("Yossarian")
  print(f"Yossarian references\t: {number_yossarian}")
  number_a = text.lower().count("a")
  print(f"Letter 'a' count\t: {number_a}")
  
  redacted_text = text.replace('Yossarian', '---------',)
  # redacted_text = re.sub('Yossarian', '---------', text, flags=re.IGNORECASE)
  redacted_file = "Catch22Redacted.txt"
  
  with open(redacted_file, "w") as file:
    file.write(redacted_text)
    
  print()
  print(f"Redacted file created: {redacted_file}")
  
  # CHECK THAT REDACTION WAS SUCCESSFULL
  with open(redacted_file, "r", encoding="utf-8") as file:
    check_text = file.read()
    
  if "Yossarian" in check_text:
    print("Redaction was unsuccessfull")
    print("Yossarian was still found in the new file")
  else:
    print("Redaction was successfull")
    print("Yossarian no longer appear in the new file")
    
main()