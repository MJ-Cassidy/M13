# -*- coding: utf-8 -*-
"""
Created on Fri Apr 10 15:16:37 2026

@author: Micha
"""

#execute M13P3.1 before running this program to create the file used

players = {}
import ast

with open('bat_stats.txt', 'r') as file:
    content = file.read()
    players = ast.literal_eval(content)

print("Player Name | Player Batting Average")

for name, avg in players.items():
    print(name, avg)