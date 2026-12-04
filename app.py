from flask import Flask, request, Response
from markupsafe import escape
from prometheus_client import Summary, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)
REQUEST_TIME = Summary('request_processing_seconds', 'Tiempo de procesamiento')

@app.after_request
def add_security_headers(response):
    """Agrega cabeceras basicas de seguridad en las respuestas."""
    response.headers['X-Content-Type-Options'] = 'nosniff'
    response.headers['X-Frame-Options'] = 'DENY'
    response.headers['Content-Security-Policy'] = "default-src 'self'"
    return response

@app.route('/')
def index():
    """Ruta principal para revisar si la app esta arriba."""
    return "App activa. Prueba entrar a /hello?name=TEST"

@app.route('/hello')
@REQUEST_TIME.time()
def hello():
    """Saluda al usuario limpiando el texto para evitar XSS."""
    name = escape(request.args.get('name', 'Invitado'))
    return f"Hello, {name}!"

@app.route('/metrics')
def metrics():
    """Entrega las metricas para Prometheus y Grafana."""
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
