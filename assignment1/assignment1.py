# task 1
def hello():
    return("Hello!")
hello()    

# task 2 Greet with a Formatted String
def greet(name):
    return ("Hello, " + name + "!")
greet("Name")

# task 3 Calculator
def calc(a,b, operation = "multiply"):
    try:
         if operation=='multiply':
            result = a*b
         elif operation=="add":
            result = a+b
         elif operation=="subtract":
            result = a-b
         elif operation=="divide":
            result = a/b
         elif operation=="modulo":
            result = a%b
         elif operation=="int_divide":
            result = a//b
         elif operation=="power":
            result = a**b
    except ZeroDivisionError:
            return "You can't divide by 0!"
    except TypeError:
            return "You can't multiply those values!"
    return result

print(calc(4,0,"divide"))

#task 4 Data Type Conversion
def data_type_conversion(value, data_type):
    try:
        if data_type=="float":
            result = float(value)
        elif data_type=="str":
            result = str(value)
        elif data_type=="int":
            result = int(value)
    except ValueError:
        return f"You can't convert {value} into a {data_type}."
    return result

print (data_type_conversion(5,"str"))
print (data_type_conversion(1,"float"))

#task 5 Grading System, Using *args
def grade (*args):
    try:
        average = sum(args)/len(args)
        if average >= 90:
            result =  "A"
        elif 80 <= average <=89:
            result =  "B"
        elif 70 <= average <=79:
            result =  "C"
        elif 60 <= average <=69:
            result =  "D"
        elif average < 60:
            result =  "F"
    except TypeError:
        return "Invalid data was provided."
    return result

print (grade(60,59,78,6,50,100))

#task 6: Use a For Loop with a Range
def repeat (string, count):
    result = ""
    for i in range(count):
       result += string
    return result

print (repeat("ha", 5))

#task 7: Student Scores, Using **kwargs
def student_scores(option, **kwargs):
    if option == "mean":
        return sum(kwargs.values()) / len(kwargs)

    elif option == "best":
        best_student = None
        best_score = -1

        for name, score in kwargs.items():
            if score > best_score:
                best_score = score
                best_student = name

        return best_student
#task 8: Titleize, with String and List Operations
def titleize(str):
    little_words=["a", "on", "an", "the", "of", "and", "is","in"]
    words = str.split()
    for i, word in enumerate(words):
        if i==0 or i== len(words) -1:
            words[i]= word.capitalize()
        elif word in little_words:
            words[i] =word.lower()
        else:
            words[i] = word.capitalize()
    return " ".join(words)

print(titleize('harry potter and stone'))

#task 9: Hangman, with more String Operations
def hangman(secret, guess):
    result = ""

    for letter in secret:
        if letter in guess:
            result += letter
        else:
            result += "_"

    return result
print(hangman("alphabet", "ab"))

#Task 10: Pig Latin, Another String Manipulation Exercise
def pig_latin(text):
    vowels = "aeiou"
    words = text.split()
    result = []

    for word in words:
        if word[0] in vowels:
            new_word = word + "ay"

        else:
            i = 0
            while i < len(word) and word[i] not in vowels:
                if word[i:i+2] == "qu":
                    i += 2
                    break
                i += 1

            new_word = word[i:] + word[:i] + "ay"

        result.append(new_word)

    return " ".join(result)
print(pig_latin('monkey'))