from flask import Flask, render_template, request, redirect, url_for, flash
import re

app = Flask(__name__)
app.secret_key = "jdm-garage-secret-2025"

# ── Datos de autos ────────────────────────────────────────────────────────────
AUTOS = [
    {
        "id": "r34",
        "nombre": "Nissan Skyline GT-R R34",
        "año": "1999–2002",
        "motor": "RB26DETT — 2.6L Twin-Turbo I6",
        "potencia": "280 hp (oficial) / ~330 hp real",
        "transmision": "6 velocidades manual",
        "traccion": "ATTESA E-TS AWD",
        "peso": "1,560 kg",
        "tag": "LEYENDA",
        "color_tag": "#c8a84b",
        "descripcion": "El Godzilla japonés. El R34 es considerado por muchos el auto de conducción más perfecto jamás fabricado. Su sistema ATTESA E-TS y la dirección activa HICAS lo hacen bestialmente preciso.",
        "emoji": "🏆",
    },
    {
        "id": "supra",
        "nombre": "Toyota Supra MK4",
        "año": "1993–2002",
        "motor": "2JZ-GTE — 3.0L Twin-Turbo I6",
        "potencia": "320 hp (stock) / ilimitado con tuning",
        "transmision": "6 velocidades manual (Getrag)",
        "traccion": "RWD",
        "peso": "1,570 kg",
        "tag": "ICÓNICO",
        "color_tag": "#e05c2a",
        "descripcion": "El 2JZ-GTE es el motor más tunable de la historia. Con los turbos stock aguanta 700+ hp sin abrir el motor. La Supra MK4 es cultura pop hecha auto.",
        "emoji": "🔥",
    },
    {
        "id": "rx7",
        "nombre": "Mazda RX-7 FD3S",
        "año": "1992–2002",
        "motor": "13B-REW — Rotativo Twin-Turbo",
        "potencia": "255 hp",
        "transmision": "5 velocidades manual",
        "traccion": "RWD",
        "peso": "1,270 kg",
        "tag": "LIVIANO",
        "color_tag": "#3a9bd5",
        "descripcion": "El rotativo más sofisticado. El FD es arte en movimiento — distribución de peso 50/50, carrocería esculpida por el viento y un motor que gira a 9,000 RPM sin pestañear.",
        "emoji": "🌀",
    },
    {
        "id": "nsx",
        "nombre": "Honda NSX NA1",
        "año": "1990–2001",
        "motor": "C30A — 3.0L VTEC V6 NA",
        "potencia": "270 hp",
        "transmision": "5 velocidades manual",
        "traccion": "RWD",
        "peso": "1,350 kg",
        "tag": "PRECISO",
        "color_tag": "#22c97a",
        "descripcion": "Diseñado con Ayrton Senna. El NSX demostró que un superdeportivo podía ser fiable y preciso. Chasis de aluminio, VTEC y equilibrio perfecto.",
        "emoji": "⚡",
    },
    {
        "id": "evo",
        "nombre": "Mitsubishi Lancer Evolution VI",
        "año": "1999–2001",
        "motor": "4G63T — 2.0L Turbo I4",
        "potencia": "276 hp (limitado por acuerdo JDM)",
        "transmision": "5 velocidades manual",
        "traccion": "AWD con AYC",
        "peso": "1,350 kg",
        "tag": "RALLY",
        "color_tag": "#dc2626",
        "descripcion": "Nacido en los caminos de rally de tierra. El Evo VI Tommi Mäkinen Edition es el más salvaje de la línea. AWD activo y chasis que te habla a través del volante.",
        "emoji": "💥",
    },
    {
        "id": "s2000",
        "nombre": "Honda S2000 AP1",
        "año": "1999–2003",
        "motor": "F20C — 2.0L VTEC I4 NA",
        "potencia": "240 hp @ 8,300 RPM",
        "transmision": "6 velocidades manual",
        "traccion": "RWD",
        "peso": "1,270 kg",
        "tag": "REVS",
        "color_tag": "#a855f7",
        "descripcion": "El motor atmosférico más poderoso por litro de su época: 120 hp/L. El F20C vive arriba de 6,000 RPM. Roadster puro, sin filtros, hecho para los que aman conducir.",
        "emoji": "🎯",
    },
]

def get_auto(auto_id):
    return next((a for a in AUTOS if a["id"] == auto_id), None)

# ── Rutas ─────────────────────────────────────────────────────────────────────

@app.route("/")
def index():
    return render_template("index.html", active="inicio", autos=AUTOS[:3])

@app.route("/catalogo")
def catalogo():
    return render_template("catalogo.html", active="catalogo", autos=AUTOS)

@app.route("/auto/<auto_id>")
def detalle(auto_id):
    auto = get_auto(auto_id)
    if not auto:
        return render_template("404.html"), 404
    return render_template("detalle.html", active="catalogo", auto=auto)

@app.route("/contacto", methods=["GET", "POST"])
def contacto():
    errors = {}
    form_data = {}

    if request.method == "POST":
        nombre  = request.form.get("nombre", "").strip()
        email   = request.form.get("email", "").strip()
        modelo  = request.form.get("modelo", "").strip()
        mensaje = request.form.get("mensaje", "").strip()
        form_data = {"nombre": nombre, "email": email, "modelo": modelo, "mensaje": mensaje}

        if not nombre or len(nombre) < 3:
            errors["nombre"] = "El nombre debe tener al menos 3 caracteres."
        if not email or not re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", email):
            errors["email"] = "Ingresa un correo electrónico válido."
        if not modelo:
            errors["modelo"] = "Selecciona un modelo de interés."
        if not mensaje or len(mensaje) < 10:
            errors["mensaje"] = "El mensaje debe tener al menos 10 caracteres."

        if not errors:
            flash(f"¡Recibido, {nombre}! Te contactamos pronto sobre el {modelo}. 🔥", "success")
            return redirect(url_for("contacto"))

    return render_template("contacto.html", active="contacto",
                           errors=errors, form_data=form_data, autos=AUTOS)

# ── Errores ───────────────────────────────────────────────────────────────────

@app.errorhandler(404)
def not_found(e):
    return render_template("404.html"), 404

@app.errorhandler(500)
def server_error(e):
    return render_template("500.html"), 500

if __name__ == "__main__":
    app.run(debug=True)
