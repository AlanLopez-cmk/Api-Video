from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def inicio():
    return "Mi primera API con Flask"

@app.route('/api', methods=['GET'])
def api():
    return jsonify({
        "mensaje": "API funcionando correctamente",
        "autor": "Alan"
    })

@app.route('/usuarios', methods=['GET'])
def usuarios():
    lista_usuarios = [
        {"id": 1, "nombre": "Juan"},
        {"id": 2, "nombre": "Maria"},
        {"id": 3, "nombre": "Carlos"}
    ]
    return jsonify(lista_usuarios)

if __name__ == '__main__':
    app.run(debug=True)