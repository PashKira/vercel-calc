Python
import os
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

GEMINI_API_KEY = os.environ.get("GEMINI_API_KEY")

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.get_json()
    try:
        a = float(data.get("a", 0))
        b = float(data.get("b", 0))
        op = data.get("op")

        if op == "+":
            result = a + b
        elif op == "-":
            result = a - b
        elif op == "*":
            result = a * b
        elif op == "/":
            if b == 0:
                return jsonify({"error": "На ноль делить нельзя"}), 400
            result = a / b
        else:
            return jsonify({"error": "Неизвестная операция"}), 400

        if result.is_integer():
            result = int(result)

        return jsonify({"result": result})
    except (ValueError, TypeError):
        return jsonify({"error": "Введите корректные числа"}), 400

if __name__ == "__main__":
    app.run(debug=True)
