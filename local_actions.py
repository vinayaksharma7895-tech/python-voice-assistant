from functions import speechtx

# ---------- Calculator ----------
def calculate(expression):
    try:
        result = eval(expression)
        speechtx(f"The result is {result}")
    except:
        speechtx("Invalid expression")

# ---------- Weather (example using Open-Meteo) ----------
def speak_weather(location="Shamli"):
    # Placeholder, replace with your Open-Meteo code if desired
    # For simplicity, we give a fake response here
    speechtx(f"The weather in {location} is sunny, 31 degrees Celsius.")
