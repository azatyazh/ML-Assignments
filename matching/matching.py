
#a)  sequences of lowercase letters joined with a underscore.
# for example: "aab_cbbbc" would be a match where as "aab_Abbbc" would not be a match 
print("_____________________________________________________")
print("Part a: Find sequences of lowercase letters joined with a underscore")
print(" ")

text1 = "hello_world testing_this BAD_NOT_GOOD bad_Way simple_word should_work"
print(f"Looking in = {text1}")

words = text1.split()
manual_matches = []
for word in words:
    if '_' in word and word.islower():
        manual_matches.append(word)

print(f"Find lowercase and underscore: {manual_matches}")

print("_____________________________________________________")
print("matching a string that cointains only upper and lowercase letters, numbers, and _ ")
print(" ")

good_example = "Python_Exercises_1"
bad_example = "Hello everyone!"

print(f"Example 1: '{good_example}'")

# checking each character
all_good = True
for char in good_example:
    if char.isalpha() or char.isdigit() or char == '_':
        # character is OK (letter, number, or _)
        pass
    else:
        all_good = False
        print(f"  Founding bad characters: '{char}'")

if all_good:
    print("  Yes = This string is VALID")
else:
    print("  No = This string is INVALID")

print(" ")
print(f"Example 2: '{bad_example}'")

# checkinng each character  
all_good = True
for char in bad_example:
    if char.isalpha() or char.isdigit() or char == '_':
        # character is OK
        pass
    else:
        all_good = False
        print(f"  Found bad character: '{char}'")

if all_good:
    print("  Yes = This string is VALID")
else:
    print("  No = This string is INVALID")

print("_____________________________________________________")
print("maatching a us social security number in the format XXX-XX-XXXX where X represents a digit ")

#c) match a us social security number in the format XXX-XX-XXXX where X represents a digit 
print(" ")

def is_valid_ssn(text):
    # checking length first
    if len(text) != 11:
        return False
    
    # are in right positions
    if text[3] != '-' or text[6] != '-':
        return False
    
    # checking all other characters are digits
    parts = text.split('-')
    if len(parts) != 3:
        return False
    
    if len(parts[0]) != 3 or len(parts[1]) != 2 or len(parts[2]) != 4:
        return False     # checking each part has correct number of digits
    
    if not (parts[0].isdigit() and parts[1].isdigit() and parts[2].isdigit()):
        return False
    #parts are numbers
    return True

# testing examples
test_ssns = ["945-34-000", "340-99-3492", "555-01-05922", "049-31-7332"]

for ssn in test_ssns:
    if is_valid_ssn(ssn):
        print(f"{ssn} - good")
    else:
        print(f"{ssn} - bad")


print("_____________________________________________________")
print("matching a C variable declaration of primitive types like int, char and float ")

#d) match a C variable declaration of primitive types like int, char and float 
# for example: "int myVariable;" will be a match but "float 1stFloat:" will not be a match 
print(" ")
def check_c_declaration(code):
    if not code.endswith(';'):
        return False
    
    # need to check if it starts with valid type
    if code.startswith('int '):
        name = code[4:-1].strip() # int 3 letters + space 
    elif code.startswith('char '):
        name = code[5:-1].strip() # char 4 letters + space
    elif code.startswith('float '):
        name = code[6:-1].strip() #float 5 letters + space
    else:
        return False
    
    if name and (name[0].isalpha() or name[0] == '_'):
        return True
    
    return False

test_cases = [
    "int myVariable;",    # yes
    "float 1stFloat;",    # no
    "char _temp;",        # yes
    "int number;",        # yes
    "float price;",       # yes
    "double x;",          # no 
    "int 242var;"         # no
]

print("Testing C variable declarations:")
print("Valid types: int, char, float")
print("Variable names must start with letter or underscore")
print(" ")

for code in test_cases:
    if check_c_declaration(code):
        print(f" Will work: {code}")
    else:
        print(f" No: {code}")


print("_____________________________________________________")
print("matchs a a US 7 digit or 11 digit zip-code ")

#e) match a US 7 digit or 11 digit zip-code for example: "TX-76201" or "TX 76201" or "TX 76201-1234" 
# will all be matches 
print(" ")

import re

examples = [
    "TX-76201",      # 7-digit State + dash + 5-digit zip
    "TX 76201",      # 7-digit State + space + 5-digit zip  
    "TX 76201-1234", # 11-digit State + space + 5-digit zip + dash + 4-digit extension
    "CA90210",       # Should not match no space
    "NY 123",        # Should not match wrong zip length
]

print("Testing zip code patterns:")
print(" ")

for example in examples:
    # need to heck if it matches our pattern
    if re.match(r'^[A-Z]{2}[- ]?\d{5}(-\d{4})?$', example):
        print(f"Yes '{example}' -> MATCH")
    else:
        print(f"Yes '{example}' -> NO MATCH")