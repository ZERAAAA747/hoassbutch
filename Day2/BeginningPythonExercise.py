# Execrsice 1: Ask the user for a temperature in Celsius and convert it to Fahrenheit. 
# celsius = int(input("Enter a temperature in celcius: "))

# farenheit = float((celsius * 1.8) + 32)
# print(f"{celsius} degrees celcius is converted to {farenheit} degrees farenheit!")

# remember to inform the program that there will be a number value by adding float and int.
# remember pedmas operations when troubleshooting math

# Exercise 2: Ask the user for a name, an adjective, a verb (past tense) and a place.

# name = input("Give me a name?!: ")
# adjective = input("Give me an adjective?!: ")
# Verb_pasttense = input("Give me a past tense verb?!: ")
# place = input("Give me a place?!: ")

# print("thanks!")

# print(f"Name: {name}")
# print(f"Adjective: {adjective}")
# print(f"Verb (past tense): {Verb_pasttense}")
# print(f"Place: {place}")

# print(f"{name} {Verb_pasttense} to the {place} with a {adjective} grin.")

# Exercise 3: Ask the user for an integer between 0 and 1000 and add up all the digits and display
# the sum. 423 sum of 9

# user_input = int(input("Enter an integer number: "))
# lastdigit = 0
# sum = 0
# while user_input != 0:
#     lastdigit = user_input % 10
#     sum = sum + lastdigit
#     user_input = int(user_input/10)
# print(sum)

# using an int to receive a whole number from user, using 0 as placeholders for variables
# so that the while loop can be intitated and then completed

# Excercise 4: Ask the user for a number of seconds, print the number of minutes and seconds that
# make of that number of seconds Ex. secs= 125 = 2 mins and 5 seconds

# s = int(input("Enter seconds: "))

# m = (s // 60)

# secsremnants = (s % 60)

# print(f"{m} minutes and {secsremnants} seconds")

# Ask the user for a currency amount and display the number of quarters, dimes, nickels and pennies 
# total that amount.

moola = (input("Enter an amount: "))

moola_float = float(moola)

cents = (moola_float * 100)

quarters = (cents // 25)
remainder1 = cents % 25

dime = (remainder1 // 10)
remainder2 = remainder1 % 10

nickel = (remainder2 // 5)
remainder3 = remainder2 % 5

pennies = remainder3

print(f"Quarters: {quarters}")
print(f"Dimes: {dime}")
print(f"Nickels: {nickel}")
print(f"Cents: {pennies}")

# variable placement is very important! 
# using remainder to siphen the desired


               

