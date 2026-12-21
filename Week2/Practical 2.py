import numpy as np

scores = np.array([
[55, 62, 71, 68],
[78, 85, 88, 90],
[45, 50, 48, 52],
[90, 92, 94, 96],
[60, 65, 70, 75]
])

# Dataframe shape
print(scores.shape)

# Average score per student
average_score = scores.mean()
print(average_score)
Average_score_per_student = np.mean(scores, axis=1)
print(Average_score_per_student)

# Average score per assessmen
Average_score_per_assesment = np.mean(scores, axis=0)
print(Average_score_per_assesment)

# Students who passed all assessments
pass_mark = 40
passed = (scores >= pass_mark).all(axis=1)
print(passed)

# Number of students who passed all assessments
passed_all = (scores >= pass_mark).all(axis=1).sum()
print("Students who passed all assessments:", passed_all)

# Students who achieved a distinction on average
distinction_students = np.where(Average_score_per_student >= 70)[0]
print("Students with distinction:")
for student in distinction_students:
    print(f"Student {student + 1}: Average = {Average_score_per_student[student]:.2f}")

# Normalisation
normalised_scores = (scores - scores.min()) / (scores.max() - scores.min())
print(normalised_scores)

# All scores above the overall mean
above_mean = scores[scores > average_score]
print("Scores above mean:", above_mean)

# Number of scores above the mean
count_above_mean = np.sum(scores > average_score)
print("Number of scores above the mean:", count_above_mean)
