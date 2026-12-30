from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout, QMainWindow, QLineEdit
import sys

def Start_screen():

    print("entering")

    class MainWindow(QMainWindow):
        def __init__(self):
            super().__init__()

            self.layout = QVBoxLayout()

            self.Label = QLabel("Please choose a option.")

            self.setWindowTitle("Engine")

            self.button = QPushButton("Create new program.")
            self.button2 = QPushButton("Create new program from a template.")
            self.button3 = QPushButton("Open program.")
            self.button4 = QPushButton("Please click here, after finishing")
            self.button5 = QPushButton("Click here to go back.")

            self.button.clicked.connect(self.button_clicked)
            self.button2.clicked.connect(self.button_clicked2)
            self.button3.clicked.connect(self.button_clicked3)
            self.button4.clicked.connect(self.edited)
            self.button5.clicked.connect(self.reset)

            self.layout.addWidget(self.Label)
            self.layout.addWidget(self.button)
            self.layout.addWidget(self.button2)
            self.layout.addWidget(self.button3)

            self.widget = QWidget()
            self.widget.setLayout(self.layout)

            self.setCentralWidget(self.widget)

            # These attributes are the attributes for button2 and button3
            self.text = None

            self.widget2 = None
            self.Label2 = None
            self.widget1 = None

            self.layout1 = None

            self.aufgabe = None
            self.Label2 = None

        def button_clicked(self):
            self.aufgabe = "new"
            self.initialize()

        def button_clicked2(self):
            self.aufgabe = "Vorlage"
            self.initialize()

        def button_clicked3(self):
            self.aufgabe = "alt"
            self.initialize()

        def initialize(self): # Initialize the menu for button2 and button3

            self.widget2 = QWidget()
            self.Label2 = QLabel("Enter a file.")
            self.widget1 = QLineEdit()
            self.widget1.setPlaceholderText("Please enter txt files and not datei1.txt!")
            self.widget1.textChanged.connect(self.set)

            self.layout1 = QVBoxLayout()
            self.layout1.addWidget(self.Label2)
            self.layout1.addWidget(self.widget1)
            self.layout1.addWidget(self.button4)
            self.layout1.addWidget(self.button5)

            self.widget2.setLayout(self.layout1)

            self.setCentralWidget(self.widget2)

        def set(self, s):
            self.text = s

        def edited(self):
            if self.aufgabe != "new":
                try:

                    with open(self.text, "r") as data:
                        data.close()

                except:

                    self.Label2.setText("This file does not exists or the format is wrong.")

                    self.button4 = None

                finally:

                    with open(self.text, "r") as data:
                        if self.aufgabe == "Vorlage":
                            g = data.read(7)

                        else:
                            g = data.read(3)



                        if g == "Vorlage" or g == "alt":
                            data.close()

                            with open("datei1.txt", "w")as dat1:
                                dat1.write(self.text)
                                dat1.close()

                            app.quit()


                        else:
                            self.Label2.setText("This file is not an engine file.")
                            self.button4 = None
                            data.close()
            else:
                with open(self.text, "w") as data:
                    data.close()

                with open("datei1.txt", "w") as dat1:
                    dat1.write(self.text)
                    dat1.close()


                app.quit()

        def reset(self): # resets the menu
            self.widget = QWidget()

            self.layout = QVBoxLayout()

            self.button = QPushButton("Create new program.")
            self.button2 = QPushButton("Create new program from a template.")
            self.button3 = QPushButton("Open program.")
            self.button4 = QPushButton("Please click here, after finishing")
            self.button5 = QPushButton("Click here to go back.")

            self.Label = QLabel("Please choose an option")

            self.button.clicked.connect(self.button_clicked)
            self.button2.clicked.connect(self.button_clicked2)
            self.button3.clicked.connect(self.button_clicked3)
            self.button4.clicked.connect(self.edited)
            self.button5.clicked.connect(self.reset)

            self.layout.addWidget(self.Label)
            self.layout.addWidget(self.button)
            self.layout.addWidget(self.button2)
            self.layout.addWidget(self.button3)

            self.widget.setLayout(self.layout)
            self.setCentralWidget(self.widget)
            self.aufgabe = None
            self.text = None
            self.button4.clicked.connect(self.edited)

            self.widget2 = None
            self.widget1 = None

            self.layout1 = None
            self.Label2 = None

    app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec()
    app = None
    window = None