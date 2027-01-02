# https://www.hackerrank.com/challenges/nested-list/problem
# HackerRank: Nested Lists
#
# Print the names of every student with the second-lowest grade.

if __name__ == '__main__':
    students = []
    scores = []

    for _ in range(int(input())):
        name = input()
        score = float(input())
        students.append([name, score])
        if score not in scores:
            scores.append(score)

    scores.sort()
    second_lowest = scores[1]

    names = []
    for student in students:
        if student[1] == second_lowest:
            names.append(student[0])

    names.sort()
    for name in names:
        print(name)

