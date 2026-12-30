from typing import cast

from PyQt6.QtWidgets import QApplication, QTabWidget, QWidget, QLabel, QPushButton, QHBoxLayout, QVBoxLayout, QMainWindow, QLineEdit, QScrollArea, QTextEdit, QTabWidget
from PyQt6.QtCore import Qt
from functools import partial
import json
import os, stat
import copy
from PyQt6.QtGui import QFontDatabase


def engon_engine(data, datatext):

    print(datatext)

    class main_object(QMainWindow):
        def __init__(self, data, datatext):

            super().__init__()


            self.data = [data]
            self.open_data = data
            self.datatext = [datatext]

            self.open_object = None

            self.button = QPushButton("New")
            self.button12 = QPushButton("Old")
            self.button1 = QPushButton("Save")
            self.button2 = QPushButton("Export")
            self.button3 = QPushButton("Convert")

            self.button4 = QPushButton("Import")
            self.button5 = QPushButton("Objects")
            self.button6 = QPushButton("Functions")
            self.button7 = QPushButton("Main")
            self.button8 = QPushButton("Full Code")

            self.button.clicked.connect(partial(self.open_new_instance, "new"))
            self.button12.clicked.connect(partial(self.open_new_instance, "old"))
            self.button1.clicked.connect(self.save)
            self.button2.clicked.connect(self.export)
            self.button3.clicked.connect(self.convert)
            self.button4.clicked.connect(self.give_import)
            self.button5.clicked.connect(partial(self.give_instances, 0))
            self.button6.clicked.connect(partial(self.give_instances, 1))
            self.button7.clicked.connect(partial(self.give_instances, 2))
            self.button8.clicked.connect(partial(self.show_text, None))

            self.layout = QHBoxLayout()
            self.layout1 = QVBoxLayout()
            self.layout2 = QVBoxLayout()
            self.layout3 = QHBoxLayout()
            self.layout4 = QVBoxLayout()
            self.layout5 = QVBoxLayout()

            button = QPushButton(self.open_data)

            self.scroll = QScrollArea()
            self.scroll.setWidgetResizable(True)

            self.tab = QTabWidget()

            self.text = QTextEdit()
            self.text.setAcceptRichText(False)
            self.text.setLineWrapMode(QTextEdit.LineWrapMode.NoWrap)

            font = QFontDatabase.systemFont(QFontDatabase.SystemFont.FixedFont)
            self.text.setFont(font)

            self.widget = QWidget()
            self.widget1 = QWidget()
            self.widget2 = QWidget()
            self.widget3 = QWidget()

            self.layout.addWidget(self.button)
            self.layout.addWidget(self.button12)
            self.layout.addWidget(self.button1)
            self.layout.addWidget(self.button2)
            self.layout.addWidget(self.button3)

            self.layout1.addWidget(button)
            self.layout1.addLayout(self.layout)
            self.layout1.addWidget(self.button4)
            self.layout1.addWidget(self.button5)
            self.layout1.addWidget(self.button6)
            self.layout1.addWidget(self.button7)
            self.layout1.addWidget(self.button8)

            self.edit = QLineEdit()

            self.widget.setLayout(self.layout1)

            self.setCentralWidget(self.widget)

        def give_import(self):

            self.layout2 = QVBoxLayout()
            self.widget1 = QWidget()

            self.scroll = QScrollArea()
            self.scroll.setWidgetResizable(True)

            self.layout2.addWidget(QLabel("Import"))

            print(self.datatext[0])

            for i in self.datatext[0][4]:

                button = QPushButton(i)

                self.layout2.addWidget(button)

            button = QPushButton("Add new instance")
            button.clicked.connect(self.add_import)

            button1 = QPushButton("Return")
            button1.clicked.connect(self.initialize)

            self.layout2.addWidget(button)
            self.layout2.addWidget(button1)

            self.widget1.setLayout(self.layout2)

            self.scroll.setWidget(self.widget1)

            self.setCentralWidget(self.scroll)

        def add_import(self):

            self.layout3 = QVBoxLayout()

            self.edit = QLineEdit()
            self.edit.setPlaceholderText("Enter another data:")

            self.button = QPushButton("Go back")
            self.button1 = QPushButton("Enter")

            self.button.clicked.connect(partial(self.give_import))
            self.button1.clicked.connect(partial(self.arrange_import))

            self.widget = QWidget()

            self.layout3.addWidget(self.edit)
            self.layout3.addWidget(self.button)
            self.layout3.addWidget(self.button1)

            self.widget.setLayout(self.layout3)
            self.setCentralWidget(self.widget)

        def arrange_import(self):

            self.datatext[0][4].append(self.edit.text())
            self.give_import()

        def give_instances(self, index):

            self.layout2 = QVBoxLayout()
            self.widget1 = QWidget()

            print("give_instances")
            print(self.datatext[0][2])

            self.scroll = QScrollArea()
            self.scroll.setWidgetResizable(True)

            if index == 2:

                print("2")

                if self.datatext[0][2] != {}:

                    print("Not empty")

                    for key, value in self.datatext[0][2].items():

                        button = QPushButton(key)
                        button.clicked.connect(partial(self.show_text, [index, key]))

                        self.layout2.addWidget(button)

                else:

                    print("empty")

                    button = QPushButton("Add new Instance")
                    button.clicked.connect(partial(self.instancing, index))

                    self.layout2.addWidget(button)

            else:

                try:

                    print("not two")

                    for key, value in self.datatext[0][index].items():

                        button = QPushButton(key)

                        button.clicked.connect(partial(self.show_text, [index, key]))

                        self.layout2.addWidget(button)

                except ValueError:

                    self.layout2.addWidget(QLabel("No Objects yet..."))

                button = QPushButton("Add new Instance")
                button.clicked.connect(partial(self.instancing, index))

                self.layout2.addWidget(button)

            button = QPushButton("Go back")
            button.clicked.connect(self.initialize)

            self.layout2.addWidget(button)

            self.widget1.setLayout(self.layout2)

            self.scroll.setWidget(self.widget1)

            self.setCentralWidget(self.scroll)

        def instance_instances(self, mode):

            z = self.edit.text()

            print(z)

            self.layout4 = QVBoxLayout()
            self.widget2 = QWidget()

            try:

                with open("Data.json", "r") as data:

                    m = json.load(data)

            except FileNotFoundError:

                button = QPushButton("This file does not exist!")
                button.clicked.connect(partial(self.give_instances, mode))

                self.layout4.addWidget(button)

                self.widget2.setLayout(self.layout4)

                self.setCentralWidget(self.widget2)

            else:

                try:

                    x = m["class"]
                    y = m["function"]

                except KeyError:

                    button = QPushButton("This is the wrong format!")
                    button.clicked.connect(partial(self.give_instances, mode))

                    self.layout4.addWidget(button)

                    self.widget2.setLayout(self.layout4)

                    self.setCentralWidget(self.widget2)

                else:

                    if mode == 0:

                        for key, value in x.items():

                            button = QPushButton(key)
                            button.clicked.connect(partial(self.write_in_instance, value, mode, z))

                            self.layout4.addWidget(button)
                    else:

                        for key, value in y.items():

                            button = QPushButton(key)
                            button.clicked.connect(partial(self.write_in_instance, value, mode, z))

                            self.layout4.addWidget(button)

                    self.widget2.setLayout(self.layout4)
                    self.setCentralWidget(self.widget2)


        def write_in_instance(self, text, mode, x):

            print(text)

            if x == "":

                self.instancing(mode)

            elif x == "main":

                self.datatext[0][mode[0]][mode[1]] += "\n" + "    "
                self.datatext[0][mode[0]][mode[1]] += text
                self.show_text(mode)

            elif x is None:

                temp = text.format(self.edit.text())
                self.datatext[0][mode[0]][mode[1]] += temp
                self.show_text(mode)

            else:

                self.datatext[0][mode][x] = text.format(x)
                self.give_instances(mode)


        def instancing(self, mode):

            self.layout3 = QVBoxLayout()

            self.edit = QLineEdit()
            self.edit.setPlaceholderText("Enter another data:")

            self.button = QPushButton("Go back")
            self.button1 = QPushButton("Enter")


            self.button.clicked.connect(partial(self.give_instances, mode))
            self.button1.clicked.connect(partial(self.instance_instances, mode))

            self.widget = QWidget()

            self.layout3.addWidget(self.edit)
            self.layout3.addWidget(self.button)
            self.layout3.addWidget(self.button1)

            self.widget.setLayout(self.layout3)
            self.setCentralWidget(self.widget)

        def show_text(self, arguments):

            self.layout3 = QVBoxLayout()
            self.widget2 = QWidget()

            self.layout4 = QVBoxLayout()
            self.widget3 = QWidget()

            self.text = QTextEdit()

            if arguments is None:

                copy1 = copy.deepcopy(self.datatext[0])
                del copy1[3]
                y = copy1.pop(3)
                copy1.insert(0, y)


                x = 0

                temp = ""

                for i in copy1:

                    if x == 0:

                        t = 0

                        for i in copy1[0]:

                            if t == 0:

                                temp += i

                            else:

                                temp += " ,"
                                temp += i

                            t += 1
                    else:

                        if len(i) != 0:

                            for key, value in i.items():

                                if x == 0:

                                    temp += value

                                else:

                                    temp += "\n"
                                    temp += value


                    x += 1

                print(self.datatext[0])
                self.datatext[0][3] = [temp]

                button = QPushButton("Return")
                button.clicked.connect(self.initialize)

                self.layout3.addWidget(button)
                self.layout3.setContentsMargins(0, 0, 0, 0)

                self.widget2.setLayout(self.layout3)

                self.text.setReadOnly(True)

                self.layout4.addWidget(self.text)

                viewport_layout = QVBoxLayout(self.text.viewport())
                viewport_layout.addWidget(self.widget2, alignment=Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignRight)

                self.text.setPlainText(self.datatext[0][3][0])

                self.widget3.setLayout(self.layout4)

                self.setCentralWidget(self.widget3)

            elif isinstance(arguments, list):


                self.button = QPushButton("Delete Instance")
                self.button2 = QPushButton("Return")
                self.button3 = QPushButton("Save Text")
                self.button4 = QPushButton("+")

                self.button.clicked.connect(partial(self.delete_instance, arguments))
                self.button2.clicked.connect(self.initialize)
                self.button3.clicked.connect(partial(self.save_text, arguments))
                self.button4.clicked.connect(partial(self.plus_possibilities, arguments))


                self.layout3.addWidget(self.button)
                self.layout3.addWidget(self.button2)
                self.layout3.addWidget(self.button3)
                self.layout3.addWidget(self.button4)

                self.layout3.setContentsMargins(0, 0, 0, 0)

                self.widget2.setLayout(self.layout3)
                self.widget2.adjustSize()

                self.layout4.addWidget(self.text)

                viewport_layout = QVBoxLayout(self.text.viewport())
                viewport_layout.addWidget(self.widget2, alignment=Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignRight)

                self.open_object = arguments

                self.text.setPlainText(self.datatext[0][arguments[0]][arguments[1]])

                self.widget3.setLayout(self.layout4)

                self.setCentralWidget(self.widget3)

        def plus_possibilities(self, index):

            print(index)

            self.layout4 = QVBoxLayout()
            self.layout5 = QVBoxLayout()
            self.widget3 = QWidget()


            try:

                with open("Data.json", "r") as data:

                    m = json.load(data)

            except FileNotFoundError:

                button = QPushButton("This file does not exist!")
                button.clicked.connect(partial(self.show_text, index))

                self.layout4.addWidget(button)

                self.widget3.setLayout(self.layout4)

                self.setCentralWidget(self.widget3)

            else:

                try:

                    x = m["plus_possibilities1"]
                    y = m["plus_possibilities2"]

                except KeyError:

                    button = QPushButton("This is the wrong format!")
                    button.clicked.connect(partial(self.show_text, index))

                    self.layout4.addWidget(button)

                    self.widget3.setLayout(self.layout4)

                    self.setCentralWidget(self.widget3)

                else:

                    if index[0] == 0:

                        temp = x

                    else:

                        temp = y

                    if index[0] == 2:

                        print("Entering main")
                        print(self.datatext[0])

                        for key, value in self.datatext[0][0].items():

                            print("Key is: " + key)

                            button = QPushButton(key)
                            button.clicked.connect(partial(self.write_in_instance, key, index, "main"))

                            self.layout4.addWidget(button)

                        for key, value in self.datatext[0][1].items():

                            print("key is: " + key)

                            button = QPushButton(key)
                            button.clicked.connect(partial(self.write_in_instance, key, index, "main"))

                            self.layout4.addWidget(button)

                    for key, value in temp.items():

                        button = QPushButton(key)
                        button.clicked.connect(partial(self.set_statements, value, index))

                        self.layout4.addWidget(button)

                    button = QPushButton("Go back")
                    button.clicked.connect(partial(self.show_text, index))

                    self.layout4.addWidget(button)

                    self.widget3.setLayout(self.layout4)
                    self.setCentralWidget(self.widget3)

        def set_statements(self, value, index):

            self.widget2 = QWidget()

            self.edit = QLineEdit()

            self.button = QPushButton("Continue")
            self.button.clicked.connect(partial(self.write_in_instance, value, index, None))

            self.layout5.addWidget(self.edit)
            self.layout5.addWidget(self.button)

            self.widget2.setLayout(self.layout5)
            self.setCentralWidget(self.widget2)


        def delete_instance(self, arguments):

            del self.datatext[0][arguments[0]][arguments[1]]

            self.initialize()

        def initialize(self):

            self.open_object = None

            self.button = QPushButton("New")
            self.button12 = QPushButton("Old")
            self.button1 = QPushButton("Save")
            self.button2 = QPushButton("Export")
            self.button3 = QPushButton("Convert")

            self.button4 = QPushButton("Import")
            self.button5 = QPushButton("Objects")
            self.button6 = QPushButton("Functions")
            self.button7 = QPushButton("Main")
            self.button8 = QPushButton("Full Code")

            self.button.clicked.connect(partial(self.open_new_instance, "new"))
            self.button12.clicked.connect(partial(self.open_new_instance, "old"))
            self.button1.clicked.connect(self.save)
            self.button2.clicked.connect(self.export)
            self.button3.clicked.connect(self.convert)
            self.button4.clicked.connect(self.give_import)
            self.button5.clicked.connect(partial(self.give_instances, 0))
            self.button6.clicked.connect(partial(self.give_instances, 1))
            self.button7.clicked.connect(partial(self.give_instances, 2))
            self.button8.clicked.connect(partial(self.show_text, None))

            self.layout = QHBoxLayout()
            self.layout1 = QVBoxLayout()
            self.layout2 = QVBoxLayout()
            self.layout3 = QHBoxLayout()
            self.layout4 = QVBoxLayout()
            self.layout5 = QHBoxLayout()


            self.scroll = QScrollArea()
            self.scroll.setWidgetResizable(True)

            self.scroll1 = QScrollArea()
            self.scroll1.setWidgetResizable(True)

            x = 0

            for i in self.data:

                if x != 0:

                    button = QPushButton(i)
                    button.clicked.connect(partial(self.arrange_new_instance, [i]))

                else:

                    button = QPushButton(i)

                self.layout5.addWidget(button)

                x += 1

            self.widget = QWidget()
            self.widget1 = QWidget()
            self.widget2 = QWidget()
            self.widget3 = QWidget()

            self.widget1.setLayout(self.layout5)

            self.scroll1.setWidget(self.widget1)

            self.text = QTextEdit()
            self.text.setAcceptRichText(False)
            self.text.setLineWrapMode(QTextEdit.LineWrapMode.NoWrap)

            font = QFontDatabase.systemFont(QFontDatabase.SystemFont.FixedFont)
            self.text.setFont(font)


            self.layout.addWidget(self.button)
            self.layout.addWidget(self.button12)
            self.layout.addWidget(self.button1)
            self.layout.addWidget(self.button2)

            self.layout1.addWidget(self.scroll1)
            self.layout1.addLayout(self.layout)
            self.layout1.addWidget(self.button4)
            self.layout1.addWidget(self.button5)
            self.layout1.addWidget(self.button6)
            self.layout1.addWidget(self.button7)
            self.layout1.addWidget(self.button8)

            self.widget.setLayout(self.layout1)

            self.setCentralWidget(self.widget)


        def open_new_instance(self, mode):


            self.edit = QLineEdit("Enter another data:")
            self.button = QPushButton("Go back")
            self.button1 = QPushButton("Enter")

            self.button.clicked.connect(self.initialize)
            self.button1.clicked.connect(partial(self.arrange_new_instance, [None, mode]))


            self.layout2.addWidget(self.edit)
            self.layout2.addWidget(self.button)
            self.layout2.addWidget(self.button1)

            self.widget3.setLayout(self.layout2)
            self.setCentralWidget(self.widget3)

        def arrange_new_instance(self, option):

            print(option)

            if option[0] is None:

                x = self.edit.text().split(".")

                print(x)

                if x[-1] != "json":

                    self.open_new_instance(option[1])

                elif self.edit.text() in self.data:

                    y = self.datatext[self.data.index(self.edit.text())]

                    del self.datatext[self.data.index(self.edit.text())]

                    self.datatext.insert(0, y)

                    self.data.remove(self.edit.text())
                    self.data.insert(0, self.edit.text())

                    self.open_data = self.edit.text()


                    with open(self.edit.text(), "w") as data:

                        data.close()

                    self.initialize()

                else:

                    if option[1] == "old":

                        try:

                            with open(self.edit.text(), "r") as data2:

                                y = json.load(data2)

                            text = [y["Objects"], y["Functions"], y["Main"], y["Full Code"], y["Import"]]

                            self.datatext.insert(0, text)

                        except KeyError:

                            self.open_new_instance(option[1])

                    else:

                        print("new data")

                        with open(self.edit.text(), "w") as data3:

                            data3.close()

                        s = [{}, {}, {}, [], []]

                        self.datatext.insert(0, s)

                    self.data.insert(0, self.edit.text())


            else:

                y = self.datatext[self.data.index(option[0])]

                del self.datatext[self.data.index(option[0])]

                self.datatext.insert(0, y)

                self.open_data = option[0]

                self.data.remove(option[0])
                self.data.insert(0, option[0])

                self.initialize()


        def save(self):

            print(self.datatext[0])

            d = {}
            d["Import"] = self.datatext[0][4]
            d["Objects"] = self.datatext[0][0]
            d["Functions"] = self.datatext[0][1]
            d["Main"] = self.datatext[0][2]
            d["Full Code"] = self.datatext[0][3]


            with open(self.open_data, "w", encoding="utf-8") as datei:
                json.dump(d, datei, indent=2, ensure_ascii=False)

        def export(self):

            copy1 = copy.deepcopy(self.datatext[0])
            y = copy1.pop(4)
            copy1.insert(0, y)

            x = 0

            s = self.open_data[:-5] + ".py"

            with open(s, "w") as data:

                for i in copy1:

                    if x == 0:

                        for i in copy1[0]:

                            data.write(i)
                            data.write(" ")

                    else:

                        if len(i) != 0:

                            for key, value in i.items():

                                if x == 0:

                                    data.write(value)

                                else:

                                    data.write("\n")
                                    data.write(value)

                    x += 1

                for key, value in copy1[3].items():

                    data.write("\n" + key)
                    data.write("()")

                os.chmod(s, stat.S_IRWXU | stat.S_IRWXG | stat.S_IRWXO)

        def convert(self):

            self.widget2 = QWidget()
            self.layout2 = QVBoxLayout()

            self.edit = QLineEdit()

            self.button = QPushButton("Go back.")
            self.button1 = QPushButton("Enter")

            self.button.clicked.connect(self.initialize)
            self.button1.clicked.connect(self.go_convert)

            self.layout2.addWidget(self.button)
            self.layout2.addWidget(self.button1)

            self.widget2.setLayout(self.layout2)
            self.setCentralWidget(self.widget2)

        def go_convert(self):

            copy1 = copy.deepcopy(self.datatext[0])
            del copy1[3]
            y = copy1.pop(3)
            copy1.insert(0, y)


            x = 0

            s = self.edit.text()

            if s.split(".")[1] != "txt":

                self.convert()

            with open(s, "w") as data:

                for i in copy:

                    if x == 0:

                        data.write("import")

                        for i in copy1[0]:

                            data.write(" ")
                            data.write(i)

                    else:

                        if len(i) != 0:

                            for key, value in i.items():

                                if x == 0:

                                    data.write(value)

                                else:

                                    data.write("\n")
                                    data.write(value)

                    x += 1

                for key, value in copy[3]:

                    data.write("\n" + key)
                    data.write("()")

            self.initialize()

        def save_text(self, arguments):

            full_text = self.text.toPlainText().splitlines()
            text = full_text[:1]

            text1 = [
                line if line.startswith(("\t", "    ")) else f"    {line.lstrip(' ')}"
                for line in full_text[1:]
            ]

            text2 = "\n".join(text + text1)

            self.datatext[0][arguments[0]][arguments[1]] = text2
            self.text.setPlainText(text2)



    print("App")
    app = QApplication([])
    print("window")
    window = main_object(data, datatext)
    window.resize(800, 600)
    window.move(200, 200)
    print("show")
    window.show()
    print("exec")
    app.exec()
    app = None
    window = None

