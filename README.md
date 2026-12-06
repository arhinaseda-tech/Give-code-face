# Give-code-face

# How to Run the Python Program

To run the Grade Checker program:

1. Make sure Python is installed on your computer.
2. Download or clone the GitHub repository.
3. Open the project folder in your Python editor, such as Thonny or VS Code.
4. Open the `main.py` file.
5. Click **Run** to start the program.
6. Enter the three course scores when prompted. The program will calculate the average, display the grade for each course and show the overall result.

# Link to the Live Application

**Live App:** (https://python-web-port-lrnx.bolt.host)

# Testing the Application

The following table shows five test cases used to check the Grade Checker. The same inputs should be entered into both the Python program and the live application to confirm that they produce matching results.

| Test | Course 1 | Course 2 | Course 3 | Expected output |
|---|---:|---:|---:|---|
| 1. High scores | 85 | 75 | 90 | Average: 83.33; Grade: A |
| 2. Pass boundary | 50 | 60 | 70 | Average: 60.00; Grade: C |
| 3. Low scores | 40 | 45 | 30 | Average: 38.33; Grade: F |
| 4. Maximum scores | 100 | 100 | 100 | Average: 100.00; Grade: A |
| 5. Invalid input | -5 | 70 | 80 | Error message: Invalid score |

**Note:** These are the expected results based on the grading bands used in the program. After testing, replace or confirm the expected outputs with the actual results displayed by your Python program and live application. Make sure both versions behave the same way.



# Part 3: Final Reflection

## 1. Which parts of your Python code (calculations, conditions, input checks) can you still recognise in the app, and which disappeared or changed?

I could still recognise the calculations used to find the average score, the `if`, `elif` and `else` conditions used to assign letter grades, and the input validation rules. However, the terminal-based inputs and print statements were replaced with website input fields, buttons and visual displays.

## 2. Did the app ever give a different answer from your Python? What caused it, and how did you find out?

The app produced the same results as my Python program during testing. I discovered this by entering the same five test cases into both platforms and comparing their outputs to ensure that the calculations and grading conditions were consistent.

## 3. What did the AI add that you didn't ask for? Was any of it wrong or unnecessary?

The AI added visual elements such as colours, organised layouts, buttons and improved error messages to make the application more user-friendly. These additions improved the appearance of the website, although some decorative elements were not essential to its main purpose.

## 4. Who could actually use this app, and what would you need to change before giving it to them?

Students could use this application to calculate their course grades, check whether they passed or failed and understand their overall academic performance. Before making it publicly available, I would improve its accessibility, test it thoroughly and ensure that its grading system follows the official requirements of the institution.
