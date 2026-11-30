# -*- coding: utf-8 -*-
"""MCON 141 — Lists Workout: Homework (Pyzo / IDLE edition).
Same nine questions, starter code, and point values as the notebook.
Complete the TODO sections and submit this .py file.
Run the entire file to test your work.
"""

# ========================================================================
# MCON 141 — Lists Workout: Homework
# Estimated time: 90 minutes · Total: 100 points
#
# Practice the Day 1 list skills: list creation, indexing, len(), membership, .append(), .remove(), .copy(), and for loops. You may work in Jupyter/Colab or Pyzo. No list comprehensions, dictionaries, slicing, sort(), or pop() required.
#
# Complete each TODO cell yourself. Run every cell and check your work. Do not overwrite the given starting lists unless instructed. Test an ordinary case and an edge case. A function should return a result when asked; do not substitute print() for return.
#
# Submission: Save and submit this completed .py file. You may use Pyzo or IDLE.
# ========================================================================


# ========================================================================
# 1. First look: indexing and length (10 points)
# Predict the output *before* running the cell. Write your prediction in a comment. Then run it. Explain why the last valid positive index is one less than len().
# ========================================================================


candies = ["lime", "pink", "blue", "gold"]
# TODO: Predict the four outputs below in comments.
print(candies[0])
print(candies[2])
print(candies[-1])
print(len(candies))
# TODO: Explain the final valid positive index in a comment.
#Prediction:
# 1) lime
# 2) blue
# 3) gold
# 4) 4
# Explanation:
# Pythin starts counting by zero instead of 1. So the last valid index will alwasy be one less then len. Here there are 4 items, so the index count is 0, 1 ,2, 3 - final index being 3.


# ========================================================================
# 2. Build a list from scratch (10 points)
# Create an empty snacks list. Use .append() to add exactly four snack names. Print the first item, last item, and number of items. Do not start with a prefilled list.
# ========================================================================


# TODO: create snacks = [] and append four items
# TODO: print first, last, and length
snacks = []
snacks.append("Pretzels")
snacks.append("Cookies")
snacks.append("Chocolate")
snacks.append("Chips")

print(snacks[0])
print(snacks[3])
print(len(snacks))

# ========================================================================
# 3. Membership and removal (10 points)
# Complete remove_guest(guests, name). If name is present, remove one occurrence and return True. Otherwise leave the list unchanged and return False. The function modifies the supplied list; do not create a replacement list.
# ========================================================================


def remove_guest(guests, name):
    # TODO
    if name in guests:
        guests.remove(name)
        return True
    else:
        return False


names = ["Ada", "Maya", "Ada", "Leah"]
print(remove_guest(names, "Ada"))   # Expected: True
print(names)                        # Expected: ['Maya', 'Ada', 'Leah']
print(remove_guest(names, "Zoe"))   # Expected: False


# ========================================================================
# 4. Count without using .count() (10 points)
# Write count_color(colors, target) using a for loop and an accumulator. Return how many times target appears. Handle an empty list.
# ========================================================================


def count_color(colors, target):
    # TODO
    count = 0
    for color in colors:
        if color == target:
            count += 1
    return count

print(count_color(["red", "blue", "red", "green"], "red")) # 2
print(count_color([], "red")) # 0


# ========================================================================
# 5. Create a filtered list (10 points)
# Write long_names(names, minimum) that builds and returns a new list of names with at least minimum characters. Use an empty list, for, if, and .append(). Keep the original list unchanged.
# ========================================================================


def long_names(names, minimum):
    # TODO
    new_list = []
    for name in names:
        if len(name) >= minimum:
            new_list.append(name)
    return new_list

original = ["Jo", "Amira", "Sam", "Rachel"]
print(long_names(original, 5))  # ['Amira', 'Rachel']
print(original)                # Should still contain all four names


# ========================================================================
# 6. Safely remove items while traversing (15 points)
# Write remove_expired(items, expired) to remove all occurrences of any expired item from items. You must use for item in items.copy() and .remove(); do not use a list comprehension. Return the number removed. Explain in a comment why iterating over items directly can skip elements.
# ========================================================================


def remove_expired(items, expired):
    # TODO
    removed_count = 0
    for item in items.copy():
        if item == expired:
            items.remove(item)
            removed_count += 1
    return removed_count

stock = ["milk", "bread", "milk", "apple", "milk"]
print(remove_expired(stock, "milk"))  # 3
print(stock)                          # ['bread', 'apple']

# explanation:
# When you remove an item from a list while looping over it directly all elements that are left shift left to fill the gap.However, because the loop still moves forward to next index, the item that moved to current index gets skipped.

# ========================================================================
# 7. Candy Waves: create a wave (10 points)
# Complete make_wave(number) so it returns a list containing number candy labels. Use range() and .append(). Each label should be the string "candy". For zero, return an empty list.
# ========================================================================


def make_wave(number):
    # TODO
    wave = []
    for i in range(number)
        wave.append("candy")
    return wave

print(make_wave(3))  # ['candy', 'candy', 'candy']
print(make_wave(0))  # []


# ========================================================================
# 8. Candy Waves: update inventory (15 points)
# Complete process_catches(active, caught). For each name in caught, remove one matching candy from active if it exists; otherwise ignore it. Return the number successfully removed. active is changed in place. The caught list should not change.
# ========================================================================


def process_catches(active, caught):
    # TODO
    process_catches(active, caught):
        removed_count = 0
        for candy in caught:
            if candy in active:
                active.remove(candy)
                removed_count += 1
        return removed_count

active = ["pink", "blue", "pink", "green"]
caught = ["pink", "gold", "pink"]
print(process_catches(active, caught))  # 2
print(active)                            # ['blue', 'green']
print(caught)                            # unchanged


# ========================================================================
# 9. Debugging detective (10 points)
# The program below intends to remove every "bad" value, but it skips some. Do not change the starting list. Write a corrected version underneath using .copy() and explain the bug in 1–2 sentences.
# ========================================================================


values = ["bad", "bad", "good", "bad", "bad"]
# Problematic version (read first; you may run it):
# for value in values:
#     if value == "bad":
#         values.remove(value)

# TODO: corrected code
# TODO: explanation

for value in values.copy():
    if value == "bad":
        values.remove(value)

#Explaation:
# When you remove items froma list while looping, it causes the remainging elements to move left, making the loop skip the item. tHerefore you add .copy() to avoid all that. The first code did not add .copy() thats the mistake.

# ========================================================================
# Final reflection (ungraded)
# In 2–3 sentences: Why was a list necessary for Candy Waves? What is the difference between candies.append(new_candy) and changing the position of a Turtle already stored in candies?
# ========================================================================


# TODO: Write your response as comments.

# The game needs to store and track the changing numbers of candies all at once (adding or removing). So to do that we used a list for Candy waves. Further, using the candies.append (new_candy) adds new Turtle objects to end of list. Changing the position of Turtle already in candies will just move existing candies without changing the amount of candies in list.