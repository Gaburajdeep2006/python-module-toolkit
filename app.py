import utils
from flask import Flask, render_template, request
import utils

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    result = None
    error = None
    function_name = ""
    value1 = ""
    value2 = ""

    if request.method == "POST":
        function_name = request.form.get("function", "")
        value1 = request.form.get("value1", "").strip()
        value2 = request.form.get("value2", "").strip()

        try:
            if function_name in ("add", "subtract", "multiply", "divide"):
                a = float(value1)
                b = float(value2)
                operations = {
                    "add": utils.add,
                    "subtract": utils.subtract,
                    "multiply": utils.multiply,
                    "divide": utils.divide,
                }
                result = operations[function_name](a, b)
            elif function_name == "factorial":
                result = utils.factorial(int(value1))
            elif function_name == "reverse":
                result = utils.reverse_text(value1)
            elif function_name == "vowels":
                result = utils.count_vowels(value1)
            elif function_name == "palindrome":
                result = "Yes, it is a palindrome!" if utils.is_palindrome(value1) else "No, it is not a palindrome."
            else:
                error = "Please select a valid function."
        except ValueError as exc:
            error = str(exc)
        except ZeroDivisionError as exc:
            error = str(exc)

    return render_template(
        "index.html",
        result=result,
        error=error,
        function_name=function_name,
        value1=value1,
        value2=value2,
    )

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
