from flask import Flask, jsonify, request
from pymongo import MongoClient
from bson import ObjectId

app = Flask(__name__)

# Conexión a MongoDB
client = MongoClient("mongodb://localhost:27017/")
db = client["AlpacasTienda"]
coleccion_productos = db["productos"]

@app.route('/')
def home():
    return "Bienvenido a la tienda de ropa!"

@app.route('/productos', methods=['GET'])
def obtener_productos():
    productos = coleccion_productos.find()
    lista_productos = []
    for producto in productos:
        producto["_id"] = str(producto["_id"])  # Convertir ObjectId a string
        lista_productos.append(producto)
    return jsonify(lista_productos)

@app.route('/productos', methods=['POST'])
def agregar_producto():
    nuevo_producto = request.get_json()
    coleccion_productos.insert_one(nuevo_producto)
    return jsonify({"mensaje": "Producto agregado exitosamente!"}), 201

@app.route('/productos/<id>', methods=['GET'])
def obtener_producto(id):
    producto = coleccion_productos.find_one({"_id": ObjectId(id)})
    if producto:
        producto["_id"] = str(producto["_id"])
        return jsonify(producto)
    else:
        return jsonify({"mensaje": "Producto no encontrado"}), 404

@app.route('/productos/<id>', methods=['PUT'])
def actualizar_producto(id):
    datos_actualizados = request.get_json()
    coleccion_productos.update_one({"_id": ObjectId(id)}, {"$set": datos_actualizados})
    return jsonify({"mensaje": "Producto actualizado exitosamente!"})

@app.route('/productos/<id>', methods=['DELETE'])
def eliminar_producto(id):
    coleccion_productos.delete_one({"_id": ObjectId(id)})
    return jsonify({"mensaje": "Producto eliminado exitosamente!"})

if __name__ == '__main__':
    app.run(debug=True)
