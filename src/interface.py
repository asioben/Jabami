import sys
import threading
import json

from PyQt5.QtWidgets import (
    QApplication, 
    QMainWindow, 
    QLabel, 
    QVBoxLayout, 
    QWidget,
)

from PyQt5.QtCore import QObject, pyqtSignal

class MessageBridge(QObject):
    message_received = pyqtSignal(str)

class MessageListener(threading.Thread):
    def __init__(self, bridge):
        super().__init__(daemon=True)
        self.bridge = bridge
    
    def run(self):
        while True:
            message = sys.stdin.readline()
            #command = json.load(message)
            if not message:
                break
            self.bridge.message_received.emit(message)

class Window(QMainWindow):
    def __init__(self, title, size):
        super().__init__()
        self.setWindowTitle(title)
        self.resize(size[0], size[1])

        self.show()

class WindowUI():
    def __init__(self, title, size, App):
        self.window = Window(title, size)
        self.App = App
        
        self.box_layout = QVBoxLayout()

        self.container = QWidget()
        self.container.setLayout(self.box_layout)

        self.bridge = MessageBridge()
        self.bridge.message_received.connect(self.command_manager)

        self.listener = MessageListener(self.bridge)
        self.listener.start()

        self.window.setCentralWidget(self.container)

        #self.box_text = []

    def command_manager(self, message):
        #print(command)
        command = json.loads(message)
        if command["ACTION"] == "ADD_TEXT":
            self.add_text(command["DATA"])
        elif command["ACTION"] == "STOP":
            self.App.exit()

    def add_text(self, text):
        #label definitions
        label = QLabel()
        label.setAutoFillBackground(True)
        #label.setStyleSheet("background: blue")
        label.setText(text)
        #label.setAlignment(Qt.AlignRight)

        self.box_layout.addWidget(label)
        #self.box_text.append(text)

def main():
    App = QApplication(sys.argv)

    window = WindowUI("Jabami", (800, 600), App)
    #window.add_text("test")
    
    sys.exit(App.exec())
    #print(sys.stdin.readline())

if __name__ == "__main__":
    main()
