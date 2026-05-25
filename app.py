from flask import Flask, Response, request


app = Flask(__name__)


@app.get("/")
def calculate():
    op = request.args.get("op")
    x_raw = request.args.get("x")
    y_raw = request.args.get("y")

    if op not in {"plus", "mult"} or x_raw is None or y_raw is None:
        return Response("bad request\n", status=400, mimetype="text/plain")

    try:
        x = int(x_raw)
        y = int(y_raw)
    except ValueError:
        return Response("bad request\n", status=400, mimetype="text/plain")

    if op == "plus":
        result = x + y
    else:
        result = x * y

    return Response(f"{result}\n", mimetype="text/plain")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
