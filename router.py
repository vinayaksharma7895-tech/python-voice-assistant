def route(command: str):
    command = command.lower()

    if "time" in command:
        return ("time", None)
    elif "joke" in command:
        return ("joke", None)
    elif "write note" in command:
        return ("write_note", None)
    elif "read note" in command:
        return ("read_note", None)
    elif "search" in command:
        return ("search", command.replace("search", "").strip())
    elif "youtube" in command:
        return ("youtube", command.replace("youtube", "").strip())
    elif("calculate" in command or any(op in command for op in ["+", "-", "*", "/"])):
        return ("calculate", command.replace("calculate", "").strip())
    elif "weather" in command:
        return ("weather", command.replace("weather", "").strip())
    elif "my name is" in command:
        return ("set_name", command.replace("my name is", "").strip())
    elif "exit" in command or "bye" in command:
        return ("exit", None)
    else:
        return ("ai", command)
