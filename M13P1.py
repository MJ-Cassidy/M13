# -*- coding: utf-8 -*-
"""
Created on Mon Apr  6 13:44:16 2026

@author: Micha
"""

students = {"Mike": 89, "Nat": 92, "Arien": 76, "Luke": 84, "Jack": 97, "Tom": 85, "Chuck": 72, "Jane": 64, "Cate": 58}

print("Student | Grade")

total = 0

for name, grade in students.items():
    print(name, grade)
    total += grade
    
count = len(students)
avg = total / count

print(f"\nClass average: {avg:.2f}")