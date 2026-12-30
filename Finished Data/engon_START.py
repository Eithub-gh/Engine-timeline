from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout, QPushButton, QHBoxLayout, QMainWindow, QLineEdit

from functools import partial

import json

def start():
    class main_object(QMainWindow):
        def __init__(self):

            super().__init__()

            with open("data1.txt", "w") as data:
                data.close()

            self.layout = QVBoxLayout()
            self.widget = QWidget()

            button = QPushButton("old")
            button1 = QPushButton("new")
            button.clicked.connect(partial(self.buttons, "old"))
            button1.clicked.connect(partial(self.buttons, "new"))

            self.layout.addWidget(button)
            self.layout.addWidget(button1)

            self.widget.setLayout(self.layout)

            self.edit = None

            self.button = None
            self.button1 = None

            self.setCentralWidget(self.widget)

        def buttons(self, function):

            self.edit = QLineEdit()
            self.edit.setPlaceholderText("enter a data")

            dummy = QWidget()
            dummy.setLayout(self.layout)
            dummy = None

            self.layout = QVBoxLayout()

            self.button1 = QPushButton("Continue")
            self.button = QPushButton("Go back")

            self.button1.clicked.connect(partial(self.co, function))
            self.button.clicked.connect(self.initialize)

            self.layout.addWidget(self.edit)
            self.layout.addWidget(self.button)
            self.layout.addWidget(self.button1)

            self.widget = QWidget()
            self.widget.setLayout(self.layout)

            self.setCentralWidget(self.widget)

        def initialize(self):

            dummy = QWidget()
            dummy.setLayout(self.layout)
            dummy = None

            self.layout = QVBoxLayout()
            self.widget = QWidget()

            button = QPushButton("old")
            button1 = QPushButton("new")

            button.clicked.connect(partial(self.buttons, "old"))
            button1.clicked.connect(partial(self.buttons, "new"))

            self.layout.addWidget(button)
            self.layout.addWidget(button1)

            self.widget.setLayout(self.layout)

            self.edit = None

            self.button = None
            self.button1 = None

            self.setCentralWidget(self.widget)

        def co(self, function):

            temp = self.edit.text().split(".")

            if len(temp) >= 3:

                self.error("Error,\nWrong Syntax!")

            elif len(temp) == 2:

                if temp[1] == "json":


                    with open("data1.txt", "w") as data:

                        print("write 2")

                        data.write(function)
                        data.write(" ")
                        data.write(self.edit.text())
                        data.close()

                    app.quit()

                else:

                    self.error("Error\nPlease use json or txt data!")

            else:

                with open("data1.txt", "w") as data:

                    print("write 1")

                    data.write(function)
                    data.write(" ")
                    data.write(self.edit.text())
                    data.close()

                app.quit()

        def error(self, error):

            print("error")

            dummy = QWidget()
            dummy.setLayout(self.layout)
            dummy = None

            self.layout = QVBoxLayout()
            self.widget = QWidget()

            label = QLabel(error)

            button = QPushButton("Continue")
            button.clicked.connect(self.initialize)

            self.layout.addWidget(label)
            self.layout.addWidget(button)

            self.widget.setLayout(self.layout)
            self.setCentralWidget(self.widget)

    app = QApplication([])
    window = main_object()
    window.show()
    app.exec()
    window = None
    app = None