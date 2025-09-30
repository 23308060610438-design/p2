from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return '''
        <h1>¡Hola mundo desde Flask!</h1>
        <p>Bienvenidos a la calculadora de Python</p>
        <ul>
            <li>Para sumar escribe en el navegador: <b>127.0.0.1:5000/sumar/10/20</b></li>
            <li>Para restar escribe en el navegador: <b>127.0.0.1:5000/restar/10/20</b></li>
            <li>Para obtener el número máximo de dos valores: <b>127.0.0.1:5000/maximo/10/20</b></li>
            <li>Para calcular el factorial de un número: <b>127.0.0.1:5000/factorial/5</b></li>
        </ul>
    '''
@app.route('/factorial/<int:v1>')
def factorial(v1):
    fact = 1
    for x in range(1, v1 + 1):  
        fact *= x
    return f'El factorial de {v1} es {fact}'


@app.route('/sumar/<int:num1>/<int:num2>')
def sumar(num1, num2):
    return f'La suma de {num1} + {num2} es {num1 + num2}'


@app.route('/restar/<int:num1>/<int:num2>')
def restar(num1, num2):
    return f'La resta de {num1} - {num2} es {num1 - num2}'


@app.route('/maximo/<int:num1>/<int:num2>')
def maximo(num1, num2):
    return f'El número máximo entre {num1} y {num2} es {max(num1, num2)}'


if __name__ == '__main__':
    app.run(debug=True)
