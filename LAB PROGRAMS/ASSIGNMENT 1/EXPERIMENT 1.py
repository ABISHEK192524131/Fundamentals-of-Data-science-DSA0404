
import numpy as np

student_scores = np.array([
    [85, 90, 78, 88],
    [76, 82, 91, 80],
    [92, 88, 85, 90],
    [80, 75, 89, 84]
])

subjects = ["Math", "Science", "English", "History"]

average_scores = np.mean(student_scores, axis=0)

highest_index = np.argmax(average_scores)

print("Student Scores:")
print(student_scores)

print("\nAverage Score of Each Subject:")

for i in range(4):
    print(subjects[i], ":", average_scores[i])

print("\nSubject with Highest Average Score:", subjects[highest_index])
print("Highest Average:", average_scores[highest_index])
