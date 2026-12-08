from flask import Flask
app = Flask(__name__)
@app.route("/")
def inicio():
    return """<a href="/suma">suma</a>
        <a href="/resta">resta</a>
        <a href="/multiplicacion">multiplicacion</a>
        <a href="/division">division</a>
        """

@app.route("/suma")
def sumar():
    numero1 = 5
    numero2 = 3
    resultado = numero1 + numero2
    return f"""
    <h1>suma de dos numeros con flask y jinja</h1>
    <br>
    <h1>{numero1} + {numero2} = {resultado}</h1>
    """
@app.route("/resta")
def resta():
    numero1 = 19
    numero2 = 8
    resultado = numero1 - numero2
    return f"""
    <h1>resta de dos numeros con flask y jinja</h1>
    <br>
    <h1>{numero1} - {numero2} = {resultado}</h1>
    """
@app.route("/multiplicacion")
def multiplicacion():
    numero1 = 5
    numero2 = 3
    resultado = numero1 * numero2
    return f"""
    <h1>multiplicacion de dos numeros con flask y jinja</h1>
    <br>
    <h1>{numero1} * {numero2} = {resultado}</h1>
    """
@app.route("/division")
def division():
    numero1 = 15
    numero2 = 3
    resultado = numero1 / numero2
    return f"""
    <h1>division de dos numeros con flask y jinja</h1>
    <br>
    <h1>{numero1} / {numero2} = {resultado}</h1>
    """