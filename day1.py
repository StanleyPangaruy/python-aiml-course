import marimo

__generated_with = "0.15.0"
app = marimo.App(auto_download=["html"])


@app.cell(hide_code=True)
def _():
    import marimo as mo
    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    # Day 1: Python Foundations 🐍

    **Welcome to Introduction to Python & AI/ML!**

    Today we'll build a solid foundation in Python programming that will prepare you for data analysis and machine learning. By the end of today, you'll be comfortable with Python syntax, data structures, and problem-solving techniques.

    ## What We'll Cover Today:
    - **Session 1.1:** Python Fundamentals
    - **Session 1.2:** Data Structures & Problem-Solving
    - **Hands-on Exercises:** Calculator and Word Frequency Counter
    """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    ---

    # Session 1.1: Python Fundamentals

    ## How Python Works

    Python code can be run in two main ways:
    1. **Scripts (.py files)** - Code saved in files and executed all at once
    2. **Notebooks (like this one!)** - Interactive cells that can be run independently

    This Marimo notebook lets you experiment with code in real-time!
    """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    ## Variables and Data Types

    Variables store data that we can use later. Python has several built-in data types:
    """
    )
    return


@app.cell
def _():
    age = 25              # Integer
    height = 5.8          # Float (decimal number)

    # Text
    name = "Maria"        # String
    greeting = 'Hello!'   # Single or double quotes work

    # Boolean (True/False)
    is_student = True
    has_experience = False

    # Let's see what we have
    print(f"Name: {name}")
    print(f"Age: {age}")
    print(f"Height: {height}")
    print(f"Is student: {is_student}")

    # Check the type of a variable
    print(f"\nType of age: {type(age)}")
    print(f"Type of name: {type(name)}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    ### 🔧 Try It Yourself!

    Create your own variables in the cell below. Try different data types:
    """
    )
    return


@app.cell
def _(mo):
    # Your turn! Create some variables here
    # Example: my_favorite_color = "blue"

    my_favorite_color = ""  # Replace with your favorite color
    my_age = 0              # Replace with your age
    likes_python = False    # Will you like Python? 😊

    # Uncomment the lines below when you've added your values
    # print(f"My favorite color is {my_favorite_color}")
    # print(f"I am {my_age} years old")
    # print(f"I think I'll like Python: {likes_python}")

    mo.md("✏️ **Edit the variables above and run this cell to see your results!**")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    ## Control Flow: Making Decisions

    Programs need to make decisions. We use `if`, `elif`, and `else` statements:
    """
    )
    return


@app.cell
def _():
    temperature = 28  # Celsius

    if temperature > 30:
        weather_advice = "It's hot! Stay hydrated 🌞"
    elif temperature > 20:
        weather_advice = "Nice weather for a walk 🌤️"
    elif temperature > 10:
        weather_advice = "A bit cool, bring a light jacket 🧥"
    else:
        weather_advice = "Bundle up, it's cold! ❄️"

    print(f"Temperature: {temperature}°C")
    print(weather_advice)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    ## Loops: Repeating Actions

    When we need to repeat something, we use loops:
    """
    )
    return


@app.cell
def _():
    def _():
        # For loop - when you know how many times to repeat
        print("Counting to 5:")
        for i in range(1, 6):  # range(1, 6) gives us 1, 2, 3, 4, 5
            print(f"Count: {i}")

        print("\nPrinting each character in a word:")
        word = "Python"
        for letter in word:
            return print(f"Letter: {letter}")


    _()
    return


@app.cell
def _():
    # While loop - repeat as long as a condition is true
    print("Countdown:")
    countdown = 5

    while countdown > 0:
        print(f"{countdown}...")
        countdown = countdown - 1  # Same as: countdown -= 1

    print("Blast off! 🚀")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    ## Functions: Organizing Code

    Functions help us organize code into reusable pieces:
    """
    )
    return


@app.cell
def _():
    def greet_person(name, language="English"):
        """
        Greet a person in different languages

        Args:
            name (str): Person's name
            language (str): Language for greeting (default: English)

        Returns:
            str: Greeting message
        """
        if language.lower() == "spanish":
            return f"¡Hola, {name}!"
        elif language.lower() == "french":
            return f"Bonjour, {name}!"
        elif language.lower() == "tagalog":
            return f"Kumusta, {name}!"
        else:
            return f"Hello, {name}!"

    # Test our function
    print(greet_person("Ana"))
    print(greet_person("Carlos", "Spanish"))
    print(greet_person("Jean", "French"))
    print(greet_person("Jose", "Tagalog"))
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    ### 🎯 Exercise 1.1: Build a Simple Calculator

    Let's put together what we've learned! Create a calculator that can perform basic operations.
    """
    )
    return


