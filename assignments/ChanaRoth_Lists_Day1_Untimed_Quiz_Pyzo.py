# -*- coding: utf-8 -*-
"""
MCON 141 — Lists: Untimed Individual Quiz
Suggested working time: 30–45 minutes | 100 points

Complete this quiz independently. You may use Pyzo instead of Jupyter/Colab.
Save this .py file with your answers and submit it.
Use only Day 1 list skills: no list comprehensions, dictionaries, slicing,
sort(), or pop() required. You may run code to test your reasoning.
When asked to return a value, print() is not a substitute for return.
There is no timer. Work carefully and check your answers.
"""


# ======================================================================
# Question 1 — Predict and explain (15 points)
# Without changing the code, write the exact printed output as comments, then run to verify. Explain the difference between len(items) and the index of its last element.
# ======================================================================

items = ["moon", "star", "comet"]
items.append("planet")
items.remove("star")
print(items[1])
print(items[-1])
print(len(items))
# TODO: predicted output and explanation
# 1. comet
# 2. planet
# 3. 3
#Explanation:
#len items willl always be one more than the index of last item becuase python counts lists strating from 0 not 1. But len is the amount in list. Therfore a list of 4, th elast index would be 3.



# ======================================================================
# Question 2 — Construct a list (15 points)
# Write a function build_labels(n) that returns a list containing n copies of the string "glow". Use a for loop and .append(). If n is 0, return [].
# ======================================================================

def build_labels(n):
    # TODO
    list = []
    for i in range(n):
        list.append("glow")
    return list


print(build_labels(4))  # Four 'glow' strings
print(build_labels(0))  # []


# ======================================================================
# Question 3 — Count matching items (20 points)
# Write count_matches(values, target) using a for loop. Return the number of matches. Do not use .count().
# ======================================================================

def count_matches(values, target):
    # TODO
    count = 0
    for item in values:
        if item == target:
            count += 1
    return count

print(count_matches(["a", "b", "a", "a"], "a")) # 3
print(count_matches([], "a")) # 0


# ======================================================================
# Question 4 — Remove one item safely (20 points)
# Write take_one(basket, item) to remove one occurrence of item if present. Return True if removed, otherwise False. Modify the original basket; do not create a new list.
# ======================================================================

def take_one(basket, item):
    # TODO
    if item in basket:
        basket.remove(item)
        return True
    else:
        return False

basket = ["pear", "pear", "apple"]
print(take_one(basket, "pear"))  # True
print(basket)                    # ['pear', 'apple']
print(take_one(basket, "plum"))  # False


# ======================================================================
# Question 5 — Fix a bug (15 points)
# This code is supposed to remove every zero, but can skip consecutive zeros. Write a corrected loop using .copy() and explain why the original is unreliable.
# ======================================================================

numbers = [0, 0, 3, 0, 0, 5]
# Original:
# for number in numbers:
#     if number == 0:
#         numbers.remove(number)

# TODO: corrected loop and explanation
for number in numbers.copy():
    if number == 0:
        numbers.remove(number)
print(numbers)  # Expected after your correction: [3, 5]

#Explanation:
# The first issue is the missing .copy(). When you remove an item from a list that is looping, the rest of items go the left. because the loop keeps moving to next spot, it will end up skipping items. Therefore, you need a .copy() so it doesnt skip and sees entire list so can remove correctly.



# ======================================================================
# Question 6 — Small integrated problem (15 points)
# Write admit_visitors(waiting, admitted, limit) that moves up to limit names from the front of waiting into admitted. Use indexing [0], .append(), and .remove(). You may assume names in waiting are unique and limit >= 0. Return how many visitors were admitted. Do not use .pop() or slicing.
# ======================================================================

def admit_visitors(waiting, admitted, limit):
    # TODO
    count = 0
    while count < limit and len(waiting) > 0:
        person = waiting[0]
        admitted.append(person)
        waiting.remove(person)
        count += 1
    return count

waiting = ["Leah", "Rina", "Tova"]
admitted = []
print(admit_visitors(waiting, admitted, 2))  # 2
print(waiting)   # ['Tova']
print(admitted)  # ['Leah', 'Rina']


# ======================================================================
# Before submitting
# Check that every question is answered, your code runs, your explanations are present, and your file opens. Submit one .ipynb or .py file.
# ======================================================================

# Before submitting: answer all questions, check code and explanations,
# and submit this .py file.
