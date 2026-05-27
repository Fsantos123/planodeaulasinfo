import os
import sqlite3
from datetime import datetime
from flask import Flask, render_template, request, redirect, url_for, flash, g

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "dev-secret-change-me")
# Em produção (Render) use /var/data se montar disco; senão usa ./planeja.db
DB_PATH = os.environ.get("DB_PATH", os.path.join(os.path.dirname(__file__), "planeja.db"))


def get_db():
    if "db" not in g:
        g.db = sqlite3.connect(DB_PATH)
        g.db.row_factory = sqlite3.Row
    return g.db


@app.teardown_appcontext
def close_db(_):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS aulas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            disciplina TEXT NOT NULL,
            turma TEXT NOT NULL,
            data TEXT NOT NULL,
            duracao INTEGER NOT NULL DEFAULT 50,
            objetivos TEXT,
            conteudo TEXT,
            recursos TEXT,
            avaliacao TEXT,
            criado_em TEXT NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()


with app.app_context():
    init_db()


@app.route("/")
def index():
    db = get_db()
    aulas = db.execute("SELECT * FROM aulas ORDER BY data DESC, id DESC").fetchall()
    return render_template("index.html", aulas=aulas)


@app.route("/aula/nova", methods=["GET", "POST"])
def nova_aula():
    if request.method == "POST":
        f = request.form
        if not f.get("titulo") or not f.get("disciplina") or not f.get("turma") or not f.get("data"):
            flash("Preencha título, disciplina, turma e data.", "erro")
            return render_template("form.html", aula=f, acao="Nova")
        db = get_db()
        db.execute(
            """INSERT INTO aulas (titulo, disciplina, turma, data, duracao, objetivos,
               conteudo, recursos, avaliacao, criado_em)
               VALUES (?,?,?,?,?,?,?,?,?,?)""",
            (
                f["titulo"].strip(),
                f["disciplina"].strip(),
                f["turma"].strip(),
                f["data"],
                int(f.get("duracao") or 50),
                f.get("objetivos", "").strip(),
                f.get("conteudo", "").strip(),
                f.get("recursos", "").strip(),
                f.get("avaliacao", "").strip(),
                datetime.utcnow().isoformat(timespec="seconds"),
            ),
        )
        db.commit()
        flash("Aula cadastrada com sucesso!", "ok")
        return redirect(url_for("index"))
    return render_template("form.html", aula=None, acao="Nova")


@app.route("/aula/<int:aula_id>")
def ver_aula(aula_id):
    db = get_db()
    aula = db.execute("SELECT * FROM aulas WHERE id = ?", (aula_id,)).fetchone()
    if not aula:
        return redirect(url_for("index"))
    return render_template("detalhe.html", aula=aula)


@app.route("/aula/<int:aula_id>/editar", methods=["GET", "POST"])
def editar_aula(aula_id):
    db = get_db()
    aula = db.execute("SELECT * FROM aulas WHERE id = ?", (aula_id,)).fetchone()
    if not aula:
        return redirect(url_for("index"))
    if request.method == "POST":
        f = request.form
        db.execute(
            """UPDATE aulas SET titulo=?, disciplina=?, turma=?, data=?, duracao=?,
               objetivos=?, conteudo=?, recursos=?, avaliacao=? WHERE id=?""",
            (
                f["titulo"].strip(),
                f["disciplina"].strip(),
                f["turma"].strip(),
                f["data"],
                int(f.get("duracao") or 50),
                f.get("objetivos", "").strip(),
                f.get("conteudo", "").strip(),
                f.get("recursos", "").strip(),
                f.get("avaliacao", "").strip(),
                aula_id,
            ),
        )
        db.commit()
        flash("Aula atualizada.", "ok")
        return redirect(url_for("ver_aula", aula_id=aula_id))
    return render_template("form.html", aula=aula, acao="Editar")


@app.route("/aula/<int:aula_id>/excluir", methods=["POST"])
def excluir_aula(aula_id):
    db = get_db()
    db.execute("DELETE FROM aulas WHERE id = ?", (aula_id,))
    db.commit()
    flash("Aula excluída.", "ok")
    return redirect(url_for("index"))


@app.route("/health")
def health():
    return {"status": "ok"}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 5000)), debug=True)
