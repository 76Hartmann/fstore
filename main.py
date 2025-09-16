import os
import firebase_admin
from firebase_admin import credentials, firestore
from flask import *

app = Flask(__name__)
cred = credentials.Certificate("dispositivos-4e9e1-firebase-adminsdk-fbsvc-2b02328bba.json")
firebase_admin.initialize_app(cred)
db = firestore.client()

@app.route("/")
def index():
    disp = db.collection("dispositivos").stream()
    datos = []
    for dis in disp:
        datos.append(dis.to_dict())
    return render_template('index.html', datos=datos)
@app.route("/insert", methods=["GET", "POST"])
def insert():
    if request.method == "POST":
        descripcion = request.form["descripcion"]
        valor = request.form["valor"]
        db.collection("dispositivos").add({"descripcion": descripcion, "valor": valor})
        return redirect(url_for("index"))
    return render_template("insert.html")
@app.route("/update", methods=["GET", "POST"])
def update():
    datos = []
    for dis in db.collection("dispositivos").stream():
        di = dis.to_dict() # esta es la variable que me ayuda a completar el ciclo, meto los datos aparte
        di["id"] = dis.id
        datos.append(di) # esta es la línea corregida, después de agregar el campo id, se agrega a datos.
        # datos.append(dis.to_dict()) Este era el Error. Lo inicial (sin id) se vuelve a convertir en diccionario otra vez
    print(datos)
    if request.method == "POST":
        id = request.form["idoc"] # el nombre del campo presenta conflicto con el de la plantilla
        valor = request.form["valor"]
        db.collection("dispositivos").document(id).update({"valor": valor})
        return redirect(url_for("index"))
    return render_template("update.html", datos=datos)
@app.route("/delete", methods=["GET", "POST"])
def delete():
    datos = []
    for dis in db.collection("dispositivos").stream():
        di = dis.to_dict()
        di["id"] = dis.id
        datos.append(di)
    if request.method == "POST":
        id = request.form["id"]
        db.collection("dispositivos").document(id).delete()
        return redirect(url_for("index"))
    return render_template("delete.html", datos=datos)
def main():
    app.run(port=int(os.environ.get('PORT', 5000)))

if __name__ == "__main__":
    main()

