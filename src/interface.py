import sys

from PyQt5.QtWidgets import (
    QApplication, 
    QMainWindow, 
    QLabel, 
    QVBoxLayout, 
    QWidget,
)

#from PyQt5.QtCore import Qt

class Window(QMainWindow):
    def __init__(self, title, size):
        super().__init__()
        self.setWindowTitle(title)
        self.resize(size[0], size[1])

        self.show()

class WindowUI():
    def __init__(self):
        self.window = Window("Jabami", (800, 600))
        
        self.box_layout = QVBoxLayout()

        self.container = QWidget()
        self.container.setLayout(self.box_layout)

        self.window.setCentralWidget(self.container)

        #self.box_text = []

    def add_text(self, text):
        #label definitions
        label = QLabel()
        label.setAutoFillBackground(True)
        #label.setStyleSheet("background: blue")
        label.setText(text)
        #label.setAlignment(Qt.AlignRight)

        self.box_layout.addWidget(label)
        #self.box_text.append(text)

def run_window():
    App = QApplication(sys.argv)
    App.exec()
    sys.exit()

#App = QApplication(sys.argv)

#window = WindowUI()

#sys.exit(App.exec())
