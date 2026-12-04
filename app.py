
from flask import Flask, request

from prometheus_client import Summary, generate_latest


app = Flask(__name__)

REQUEST_TIME = Summary('request_processing_seconds', 'Tiempo de procesamiento')


@app.route('/')

def index():

    """Pagina principal de estado."""

    return "App DevSecOps OCY1102 activa. Prueba /hello?name=TEST"


@app.route('/hello')

@REQUEST_TIME.time()

def hello():

    """Endpoint vulnerable a XSS reflejado para pruebas con OWASP ZAP."""

    name = request.args.get('name', 'Invitado')

    return f"Hello, {name}!"


@app.route('/metrics')

def metrics():

    """Expone metricas para Prometheus y Grafana."""

    return generate_latest()


if __name__ == '__main__':

    app.run(host='0.0.0.0', port=5000, debug=True)

