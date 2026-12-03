from flask import Flask, Response
from prometheus_client import CONTENT_TYPE_LATEST, Counter, generate_latest

app = Flask(__name__)

saludos = Counter("saludos_total", "Cantidad de visitas a la ruta de saludo")


@app.get("/hello")
def hello():
    saludos.inc()
    return Response("Hola desde monitorizacion!", mimetype="text/plain")


@app.get("/metrics")
def metrics():
    return Response(generate_latest(), content_type=CONTENT_TYPE_LATEST)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
