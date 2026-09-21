from flask import request, Flask, render_template
import os
from dotenv import load_dotenv


app = Flask(__name__)
API_BASE = os.getenv("URL_API")

@app.route("/")
def login():
    return render_template("login.html")

@app.route("/dashboard")
def dashboard():
    return render_template("dashboard.html")

@app.route("/herramientas")
def herramientas():
    return render_template("herramientas/herramientas.html")

@app.route("/consumibles")
def consumibles():
    return render_template("consumibles/consumibles.html")

@app.route("/zapatos")
def zapatos():
    return render_template("zapatos/zapatos.html")

@app.route("/movimientos")
def movimientos():
    return render_template("movimientos/movimientos.html")

@app.route("/obras")
def obras():
    return render_template("obras/obras.html")




if __name__ == "__main__":
    app.run("127.0.0.1", port="5002", debug=True)