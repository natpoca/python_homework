# Task 1: Hello

from itertools import count
from pydoc import text


def hello():
    return "Hello!"

# Task 2: Greet with a formatted string

def greet(name):
    return f"Hello, {name}!"
print(greet("Jando"))

# Task 3: Calculator

def calc(num1, num2, op="multiply"):
    if op == "add":
        return num1 + num2
    elif op == "subtract":
        return num1 - num2
    elif op == "multiply":
        try:
            return num1 * num2
        except TypeError:
            return "You can't multiply those values!"
    elif op == "modulo":
        return num1 % num2
    elif op == "power":
        return num1 ** num2
    elif op == "int_divide":
        try:
            return num1 // num2
        except ZeroDivisionError:
            return "You can't divide by 0!"
    elif op == "divide":
        try:
            return num1 / num2
        except ZeroDivisionError:
            return "You can't divide by 0!"


print(calc(num1=10, num2=5, op="multiply"))

# Task 4: Data Type Conversion

def data_type_conversion(value, data_type):
    try: 
        if data_type == "int":
            return int(value)
        elif data_type == "float":
            return float(value)
        elif data_type == "str":
            return str(value)
    except ValueError:
        return f"You can't convert {value} into a {data_type}."
    
# Task 5: Grading System, Using *args

def grade(*args):
    try:
        average = sum(args) / len(args)
        if average >= 90:
            return "A"
        elif average >= 80:
            return "B"
        elif average >= 70:
            return "C"
        elif average >= 60:
            return "D"
        else:
            return "F"
    except TypeError:
        return "Invalid data was provided."
    
# Task 6: Use a For Loop with a Range

def repeat(text,count):
    result = ""
    for i in range(count):
        result += text
    return result

# Task 7 Student Scores, Using **kwargs

def student_scores(option,**kwargs):
    if option == "mean":
        return sum(kwargs.values()) / len(kwargs)
    elif option == "best":
        highest_score = -1
        best_student = ""
        for key, value in kwargs.items():
            if value > highest_score:
                highest_score = value
                best_student = key
        return best_student
    
# Task 8: Titleize a String

def titleize(title):
    little_words = ["a", "on", "an", "the", "of", "and", "is", "in"]
    words = title.split()
    for i, word in enumerate(words):
        if i == 0 or i == len(words) - 1:
            words[i] = word.capitalize()
        elif word not in little_words:
            words[i] = word.capitalize()
    return " ".join(words)

# Task 9: Hangman

def hangman(secret, guess):
    result = ""
    for letter in secret:
        if letter in guess:
            result += letter
        else:
            result += "_"
    return result

# Task 10: Pig Latin

def pig_latin(text):
    vowels = "aeiou"
    words = text.split()
    result = []

    for word in words:
        if word[0] in vowels:
            result.append(word + "ay")
        else:
            index = 0

            while index < len(word):
                if word[index] in vowels:
                    if word[index] == "u" and index > 0 and word[index - 1] == "q":
                        index += 1
                    break
                index += 1

            result.append(word[index:] + word[:index] + "ay")
                
    return " ".join(result)
                
        
    
    




    
