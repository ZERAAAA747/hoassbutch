# weapons = ["shotgun", "knife", "sword", "BB gun", "water gun"]
# guns = []

# my_string = "Sword"

# if "gun" in my_string:
#     print("This is a gun")

# if gun checks if there is a same word in the list

#   fourloops ()
# for weapon in weapons: 
#     print("Hello")
#     print(weapon)
#     print("")
    
# for weapon in weapons:
#     if "gun" in weapon:
#         guns.append(weapon)

# print(guns)

# guns = (weapon for weapon in weapons if "gun" im weapon)
# print(guns)

# my_string = "Snakes are cool!"
# new_string = ""
# # S-n-a-k-e-s- -a-r-e- -c-o-o-l-!

# # for ch in my_string:
# #     if ch != "a" and ch != "e" and ch !="i" or ch != "o" or ch !="u":
# #         new_string += ch


# for ch in my_string:
#     if not ch in "aeiou":
#         new_string += ch

# print(new_string)

# available_liquids = ["acid", "water", "soda", "bleach", "liquid nitrogen"]
# # drinkable_liquids = ("water, "vinegar", "cofffee", "soda")
# for liquid in available_liquids:
#     if liquid in drinkable_liquids:
#         print(f"You can drink {liquid}!")
#     else:
#         print(f"You can drink {liquid} too, but you probably shoundn't")

# print("Your available liquids:")
# for idx, liquid in enumarte(available_liquids):
#     print(f"{idc}. {liquid}")

# numbers = [1, 2, 3, 4, 5]
# for num in numbers:
#     if num % 2 == 0:
#         continue
#     print(f"odd number: {num}")
#     print("")
#     if 3:
#         pass 

# animals = ("dog", "cat", "goose", "hamster")
# for animal in animals:
#     if animal == "goose":
#         print("Run away!")
#         break
#     print(f"What a cute {animal}")

# user_playing = True
# while user_playing:
#     print("Pew Pew!")
#     keep_playing = input("keep playing? (y/n)")
#     if keep_playing == "n":
#         user_playing = False
    # if keep_playing == "y":
    #     user_playing = True
    # else:
    #     user_playing = False

while True:
    print("Pew Pew!")
    keep_playing = input("keep playing? (y/n): ")
    if keep_playing == "n":
        break
    