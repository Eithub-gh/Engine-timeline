import json

from PyQt6.QtWidgets import QWidget, QVBoxLayout, QPushButton, QApplication

import engon_START, new_engine


def use_button():
    app.quit()

    print("Quit")

while True:

    print("rerun")

    while True:

        engon_START.start()

        with open("data1.txt", "r") as data:

            d = data.read()
            d = d.split()
            data.close()

        print("d is:" + d[0] + d[1])

        s = d[1].split(".")

        print(s)

        if d != "" and s[-1] == "json":

            print("C")

            break

        else:

            app = QApplication([])


            window = QWidget()

            button = QPushButton("Your syntax or format is wrong!")
            button.clicked.connect(use_button)

            l = QVBoxLayout(window)
            l.addWidget(button)

            window.show()
            app.exec()
            app = None
            window = None

    if d[0] == "new":

        new_engine.engon_engine(d[1], [{}, {}, {}, [], []])

    else:

        try:

            with open(d[1], "r") as data:

                x = json.load(data)

        except FileNotFoundError:

            app = QApplication([])


            window = QWidget()

            button = QPushButton("This File does not exist!")
            button.clicked.connect(use_button)

            l = QVBoxLayout(window)
            l.addWidget(button)

            window.show()
            app.exec()
            app = None
            window = None

        finally:

            try:

                print("open")

                new_engine.engon_engine(d[1], [x["Objects"], x["Functions"], x["Main"], x["Full Code"], x["Import"]])

            except KeyError:



                app = QApplication([])


                window = QWidget()

                button = QPushButton("This File is not an engon-file!")
                button.clicked.connect(use_button)

                l = QVBoxLayout(window)
                l.addWidget(button)

                window.show()
                app.exec()
                app = None
                window = None