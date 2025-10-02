# name = input("What is your name? ")
# print(name)

# name is used as a variable storage case, it can be referenced throughout code to make it much easier to write and read

# name = input("What is your name? ")
# print("hi there")
# print(name)

# USING variables and input together to create a question and a greeting using the user input

# name = input("What is your name? ")
# print(f"hi there {name}")

# use an f-string so that you can make a response based on user input, curly brackets tell python to draw from a specific varible.


# EXERCISE 1

# print("hi there")
# print("my name is")
# print("The computer running this code")

# Exercise 2

# name = input("What's your favourite food? ")
# input(f"Your favourite food is {name}!")

# Exercise 3

# acres = input("Acre to Square foot converter. How many acres do you have? ")
# print(f"You have {acres} acres")

# # square_feet = int(acres) * 43560
# # print(f"Which is equal to: {square_feet} square feet")
# print(f"Which is equal to: {int(acres) *43560} square feet")

# make sure to distinguish between input and print, input needs user 
# input for the code to continue, (input(you have X miles)) will need 
# an interaction istead of the code running and going to the next line 
# to display the sum or the next needed input

# Exercise 4
    
# score1 = float(input("Enter the first test score: "))
# score2 = float(input("Enter the second test score: "))
# score3 = float(input("Enter the third test score: "))

# Average = (score1 + score2 + score3)/ 3

# print(f"Test Score 1: {score1} ")
# print(f"Test Score 2: {score2} ")
# print(f"Test Score 3: {score3} ")
# print(f"Average Score: {Average} ")

# Exercise 5

cookies_per_bag = 40
servings_per_bag = 10
calories_per_serving = 300

fattiescookiecount = int(input("How many cookies did you eat? "))
calories_consumed = (fattiescookiecount / cookies_per_bag) * (servings_per_bag * calories_per_serving)

print(f"You ate {fattiescookiecount} cookies")
print(f"Which is equal to {calories_consumed} calories")