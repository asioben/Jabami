from ollama import chat
#from assitant_to_interface import MessageManager

def chat_streamer(messages, messagesManager, speech_flag, model):
      stream = chat(model=model, messages=messages, stream=True,think=False)
      message_type = "ADD_TEXT"
      for chunk in stream:
          messages[-1]["content"] += chunk.message.content
          print(chunk.message.content, end="", flush="True")
          messagesManager.read_write_message(chunk.message.content, message_type)
          if message_type == "ADD_TEXT":
              message_type = "STREAM_TEXT"
          if speech_flag:
            yield chunk.message.content


def chat_wrapper(prompt, messages, messagesManager, speech_object, speech_flag, model):

     message_user =  \
     {
          "role": "user",
          "content":prompt
     }

     messages.append(message_user)

     print("\nAI:", end="", flush="True")
     message_assistant = {'role': 'assistant', 'content': ""}
     messages.append(message_assistant)

     if speech_flag:
        speech_object.speak(chat_streamer,messages, messagesManager, model)
     else:
          for i in chat_streamer(messages, messagesManager, speech_flag, model):
              pass
     
     return messages