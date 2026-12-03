from flask import Flask, Response, request

app = Flask(__name__)


@app.get("/hello")
def hello():
    nombre = request.args.get("name", "Mundo")
    return Response(f"Hola, {nombre}!", mimetype="text/plain")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
