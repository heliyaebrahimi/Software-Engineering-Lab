
print("** Text Analyzer **")

user_text = input("Please enter your text: ")

upper_letters = 0
lower_letters = 0
numbers = 0
total_letters = 0
spaces = 0
symbols = 0

for item in user_text:
    if item.isupper():
        upper_letters += 1
        total_letters += 1

    elif item.islower():
        lower_letters += 1
        total_letters += 1

    elif item.isdigit():
        numbers += 1

    elif item == " ":
        spaces += 1

    else:
        symbols += 1

print("\n=== Analysis Result ===")
print("Character count:", len(user_text))
print("Total letters:", total_letters)
print("Capital letters:", upper_letters)
print("Small letters:", lower_letters)
print("Numbers:", numbers)
print("Spaces:", spaces)
print("Symbols:", symbols)

while True:
    search_char = input("\nEnter a character to search (or exit): ")

    if search_char == "exit":
        print("Program finished ")
        break

    elif len(search_char) == 1:
        result = user_text.lower().count(search_char.lower())
        print("Found", result, "time(s).")

    else:
        print("Please enter only one character.")
