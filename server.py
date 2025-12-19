from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Flask basic</title>
    </head>
    <body>
        <h1>Home Page</h1>
        <hr>
    </body>
    </html>
    """

@app.route('/user/<name>/<int:age>')
def my_name(name, age):
    return f'<h1>My name is {name}. I\'m {age+1} years old.</h1>'


# ---------- Calculator ----------

@app.route('/calculator/addition/<int:a>/<int:b>')
def addition(a, b):
    return f'<h1>{a} + {b} = {a+b}</h1>'


@app.route('/calculator/subtraction/<int:a>/<int:b>')
def subtraction(a, b):
    return f'<h1>{a} - {b} = {a-b}</h1>'


@app.route('/calculator/multiplication/<int:a>/<int:b>')
def multiplication(a, b):
    return f'<h1>{a} × {b} = {a*b}</h1>'


@app.route('/calculator/division/<int:a>/<int:b>')
def division(a, b):
    if b == 0:
        return '<h1>Error: Division by zero</h1>'
    return f'<h1>{a} ÷ {b} = {a/b}</h1>'


@app.route('/calculator/power/<float:base>/<int:exponent>')
def power(base, exponent):
    return f'<h1>{base}<sup>{exponent}</sup> = {base**exponent}</h1>'


if __name__ == '__main__':
    app.run(debug=True)
