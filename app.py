from flask import Flask,request, jsonify
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)

#Creacion de la base de datos
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///peliculas.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Pelicula(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    titulo = db.Column(db.String(150), nullable = False)
    genero = db.Column(db.String(255), nullable=False)
    calificacion = db.Column(db.Float, nullable = False)

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "genero": self.genero,
            "calificacion": self.calificacion
        }

#Rutas
@app.route('/')
def home():
    #Devolver respuesta a travez de un "message":"Bienvenido al Sistema"
    return jsonify(
        {
            "message":"Welcome To System"
        }
    )

# obtiene todas las peliculas en formato json GET
@app.route('/peliculas', methods=["GET"])
def get_peliculas():
    peliculas = Pelicula.query.all()
    return jsonify([destino.to_dict() for destino in peliculas])

#para obtener una sola pelicula en formato json 
@app.route('/peliculas/<int:id>',methods=["GET"])
def get_pelicula(id):
    obj_pelicula = Pelicula.query.get(id)
    if obj_pelicula:
        return jsonify(obj_pelicula.to_dict())
    else:
        return jsonify({"error":"Pelicula no encontrada"}),400


#adicion de una pelicula enviado mediante json
@app.route('/peliculas', methods = ["POST"])
def add_destino():
    data = request.get_json()

    objnew = Pelicula(
        titulo = data["titulo"], 
        genero=data["genero"], 
        calificacion = data["calificacion"]
    )

    db.session.add(objnew)
    db.session.commit()
    return jsonify(objnew.to_dict()),201


#Actualizacion de una Pelicula enviado mediante json con parametro id
@app.route('/peliculas/<int:id>',methods=["PUT"])
def update_pelicula(id):
    data = request.get_json()
    obj_pelicula = Pelicula.query.get(id)

    if obj_pelicula:
        obj_pelicula.titulo = data.get("titulo")
        obj_pelicula.genero = data.get("genero")
        obj_pelicula.calificacion = data.get("calificacion")

        db.session.commit()
        return jsonify(
            obj_pelicula.to_dict()
        )
    else:
        return jsonify({"error": "Pelicula no encontrada"}), 404

#eliminacion de una pelicula
@app.route('/peliculas/<int:id>',methods=["DELETE"])
def delete_pelicula(id):
    obj_pelicula = Pelicula.query.get(id)
    
    if obj_pelicula:
        db.session.delete(obj_pelicula)
        db.session.commit()
        return jsonify({"message" : "Pelicula eliminada"})

    else:
        return jsonify({"error": "Pelicula no encontrada"}),400

#Inicializar la aplicacion
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)