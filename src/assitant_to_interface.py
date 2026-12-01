import json

"""
There is multiples message types:
"ADD_TEXT"
"STREAM_TEXT"
"""

class MessageManager():
    def __init__(self, uiProcess):
        self.process = uiProcess
        self.data = "" #might be useful
        #self.messages = messages

    def read_write_message(self, message, message_type):
        if self.process.poll() != False:
              if message_type == "STREAM_TEXT":
                    self.data += message
              else:
                    self.data = message
              command = {"ACTION": message_type,
                         "DATA": self.data}
              self.process.stdin.write(json.dumps(command) + "\n")
              self.process.stdin.flush()
    
    def stop(self):
         #command = "Me: " + prompt + '\n' + "AI: " + str(messages[-1]["content"])
              if self.process.poll() != False:
                   command = {"ACTION" : "STOP",
                              "DATA": None}
                   self.process.stdin.write(json.dumps(command) + "\n")
                   self.process.stdin.flush()