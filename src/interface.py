from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel, QLineEdit, QVBoxLayout, QWidget
#from PyQt5.QtCore import Qt

import sys

class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Jabami")
        self.resize(400, 300)

        self.box_layout = QVBoxLayout()

        self.container = QWidget()
        self.container.setLayout(self.box_layout)

        self.setCentralWidget(self.container)

    def add_text(self, text):
        label = QLabel()
        label.setText(text)

        self.box_layout.addWidget(label)

App = QApplication(sys.argv)

window = Window()
window.show()

window.add_text("text")

sys.exit(App.exec())