@app.cell
def _():
    def calculator(num1, num2, operation):
        """
        Perform basic arithmetic operations

        Args:
            num1 (float): First number
            num2 (float): Second number
            operation (str): Operation (+, -, *, /)

        Returns:
            float or str: Result of operation or error message
        """
        if operation == "+":
            return num1 + num2
        elif operation == "-":
            return num1 - num2
        elif operation == "*":
            return num1 * num2
        elif operation == "/":
            if num2 != 0:
                return num1 / num2
            else:
                return "Error: Cannot divide by zero!"
        else:
            return "Error: Invalid operation. Use +, -, *, or /"

    # Test the calculator
    print("Calculator Tests:")
    print(f"10 + 5 = {calculator(10, 5, '+')}")
    print(f"10 - 3 = {calculator(10, 3, '-')}")
    print(f"4 * 7 = {calculator(4, 7, '*')}")
    print(f"15 / 3 = {calculator(15, 3, '/')}")
    print(f"10 / 0 = {calculator(10, 0, '/')}")
    return (calculator,)


@app.cell
def _(calculator, mo):
    # Interactive calculator - try your own calculations!

    # Change these values to test different calculations
    number1 = 20
    number2 = 4
    op = "/"  # Try: +, -, *, /

    result = calculator(number1, number2, op)
    print(f"{number1} {op} {number2} = {result}")

    mo.md("✏️ **Change the values above to try different calculations!**")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    ---

    # Session 1.2: Data Structures & Problem-Solving

    Now let's learn about Python's powerful data structures for organizing information.
    """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    ## Lists: Ordered Collections

    Lists store multiple items in a specific order:
    """
    )
    return


@app.cell
def _():
    def _():
        # Creating lists
        fruits = ["apple", "banana", "orange", "mango"]
        numbers = [1, 2, 3, 4, 5]
        mixed_list = ["hello", 42, True, 3.14]

        print("Fruits:", fruits)
        print("First fruit:", fruits[0])     # Index starts at 0
        print("Last fruit:", fruits[-1])     # Negative index counts from end
        print("List length:", len(fruits))

        # Adding items
        fruits.append("grape")
        print("After adding grape:", fruits)

        # Removing items
        fruits.remove("banana")
        return print("After removing banana:", fruits)


    _()
    return


@app.cell
def _():
    def _():
        # List slicing - getting parts of a list
        numbers = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

        print("Full list:", numbers)
        print("First 3 items:", numbers[:3])      # From start to index 3 (not included)
        print("Last 3 items:", numbers[-3:])     # From 3rd-to-last to end
        print("Middle items:", numbers[3:7])     # From index 3 to 7 (not included)
        return print("Every 2nd item:", numbers[::2])   # Every second item


    _()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    ## Dictionaries: Key-Value Pairs

    Dictionaries store data as key-value pairs, like a real dictionary where you look up a word (key) to find its meaning (value):
    """
    )
    return


@app.cell
def _():
    def _():
        # Creating a dictionary
        student = {
            "name": "Maria Santos",
            "age": 22,
            "major": "Agriculture",
            "grades": [88, 92, 85, 90],
            "is_enrolled": True
        }

        print("Student info:")
        print(f"Name: {student['name']}")
        print(f"Age: {student['age']}")
        print(f"Major: {student['major']}")

        # Adding new information
        student["email"] = "maria.santos@email.com"
        print(f"Email: {student['email']}")

        # Calculating average grade
        average_grade = sum(student["grades"]) / len(student["grades"])
        return print(f"Average grade: {average_grade:.1f}")


    _()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    ## List Comprehensions: Elegant Data Processing

    List comprehensions provide a concise way to create new lists based on existing data:
    """
    )
    return


@app.cell
def _():
    def _():
        # Traditional way using loops
        numbers = [1, 2, 3, 4, 5]
        squares_traditional = []

        for num in numbers:
            squares_traditional.append(num ** 2)

        print("Traditional way:", squares_traditional)

        # List comprehension - more elegant!
        squares_comprehension = [num ** 2 for num in numbers]
        print("List comprehension:", squares_comprehension)

        # With conditions
        even_squares = [num ** 2 for num in numbers if num % 2 == 0]
        return print("Even number squares only:", even_squares)


    _()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    ## String Manipulation: Working with Text

    Text processing is crucial for data analysis:
    """
    )
    return


@app.cell
def _():
    def _():
        # String methods
        text = "  Welcome to Python Programming!  "

        print(f"Original: '{text}'")
        print(f"Stripped: '{text.strip()}'")           # Remove whitespace
        print(f"Lowercase: '{text.lower()}'")
        print(f"Uppercase: '{text.upper()}'")
        print(f"Title case: '{text.title()}'")

        # Splitting and joining
        sentence = "Python is awesome for data analysis"
        words = sentence.split()  # Split into words
        print(f"\nWords: {words}")

        # Join words back with different separator
        rejoined = "-".join(words)
        print(f"Rejoined with dashes: {rejoined}")

        # String formatting
        name = "Ana"
        score = 95.7
        message = f"Congratulations {name}! Your score is {score:.1f}%"
        return print(f"\nFormatted message: {message}")


    _()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    ### 🎯 Exercise 1.2: Word Frequency Counter

    Let's build a program that counts how often each word appears in a text. This is a common task in data analysis and natural language processing!
    """
    )
    return


