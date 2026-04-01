# List of 10 numbers and 5 letters
symbols = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 'a', 'b', 'c', 'd', 'e']

# Randomly pick 4 numbers and 1 letter
winning_ticket = (symbols, 5)

# Ask the user for their lottery number
user_ticket = input("Enter your lottery number (4 numbers and 1 letter, no spaces): ")

# Compare tickets
if user_ticket == [str(item) for item in winning_ticket]:
    print("You are a winner!")
else:
    print("Sorry, you did not win.")