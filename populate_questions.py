import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Eduquest.settings')
django.setup()

from adminpanel.models import Quiz, Question

def main():
    Quiz.objects.filter(title="Quantitative Aptitude & Logical Reasoning Test").delete()
    Quiz.objects.filter(title="Python Basics Quiz").delete()

    quiz1 = Quiz.objects.create(
        title="Quantitative Aptitude & Logical Reasoning Test",
        category="Mathematics",
        duration=30,
        total_marks=75,
        number_of_questions=5,
        difficulty_level="Hard"
    )

    questions1 = [
        ("What is 25 + 18?", "41", "43", "45", "47", "B", 5, "Easy"),
        ("If a number is multiplied by 4 and then 8 is subtracted, the result is 20. What is the number?", "5", "6", "7", "8", "C", 5, "Easy"),
        ("What is 50% of 80?", "30", "35", "40", "45", "C", 5, "Easy"),
        ("In a sequence 2, 4, 6, 8, 10... What is the 7th term?", "12", "14", "16", "18", "B", 5, "Easy"),
        ("If John has 12 apples and Mary has 8 apples, how many apples do they have together?", "18", "20", "22", "24", "B", 5, "Easy"),
        
        ("The ratio of boys to girls in a class is 3:2. If there are 15 boys, how many girls are there?", "8", "10", "12", "14", "B", 10, "Medium"),
        ("A shopkeeper buys a shirt for Rs200 and sells it at a 25% profit. What is the selling price?", "Rs220", "Rs240", "Rs250", "Rs270", "C", 10, "Medium"),
        ("If x² - 5x + 6 = 0, what are the values of x?", "2, 3", "1, 6", "2, 4", "3, 4", "A", 10, "Medium"),
        ("The average of 5 numbers is 20. If four numbers are 15, 18, 22, and 25, what is the fifth number?", "18", "20", "22", "24", "B", 10, "Medium"),
        ("A train travels 300 km in 5 hours. What is its average speed?", "50 km/h", "60 km/h", "70 km/h", "80 km/h", "B", 10, "Medium"),
        
        ("A person invests Rs5000 at 8% per annum compound interest for 2 years. What is the final amount?", "Rs5,832", "Rs5,800", "Rs5,950", "Rs6,000", "A", 15, "Difficult"),
        ("A rectangular field has a perimeter of 100 m and length is 30 m. What is its area?", "400 m2", "600 m2", "700 m2", "800 m2", "B", 15, "Difficult"),
        ("Two men A and B can complete a job in 12 days and 18 days respectively. Working together, how many days will they take to complete the job?", "6.5 days", "7.2 days", "8 days", "9 days", "B", 15, "Difficult"),
        ("If sin x = 3/5 and x is acute, what is the value of cos x?", "3/5", "4/5", "5/12", "5/13", "B", 15, "Difficult"),
        ("What is the probability of getting at least one head when tossing 3 coins?", "1/8", "3/8", "7/8", "5/8", "C", 15, "Difficult")
    ]
    for q in questions1:
        Question.objects.create(quiz=quiz1, question_text=q[0], option_a=q[1], option_b=q[2], option_c=q[3], option_d=q[4], correct_answer=q[5], marks=q[6], difficulty_level=q[7])

    quiz2 = Quiz.objects.create(
        title="Python Basics Quiz",
        category="Programming",
        duration=25,
        total_marks=75,
        number_of_questions=5,
        difficulty_level="Hard"
    )

    questions2 = [
        ("What is the output of this code?\nx = 10\ny = 20\nprint(x + y)", "10", "20", "30", "Error", "C", 5, "Easy"),
        ("Which of the following is a valid variable name in Python?", "2var", "var-name", "my_var", "var@name", "C", 5, "Easy"),
        ("What data type is used to store text in Python?", "int", "float", "str", "bool", "C", 5, "Easy"),
        ("What will be the output?\nfruits = ['apple', 'banana', 'cherry']\nprint(fruits[0])", "banana", "apple", "cherry", "Error", "B", 5, "Easy"),
        ("Which keyword is used to create a function in Python?", "function", "func", "def", "define", "C", 5, "Easy"),

        ("What is the output of this code?\ndef greet(name):\n    return f'Hello, {name}!'\nprint(greet('Alice'))", "Hello, Alice!", "Hello, {name}!", "greet('Alice')", "Error", "A", 10, "Medium"),
        ("What will this code print?\nnumbers = [1, 2, 3, 4, 5]\nresult = [x*2 for x in numbers]\nprint(result)", "[1, 2, 3, 4, 5]", "[2, 4, 6, 8, 10]", "[1, 4, 9, 16, 25]", "[2, 4, 6, 8, 10, 2]", "B", 10, "Medium"),
        ("What is the output?\nx = 5\nif x > 3:\n    print('Greater')\nelse:\n    print('Lesser')", "Greater", "Lesser", "Error", "Greater Lesser", "A", 10, "Medium"),
        ("Which method adds an element to the end of a list?", "insert()", "add()", "append()", "extend()", "C", 10, "Medium"),
        ("What will be the output?\nmy_dict = {'name': 'John', 'age': 25}\nprint(my_dict['name'])", "John", "age", "25", "Error", "A", 10, "Medium"),

        ("What is the output of this code?\nclass Animal:\n    def speak(self):\n        return 'Some sound'\n\nclass Dog(Animal):\n    def speak(self):\n        return 'Woof!'\n\ndog = Dog()\nprint(dog.speak())", "Some sound", "Woof!", "Error", "None", "B", 15, "Difficult"),
        ("What will this lambda function return?\nsquare = lambda x: x ** 2\nprint(square(5))", "10", "25", "5", "Error", "B", 15, "Difficult"),
        ("What does this code do?\ndef fibonacci(n):\n    if n <= 1:\n        return n\n    return fibonacci(n-1) + fibonacci(n-2)\n\nprint(fibonacci(5))", "3", "5", "8", "13", "B", 15, "Difficult"),
        ("What is the output?\ndef outer():\n    x = 10\n    def inner():\n        nonlocal x\n        x = 20\n        return x\n    inner()\n    return x\n\nprint(outer())", "10", "20", "Error", "None", "B", 15, "Difficult"),
        ("What will be printed?\ntry:\n    result = 10 / 0\nexcept ZeroDivisionError:\n    print('Cannot divide by zero')\nexcept Exception:\n    print('General error')\nfinally:\n    print('Cleanup done')", "Cannot divide by zero / Cleanup done", "General error / Cleanup done", "10", "Error", "A", 15, "Difficult")
    ]
    for q in questions2:
        Question.objects.create(quiz=quiz2, question_text=q[0], option_a=q[1], option_b=q[2], option_c=q[3], option_d=q[4], correct_answer=q[5], marks=q[6], difficulty_level=q[7])

    print("Data hydration complete! 2 Quizzes and 30 questions inserted.")

if __name__ == '__main__':
    main()
