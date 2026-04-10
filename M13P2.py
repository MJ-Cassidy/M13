# -*- coding: utf-8 -*-
"""
Created on Thu Apr  9 18:41:24 2026

@author: Micha
"""

students = {"Mike": [89, 79, 94],
            "Nat": [92, 84, 98], 
            "Arien": [76, 83, 79],
            "Luke": [84, 87, 86], 
            "Jack": [97, 56, 100], 
            "Tom": [85, 80, 90], 
            "Chuck": [72, 65, 75], 
            "Jane": [64, 100, 95],
            "Cate": [58, 35, 78]}

print("Student | Total Grade")


total_1 = 0
total_2 = 0
total_3 = 0

total = 0

def compute_avg(students):
    averages = {}
    for name, grade in students.items():
        avg = sum(grade) / len(grade)
        averages[name] = avg
    return averages

for name, grade in students.items():
    total_1 += grade[0]
    total_2 += grade[1]
    total_3 += grade[2]


student_avg = compute_avg(students)

class_avg_1 = total_1 / len(students)
class_avg_2 = total_2 / len(students)
class_avg_3 = total_3 / len(students)

for name, grade in student_avg.items():
    total += grade
    
class_avg = total / len(students)

for name, avg in student_avg.items(): 
    print(name, f"{avg: .2f}")
    
print(f'\nTest 1 class average: {class_avg_1: .2f}')
print(f'Test 2 class average: {class_avg_2: .2f}')
print(f'Test 3 class average: {class_avg_3: .2f}')

print(f'\nAverage final grade in class: {class_avg: .2f}')


