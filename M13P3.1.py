# -*- coding: utf-8 -*-
"""
Created on Fri Apr 10 13:09:09 2026

@author: Micha
"""



batting_stats = {"Stan": 7, "Kyle": 6, "Eric": 3, "Ken": 11, "Clyde": 9, "Tolkien": 5, "Craig": 6, "Leopald": 5, "Ike": 3, "Tweak": 4}

with open('bat_stats.txt', 'w') as f:
    f.write(str(batting_stats))

