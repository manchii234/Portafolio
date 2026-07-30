import sqlite3
from flask import Flask, render_template, request

app = Flask(__name__)

# ==========================
# PROYECTOS
# ==========================

projects = {
    "python": {
        "title": "Calculadora de consumo",
        "image": "python-project.png",
        "github": "https://github.com/manchii234/Calculadora-de-consumo-de-casa.git",
        "description": "Bastante útil e informativo."
    },

    "discord": {
        "title": "Discord Bot",
        "image": "BotDiscord1.png",
        "github": "https://github.com/manchii234/BotDiscord.git",
        "description": "Es muy bueno para aprender a hacer tus bots."
    },

    "html": {
        "title": "Meme Generator",
        "image": "MemeGenerator.png",
        "github": "https://github.com/manchii234/MemeGenerator.git",
        "description": "Un simple generador de memes."
    },

    "db": {
        "title": "The programmer's diary",
        "image": "ElDiarioDelProgramador.png",
        "github": "https://github.com/manchii234/El-Diario-del-Programador.git",
        "description": "Es simple pero eficiente."
    }
}


@app.route("/", methods=["GET", "POST"])
def index():
    project = None
    feedback_received = False

    if request.method == "POST":
        # 1. Si el usuario selecciona un proyecto
        selected = request.form.get("project")
        if selected in projects:
            project = projects[selected]

        # 2. Si el usuario envía un comentario de feedback
        email = request.form.get("email")
        comment = request.form.get("comment")

        if email and comment:
            # Nos conectamos a la base de datos
            conn = sqlite3.connect("feedback.db")
            cursor = conn.cursor()

            # Nos aseguramos de que la tabla exista antes de insertar
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS feedback (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    email TEXT NOT NULL,
                    comment TEXT NOT NULL
                )
            """)

            # Insertamos el registro
            cursor.execute(
                "INSERT INTO feedback (email, comment) VALUES (?, ?)",
                (email, comment)
            )

            # Guardamos los cambios y cerramos la conexión
            conn.commit()
            conn.close()

            print(f"Feedback guardado en DB -> Email: {email} | Comentario: {comment}")
            feedback_received = True

    return render_template(
        "index.html",
        project=project,
        feedback_received=feedback_received
    )


if __name__ == "__main__":
    app.run(debug=True)