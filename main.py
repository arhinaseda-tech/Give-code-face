text = "welcome to Grade checker"
formatted_title = text.title()

print(formatted_title)

score1 = float(input("Enter your first course score: "))
score2 = float(input("Enter your second course score: "))
score3 = float(input("Enter your third course score: "))

if score1 < 0 or score1 > 100:
    print("Invalid score! Please enter a score between 0 and 100.")

if score2 < 0 or score2 > 100:
    print("Invalid second course score! Enter a score between 0 and 100.")

if score3 < 0 or score3 > 100:
    print("Invalid third course score! Enter a score between 0 and 100.")

if (score1 >= 0 and score1 <= 100) and (score2 >= 0 and score2 <= 100) and (score3 >= 0 and score3 <= 100):
    print("All scores are valid!")

if (score1 >= 0 and score1 <= 100) and (score2 >= 0 and score2 <= 100) and (score3 >= 0 and score3 <= 100):
    average = (score1 + score2 + score3) / 3

    print("Your average score is:", average)

if score1 >= 80:
    grade1 = "A"
elif score1 >= 70:
    grade1 = "B"
elif score1 >= 60:
    grade1 = "C"
elif score1 >= 50:
    grade1 = "D"
else:
    grade1 = "F"
if score2 >= 80:
    grade2 = "A"
elif score2 >= 70:
    grade2 = "B"
elif score2 >= 60:
    grade2 = "C"
elif score2 >= 50:
    grade2 = "D"
else:
    grade2 = "F"
if score3 >= 80:
    grade3 = "A"
elif score3 >= 70:
    grade3 = "B"
elif score3 >= 60:
    grade3 = "C"
elif score3 >= 50:
    grade3 = "D"
else:
    grade3 = "F"

if score1 >= 50:
    result1 = "Pass"
else:
    result1 = "Fail"

if score2 >= 50:
    result2 = "Pass"
else:
    result2 = "Fail"


if score3 >= 50:
    result3 = "Pass"
else:
    result3 = "Fail"
print("Course 1 Grade:", grade1)
print("Course 2 Grade:", grade2)
print("Course 3 Grade:", grade3)

if score1 >= 50 and score2 >= 50 and score3 >= 50:
    print("You passed all three courses!")
else:
    print("You failed at least one course.")

if average >= 80:
    verdict = "Excellent"
elif average >= 70:
    verdict = "Very Good"
elif average >= 60:
    verdict = "Good"
elif average >= 50:
    verdict = "Pass"
else:
    verdict = "Needs Improvement"

print("Overall Academic Verdict:", verdict)
