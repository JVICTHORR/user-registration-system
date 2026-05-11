from flask_cors import CORS
from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)
CORS(app)

ARQUIVO = "dados.json"

# cria o arquivo se não existir
if not os.path.exists(ARQUIVO):
    with open(ARQUIVO, "w") as f:
        json.dump([], f)

@app.route("/salvar", methods=["POST"])
def salvar():
    dados = request.get_json()

    with open(ARQUIVO, "r") as f:
        lista = json.load(f)

    lista.append(dados)

    with open(ARQUIVO, "w") as f:
        json.dump(lista, f, indent=4)

    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(debug=True)