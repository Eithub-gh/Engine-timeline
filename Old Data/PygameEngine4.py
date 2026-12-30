from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QPushButton, QHBoxLayout, QMainWindow, QLineEdit
from PyQt6.QtGui import QPainter, QColor, QBrush, QPen, QFont
from PyQt6.QtCore import Qt, QRect
from functools import partial
import JSON_test
import json

import sys

# This program is the engine program and a subprogram of the host program



def Engine(data, JS_base):

    def search(location, object):

        for key, value in location.items():

            if key == object:

                return value

    def append_to_layout(location, layout, type):

        if type[0] == "button":


            for i in location:

                button = QPushButton(i)
                button.clicked.connect(partial(type[1], i))

                layout.addWidget(button)

            return layout

        else:

            for i in location:

                if isinstance(i, str):

                    label = QLabel(i)

                    layout.addWidget(label)

                else:

                    edit = QLineEdit()
                    edit.setPlaceholderText(i)

                    type[2].append(edit)
                    layout.addWidget(edit)

            return layout, type[2]





    class value_Window(QWidget):
        def __init__(self, parent, location):

            super().__init__()

            self.parent = parent

            self.layout = QVBoxLayout()

            self.flag = location

            self.return_dictionary = {}

            if self.flag == "1.Layer":

                x = search(self.parent.known_objects, "Container")

                print(x)

                label = QLabel("Container")

                self.layout.addWidget(label)

                self.layout = append_to_layout(x, self.layout, ["button", self.next])


            else:

                temp = []

                for key, value in self.parent.known_objects.items():

                    if isinstance(value):

                        temp.append(key)

                self.layout = append_to_layout(temp, self.layout, ["button", self.next])

            self.setLayout(self.layout)

        def next(self, arguments):

            if self.flag == "1.Layer":

                self.return_dictionary[arguments] = {}
                self.parent.button_used_3_return(self.return_dictionary)

            else:

                pass




    class MainWindow(QMainWindow):
        def __init__(self, data, JS_Base):
            # This Window creates the menu of the engine
            super().__init__()

            print("initialize")


            if data is not None:

                with open(data, "r") as data1:

                    self.known_objects  = json.load(data1)


            else:

                with open("Engine_Data.json", "r") as data1:

                    self.known_objects = json.load(data1)

            for key, value in self.known_objects.items():

                self.known_objects = value

            if JS_Base is not None:

                with open(JS_Base, "r") as data1:

                    self.data1 = json.load(data1)

            else:

                self.data1  = {}

            self.temporary = []

            if self.data1 != {}:

                if len(self.data1) <= 4:

                    x = 0

                    for key, value in self.data1.items():

                        button = QPushButton(key)
                        y = "button" + str(x)
                        button.clicked.connect(partial(self.use_def, x))

                        setattr(self, y, button)
                        self.temporary.append(getattr(self, y))

                        x += 1

            print(self.known_objects)

            self.memory = None

            self.x = 0
            self.y = 0

            self.setWindowTitle("Engine")

            self.widget = QWidget()
            self.widget.setMaximumWidth(80) # Makes the Menu a little bit nicer
            self.widget1 = QWidget()
            self.widget1.setMinimumSize(100, 200) #
            self.container = QWidget() # The container is the central widget, which "holds" widget and widget1
            self.widget2 = QWidget()
            self.widget2.setMinimumSize(200, 200) # Is used for editing
            self.layout = QVBoxLayout() # This layout and layout2 are used layouts for the actual widgets
            self.layout2 = QVBoxLayout()
            self.layout4 = QVBoxLayout() # This layout is used for editing
            self.layout5 = QVBoxLayout() # This layout is used for sub-objects

            for i in self.temporary:

                self.layout2.addWidget(i)

            self.layout3 = QHBoxLayout() # This layout is used for the -> container

            self.button = QPushButton("Play") # This button runs your program
            self.button__2 = QPushButton("Delete") # If this button is turned on you can delete objects
            self.button__3 = QPushButton("New") # Creates new objects

            self.button.clicked.connect(self.button_used)
            self.button__2.clicked.connect(self.button_used_2)
            self.button__3.clicked.connect(self.button_used_3)

            self.layout.addWidget(self.button)
            self.layout.addWidget(self.button__2)
            self.layout.addWidget(self.button__3)
            self.widget1.setLayout(self.layout2)
            self.layout4.addWidget(self.widget2)
            self.layout3.addWidget(self.widget)
            self.layout3.addWidget(self.widget1)
            self.layout3.addLayout(self.layout4)

            self.widget.setLayout(self.layout)

            self.container.setLayout(self.layout3)

            self.setCentralWidget(self.container)
            self.container.setMinimumSize(400, 300) # Is used to prevent the case of setting the widget too small

            self.AnotherWindow = None

            self.location = [0, 3]

            self.temporaryobj = []
            self.use = 0
            self.button_1 = None
            self.button_2 = None
            self.del_create = None

        def button_used(self): # Button for "Play"

            pass

        def button_used_2(self): # Button for "Delete"

            self.del_create = "delete"
            print("delete")

        def button_used_3(self): # Button for "New"

            self.del_create = "create"

            if self.data1 == {}:

                self.AnotherWindow = value_Window(self, "1.Layer")

            elif isinstance(self.use, list):

                self.AnotherWindow = value_Window(self, [])

            else:

                self.AnotherWindow = value_Window(self, "1.Layer")

            self.AnotherWindow.show()

        def button_used_4(self):

            pass

        def button_used_3_return(self, return_dictionary):

            self.AnotherWindow.hide()
            self.AnotherWindow = None

            print(return_dictionary)

            self.objects(return_dictionary)


        def objects(self, arguments): # Gives widget1 the objects, which are saved in the use var

            print("entering optional function")
            print("arguments")

            if arguments != "Continue":

                if self.del_create != "delete":

                    if arguments != 0 and arguments != "Edit":

                        arguments = list(arguments.items())

                        print(arguments)

                        if self.data1 == {}:


                            self.data1 = list(self.data1.items())
                            self.data1.append(arguments[0])
                            self.data1 = dict(self.data1)
                            self.x = 0


                        else:

                            x = 0

                            print("check")

                            for key, value in self.data1.items():

                                print(key)
                                print(arguments[0][0])

                                if key == arguments[0][0]:

                                    print("plus one")

                                    x += 1

                                elif key.split("_")[0] == arguments[0][0]:

                                    x += 1



                            if x != 0:

                                new_arguments = [None, arguments[0][1]]
                                new_arguments[0] = arguments[0][0] + "_" + str(x)
                                arguments = new_arguments

                            else:

                                arguments = arguments[0]

                            print(arguments)

                            self.data1 = list(self.data1.items())
                            self.data1.insert(self.use + 1, arguments)
                            self.data1 = dict(self.data1)

                else:

                    print(self.data1[self.use])

                    del self.data1[self.use]

                    if self.data1 == {}:
                        self.use = 0

                    elif self.use != 0:
                        self.use -= 1

                    self.x = 0

                if arguments == "Edit":

                    if isinstance(self.use, int):

                        self.data1 = list(self.data1)

                        if self.data1[self.use][1] != {}



            if len(self.data1) > 4:



                start = self.location[0]
                end = self.location[1]
                print(str(start) + "   " + str(end))
                self.temporary = [key for key in self.data1 if start <= list(self.data1.keys()).index(key) <= end]
                self.temporaryobj = []

            else:

                print("all")
                start = 0
                end = len(self.data1)
                self.temporary = [key for key in self.data1]
                self.temporaryobj = []

            print("creating buttons")

            for offset, item in enumerate(self.temporary):

                print(item)

                y = "button" + str(self.y)
                print(y)

                try:

                    delattr(self, y)

                except AttributeError:

                    pass

                current = start + offset

                item1 = " ".join(item)
                button = QPushButton(item1)
                button.clicked.connect(partial(self.use_def, current))


                setattr(self, y , button)
                self.temporaryobj.append(getattr(self, y))
                self.y += 1

            self.y = 0


            print("rendering and setting")

            self.setWindowTitle("Engine")

            print(self.data1)

            self.widget = QWidget()
            self.widget.setMaximumWidth(80)  # Makes the Menu a little bit nicer
            self.widget1 = QWidget()
            self.widget1.setMinimumSize(100, 200)  #
            self.container = QWidget()  # The container is the central widget, which "holds" widget and widget1

            self.widget2 = QWidget()

            if object == "Edit":

                self.widget2.setLayout(self.layout4)

            else:

                self.widget2.setMinimumSize(100, 100)

            self.layout = QVBoxLayout()  # This layout and layout2 are used layouts for the actual widgets
            self.layout2 = QVBoxLayout()
            self.layout3 = QHBoxLayout()  # This layout is used for the -> container

            self.button = QPushButton("Play")  # This button runs your program
            self.button__2 = QPushButton("Delete")  # If this button is turned on you can delete objects
            self.button__3 = QPushButton("New")  # Creates new objects

            self.button.clicked.connect(self.button_used)
            self.button__2.clicked.connect(self.button_used_2)
            self.button__3.clicked.connect(self.button_used_3)

            self.button_2 = QPushButton("Go back")
            self.button_2.clicked.connect(self.back)
            self.layout2.addWidget(self.button_2)

            print("appending buttons")

            for i in self.temporaryobj:

                self.layout2.addWidget(i)

            self.button_1 = QPushButton("Continue")
            self.button_1.clicked.connect(self.Continue)
            self.layout2.addWidget(self.button_1)


            self.layout.addWidget(self.button)
            self.layout.addWidget(self.button__2)
            self.layout.addWidget(self.button__3)


            self.layout3.addWidget(self.widget)
            self.layout3.addWidget(self.widget1)
            self.layout3.addWidget(self.widget2)

            self.widget.setLayout(self.layout)
            self.widget1.setLayout(self.layout2)

            self.container.setLayout(self.layout3)

            self.setCentralWidget(self.container)
            self.container.setMinimumSize(400, 300)
            self.AnotherWindow = None
            self.temporary = []

            print(self.location)

            print("the end")

        def Continue(self):

            print(len(self.data1))

            if len(self.data1) > self.location[1] and len(self.data1) - self.location[1] > 4:
                self.location[1] += 4
                self.location[0] +=4

                self.objects("Continue")

            elif len(self.data1) > self.location[1]:

                temp = self.location[1]

                self.location[1] += len(self.data1) - temp
                self.location[0] += len(self.data1) - temp

                self.objects("Continue")

        def back(self):

            if self.location != [0, 3]:

                if len(self.data1) - 4 < 4:

                    self.location = [0, 3]
                    self.objects("Continue")

                else:

                    self.location[0] -= 4
                    self.location[1] -=4

        def use_def(self, used):

            print(str(used))

            if isinstance(used, list) and self.use == used and self.del_create != "delete":

                self.objects("Edit")

            elif isinstance(used, list):

                self.use = used

            elif self.use == used and self.del_create != "delete":

                self.objects("Edit")

            elif isinstance(self.use, list):

                self.use = used

                self.objects("Continue")

            else:

                self.use = used

            if self.del_create == "delete":

                print("deleting...")

                self.objects(used)

        def edit(self):


            for key, value in self.data1.items():

                x = 0

                if x != 0:

                    value = self.memory[x]

                x += 1

            self.objects(self.use, 0, self.location)



    app = QApplication([])
    window = MainWindow(data, JS_base)
    window.show()
    app.exec()