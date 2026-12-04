
from flask import Flask, request

from prometheus_client import Summary, generate_latest


app = Flask(__name__)

REQUEST_TIME = Summary('request_processing_seconds', 'Tiempo de procesamiento')


@app.route('/')

def index():

    """Endpoint raíz de verificación."""

    return "App DevSecOps activa. Prueba /hello?name=TEST"


@app.route('/hello')

@REQUEST_TIME.time()

def hello():

    """

    Endpoint vulnerable a XSS reflejado para análisis con OWASP ZAP.

    Parámetros: name (str)

    Retorna: str con saludo HTML sin sanitizar

    """

    name = request.args.get('name', 'Invitado')

    return f"Hello, {name}!"


@app.route('/metrics')

def metrics():

    """Expone métricas para Prometheus y Grafana."""

    return generate_latest()


if __name__ == '__main__':

    app.run(host='0.0.0.0', port=5000, debug=True)

