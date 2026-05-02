import os
from functions import *
from local_actions import calculate, speak_weather
from ai_engine import ai_response
from memory import memory, save_memory
from router import route




def main():
    speechtx("Hi, I am your assistant Peter. How can I help you?")

    while True:
        command = sptext()                # blocks until user speaks
        print(command)
        if not command:
            continue

        command = command.lower().strip()
        print ("command:", command)

        action, data = route(command)
        print ("action:", action)
        print ("data:", data)

        if action == "time":
            tell_time()
        elif action == "joke":
            tell_joke()
        elif action == "write_note":
            write_note(data)
        elif action == "read_note":
            read_note()
        elif action == "search":
            os.system(f'start chrome "https://www.google.com/search?q={data}"')
        elif action == "youtube":
            os.system(f'start chrome "https://www.youtube.com/results?search_query={data}"')
        elif action == "calculate":
            calculate(data)
        elif action == "weather":
            speak_weather(data)
        elif action == "set_name":
            memory["name"] = data
            save_memory()
            speechtx(f"Nice to meet you {data}")
        elif action == "exit":
            speechtx("Goodbye!")
            break
        else:
            speechtx(ai_response(command))


if __name__ == "__main__":
    main()
