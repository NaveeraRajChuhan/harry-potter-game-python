# Assignment of the today Class:
# ==============================================
# 🎮 Hogwarts Sorting Hat Game
# ==============================================

# Step 1: Variables & Data Types
student_name = input("Enter your name: ")
student_age = int(input("Enter your age: "))

print("\nWelcome,", student_name, "to the Sorting Hat Challenge!")
print("Answer questions to earn points for your House.\n")

# Step 2: Trait → House Selection (Strings, Indexing, Slicing, Conditionals)
trait = input("What is your strongest trait? (bravery/ambition/wisdom/loyalty): ")

if trait.lower() == "bravery":
    house = "Gryffindor 🦁"
elif trait.lower() == "ambition":
    house = "Slytherin 🐍"
elif trait.lower() == "wisdom":
    house = "Ravenclaw 🦅"
else:
    house = "Hufflepuff 🦡"

print("\n🎩 Sorting Hat: You belong to", house)

# Step 3: Initialize Points
points = 0

# Step 4: Quiz Questions (Conditionals, Operators, Input, Casting)
print("\n✨ Answer the following questions to earn points for your House! ✨")

# Q1 - Math (Operators, Type Casting)
ans1 = int(input("Q1: What is 7 * 6? "))
if ans1 == 42:
    print("Correct! +10 points")
    points += 10
else:
    print("Wrong! The answer was 42.")

# Q2 - String Question (Indexing & Functions)
ans2 = input("Q2: What is the first letter of the word 'Magic'? ")
if ans2.lower() == "m":
    print("Correct! +10 points")
    points += 10
else:
    print("Wrong! The answer was 'M'.")

# Q3 - List Question
items = ["wand", "cloak", "owl"]
print("Q3: Your Hogwarts starter items are:", items)
ans3 = input("Which item lets you fly? ")
if ans3.lower() == "broomstick":
    print("Correct! +10 points")
    points += 10
 items.append("broomstick")  # List method
else:
    print("Wrong! It was 'broomstick'.")

# Q4 - Tuple Question
houses = ("Gryffindor", "Slytherin", "Ravenclaw", "Hufflepuff")
ans4 = input("Q4: Which house has the symbol 🐍? ")
if ans4.lower() == "slytherin":
    print("Correct! +10 points")
    points += 10
else:
    print("Wrong! It was Slytherin.")

# Step 5: Final Score & Winner
print("\n🏆 Final Results 🏆")
print("Name:", student_name)
print("House:", house)
print("Total Points Earned:", points)

# Step 6: Decide Winner (Conditionals + Operators)
if points >= 30:
    print("🎉 Congratulations! Your house wins the House Cup! ✨")
else:
    print("Better luck next time! Keep practicing your magic. 🪄")

