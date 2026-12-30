from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QPushButton, QHBoxLayout, QMainWindow, QLineEdit
from PyQt6.QtGui import QPainter, QColor, QBrush, QPen, QFont
from PyQt6.QtCore import Qt, QRect
from functools import partial

import sys

import Engine_Start_Screen1, JSON_test, PygameEngine4

Engine_Start_Screen1.Start_screen()

print("Checkpoint")

with open("datei1.txt", "r") as dt1:
    r = dt1.read()
    dt1.close()
print("2. Checkpoint")

print(r)

x, y = JSON_test.give_data(r)


if x != None:

    print(x)

if y != None:

    print(y)

PygameEngine4.Engine(x, y)