from functions import speechtx
from weather_service import get_weather


#  Calculator


def calculate(expression):

    try:

        expression = expression.lower()

        replacements = {
            "plus": "+",
            "add": "+",

            "minus": "-",
            "subtract": "-",

            "multiplied by": "*",
            "multiply by": "*",
            "multiply": "*",
            "times": "*",
            "into": "*",
            "x": "*",

            "divided by": "/",
            "divide by": "/",
            "divide": "/",
            "divided": "/"
        }

        for word, symbol in replacements.items():
            expression = expression.replace(word, symbol)

        print("FINAL EXPRESSION:", expression)

        result = eval(expression)

        speechtx(f"The result is {result}")

    except Exception as e:

        print(e)

        speechtx("Invalid expression")
#  Weather
def speak_weather(location="delhi"):
    if not location.strip():
        location = "delhi"
    report = get_weather(location)
    print(report)
    speechtx(report)

