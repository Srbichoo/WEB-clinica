from flask import Flask, render_template, request, redirect

app = Flask(__name__)

@app.route("/")
def login():
    return render_template("index.html")

@app.route("/validar_login", methods=["POST"])
def validar_login():
    nombre = request.form["nombre"]
    cedula = request.form["cedula"]
    password = request.form["password"]

    # SIMULACIÓN (por ahora)
    # luego lo conectamos a MySQL
    if cedula == "1027662591" and password == "admin":
        return render_template("seleccion.html", usuario=nombre)
    else:
        return "❌ Datos incorrectos, intenta de nuevo."

if __name__ == "__main__":
    app.run(debug=True)
