from chat import *
from speech_to_text import Voice
import json
from text_to_speech import Speech
import sys
import subprocess
from assitant_to_interface import MessageManager

#flag
#///

#LISTEN_INPUT: Flag for inputing 
#False for inputing, True for listening
LISTEN_INPUT = False

#SPEECH: Activate the model to speak
#False for none, True for speech
SPEECH = False

MODEL = "mistral"

def init_voice():
    with open("../credentials/file.json","r") as file:
            new_data = json.load(file)
    return new_data

def main():
    #Init Voice
    if(LISTEN_INPUT):
        voice_model = init_voice()
        voice_object = Voice(voice_model["English_Model_Vosk"])

    #Init speech
    speech_object = None
    if(SPEECH):
          speech_object = Speech("assistant","../credentials/en_female.wav","The exact words spoken in reference.wav.","english")

    """ #Init Interface
    App = QApplication(sys.argv)
    interface = WindowUI()
    interface.add_text("Text")
    App.exec()
    #interface.run_window()

    """
    uiWindow = subprocess.Popen([
         sys.executable,
         "interface.py"
    ],stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
    text=True,
    bufsize=1
    )

    messageManager = MessageManager(uiWindow)
    
    print("App ready")

    #Vosk
    print("Chat History with", MODEL)
    print("\nListening...")
    messages = [
     {
          "role": "system",
          "content": "You are a chatbot who answers quickly. You don't talk too mcuh except if you'are asked to do it.",
     }

     ]
    if(LISTEN_INPUT):    
          voice_object.init_streaming()

    loop = True
    stop_message = 'a'
    decorator = '\nMe:'
    prompt = ""
    while loop:
         if(LISTEN_INPUT):
              loop, prompt = voice_object.listen(decorator,stop_message)
              if(len(prompt) != 0):
                    chat_wrapper(prompt,messages,messageManager,speech_object,SPEECH,MODEL)
         else:
              prompt = input(decorator)
              if prompt != stop_message:
                    chat_wrapper(prompt,messages,messageManager,None,False,MODEL)
              else:
                   loop = False
                   messageManager.stop()
         """if prompt != "" and uiWindow.poll() != False:
              #command = "Me: " + prompt + '\n' + "AI: " + str(messages[-1]["content"])
              if loop == False:
                   command = {"ACTION" : "STOP",
                              "DATA": None}
              else:
                    command = {"ACTION": "ADD_TEXT",
                         "DATA": messages[-1]["content"]}
              uiWindow.stdin.write(json.dumps(command) + "\n")
              uiWindow.stdin.flush()
              """
    
    if SPEECH:
          speech_object.destroy()

    print(messages)

if __name__ == "__main__":
    main()
