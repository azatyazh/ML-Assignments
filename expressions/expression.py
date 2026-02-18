import re

text = "Call me at 941-258-5782 or (941) 258-5782. My moms number is +1 941 999 0504" 
american_phone = r'\+?1?\s*\(?\d{3}\)?[\s.-]?\d{3}[\s.-]?\d{4}'

matches = re.findall(american_phone, text)

for phone in matches:
    print(phone)


text = "Feel free to email me at azatyazhnykh@gmail.org or azatyazh@unca.edu also at a-zatyazh@mail.ru"
email_find = r'[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,6}'

match = re.findall(email_find, text)

for email in match: 
    print(email)


password = input("Password please: ")

has_number = False
for char in password: 
    if char.isdigit():
        has_number = True
        break

if has_number:
    print("Your password has a number")
else: 
    print("Your password doesn't have a number")

print(" ")
print("4th assignment:")
print(" ")

password = input("Enter password: ")

if 'A' in password:
    print("Your password is valid")
else:
    print("Your password is invalid. It should contain at lease one capital A.")


sentence = "Tom cried: 'What is going on?'. Then he left the room."

words = re.findall(r'\b\w+\b', sentence)

print(words)


stop_words = ['the', 'a', 'an', 'and', 'is', 'in', 'on', 'of', 'at', 'to', 'for', 'with', 'he', 'she', 'it', 'they', 'this', 'has', 'some', 'like']

file = open('paragraph.txt', 'r')
text = file.read()
file.close()

words = re.findall(r'\b\w+\b', text)

filter_paragraph = []
for word in words:
    word_lower = word.lower()
    if word_lower not in stop_words:
        filter_paragraph.append(word)

print("Clean paragraph")
print(filter_paragraph)
