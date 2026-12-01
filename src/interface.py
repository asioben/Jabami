import sys
import threading
import json

from PySide6.QtWidgets import (
    QApplication, 
    QMainWindow, 
    QLabel, 
    QVBoxLayout, 
    QWidget,
)

from PySide6.QtCore import QObject, Signal, Qt

class MessageBridge(QObject):
    message_received = Signal(str)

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

        #self.show()

class WindowUI():
    def __init__(self, title, size, App, style):

        self.window = Window(title, size)
        self.App = App
        self.style = style
        
        self.box_layout = QVBoxLayout()

        self.container = QWidget()
        self.container.setLayout(self.box_layout)

        self.bridge = MessageBridge()
        self.bridge.message_received.connect(self.command_manager)

        self.listener = MessageListener(self.bridge)
        self.listener.start()

        self.window.setCentralWidget(self.container)

        self.labels = []
        #self.box_text = []

    def run(self):
        self.window.show()
        with open(self.style, "r") as file:
            _style = file.read()
            self.App.setStyleSheet(_style)

    def command_manager(self, message):
        #print(command)
        command = json.loads(message)
        match command["ACTION"]:
            case "ADD_TEXT":
                self.add_text(command["DATA"])
            case "STREAM_TEXT":
                self.stream_text(command["DATA"])
            case "STOP":
                self.App.exit()
            case _:
                pass

    def add_text(self, text):
        #label definitions
        label = QLabel()
        label.setAutoFillBackground(True)
        #label.setStyleSheet("")
        label.setText(text)
        label.setAlignment(Qt.AlignRight)

        self.box_layout.addWidget(label)
        self.labels.append(label)
        #self.box_text.append(text)

    def stream_text(self, text):
        self.labels[-1].setText(text)

def main():
    App = QApplication(sys.argv)

    window = WindowUI("Jabami", (800, 600), App, "chat.css")
    window.run()
    
    sys.exit(App.exec())
    #print(sys.stdin.readline())

if __name__ == "__main__":
    main()
