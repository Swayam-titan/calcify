from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)   # allow frontend connection

# Calculator logic
def calculate(num1, num2, op):
    if op == "+":
        return num1 + num2
    elif op == "-":
        return num1 - num2
    elif op == "*":
        return num1 * num2
    elif op == "/":
        if num2 != 0:
            return num1 / num2
        else:
            return "Error: Division by zero"
    else:
        return "Invalid operator"

# API route
@app.route("/calculate", methods=["POST"])
def calc():
    data = request.get_json()

    num1 = float(data["num1"])
    num2 = float(data["num2"])
    op = data["op"]

    result = calculate(num1, num2, op)

    return jsonify({"result": result})

# Run server
if __name__ == "__main__":
    app.run(debug=True)