@app.cell
def _():
    def count_word_frequency(text):
        """
        Count the frequency of each word in a text

        Args:
            text (str): Input text to analyze

        Returns:
            dict: Dictionary with words as keys and frequencies as values
        """
        # Convert to lowercase and split into words
        words = text.lower().split()

        # Remove common punctuation
        import string
        cleaned_words = []
        for word in words:
            # Remove punctuation from each word
            cleaned_word = word.strip(string.punctuation)
            if cleaned_word:  # Only add non-empty words
                cleaned_words.append(cleaned_word)

        # Count frequencies
        word_freq = {}
        for word in cleaned_words:
            if word in word_freq:
                word_freq[word] += 1
            else:
                word_freq[word] = 1

        return word_freq

    # Test with sample text
    sample_text = """
    Python is a powerful programming language. 
    Python is easy to learn and Python is great for data analysis.
    Many students love Python because Python is versatile.
    """

    frequencies = count_word_frequency(sample_text)

    print("Word Frequencies:")
    print("-" * 30)

    # Sort by frequency (descending)
    sorted_words = sorted(frequencies.items(), key=lambda x: x[1], reverse=True)

    for word, count in sorted_words:
        print(f"{word}: {count}")
    return (count_word_frequency,)


@app.cell
def _(count_word_frequency, mo):
    def _():
        # Let's analyze a text about agriculture
        agriculture_text = """
        Agriculture is the practice of cultivating plants and livestock. 
        Agriculture was the key development in the rise of human civilization.
        Modern agriculture includes techniques like crop rotation, fertilizers, and pesticides.
        Sustainable agriculture focuses on environmental protection and food security.
        Technology in agriculture includes GPS, drones, and precision farming.
        Climate change affects agriculture through weather patterns and soil conditions.
        """

        ag_frequencies = count_word_frequency(agriculture_text)

        print("Agriculture Text Analysis:")
        print("=" * 40)
        print(f"Total unique words: {len(ag_frequencies)}")
        print(f"Total words: {sum(ag_frequencies.values())}")
        print("\nTop 10 most frequent words:")

        sorted_ag_words = sorted(ag_frequencies.items(), key=lambda x: x[1], reverse=True)

        for word, count in sorted_ag_words[:10]:
            print(f"'{word}': {count}")
        return mo.md("**Try analyzing your own text by modifying the agriculture_text variable above!**")


    _()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    ## Advanced List and Dictionary Techniques

    Let's explore some more powerful ways to work with data structures:
    """
    )
    return


@app.cell
def _():
    # Dictionary comprehension (similar to list comprehension)
    numbers = [1, 2, 3, 4, 5]

    # Create a dictionary mapping numbers to their squares
    number_squares = {num: num**2 for num in numbers}
    print("Number to square mapping:", number_squares)

    # Filter dictionary based on condition
    large_squares = {num: square for num, square in number_squares.items() if square > 10}
    print("Large squares only:", large_squares)

    # Working with nested data
    students_data = [
        {"name": "Ana", "grades": [85, 90, 88]},
        {"name": "Carlos", "grades": [92, 87, 95]},
        {"name": "Maria", "grades": [88, 91, 89]}
    ]

    # Calculate average grades using list comprehension
    student_averages = [
        {
            "name": student["name"], 
            "average": sum(student["grades"]) / len(student["grades"])
        }
        for student in students_data
    ]

    print("\nStudent averages:")
    for student in student_averages:
        print(f"{student['name']}: {student['average']:.1f}")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    ---

    ## 🎉 Congratulations! Day 1 Complete!

    ### What You've Learned Today:

    **Python Fundamentals:**
    - ✅ Variables and data types
    - ✅ Control flow (if/elif/else)
    - ✅ Loops (for and while)
    - ✅ Functions and modular code
    - ✅ Built a working calculator

    **Data Structures & Problem-Solving:**
    - ✅ Lists and list operations
    - ✅ Dictionaries for key-value data
    - ✅ List and dictionary comprehensions
    - ✅ String manipulation techniques
    - ✅ Built a word frequency counter

    ### 🏠 Practice Exercises for Tonight:

    1. **Modify the calculator** to handle more operations (power, square root)
    2. **Enhance the word counter** to ignore common words like "the", "and", "is"
    3. **Create a gradebook** that stores student names and grades, then calculates class average
    4. **Write a function** that finds the longest word in a sentence

    ### 🔜 Coming Tomorrow (Day 2):
    - Working with files (CSV, Excel, JSON)
    - NumPy for numerical computing
    - Pandas for data analysis
    - Data visualization with Matplotlib

    **Great job today! You're well on your way to becoming a Python programmer! 🚀**
    """
    )
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(
        r"""
    ### 📝 Quick Self-Check Questions:

    Before moving on, make sure you can answer these:

    1. What's the difference between a list and a dictionary?
    2. How do you add an item to a list? To a dictionary?
    3. What does `range(5)` give you?
    4. How would you get the last item in a list called `my_list`?
    5. What's the advantage of using list comprehensions?

    If you're unsure about any of these, review the relevant sections above!
    """
    )
    return


if __name__ == "__main__":
    app.run()
