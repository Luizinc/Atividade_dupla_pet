from datetime import datetime
from flask import Flask, render_template

app = Flask(__name__)


# Atualiza o ano automaticamente em todos os templates
@app.context_processor
def atualizar_data():
    return {'anoAtual': datetime.now().year}


@app.route('/')
def home():
    return render_template('home.html')


@app.route('/sobre')
def sobre():
    return render_template('sobre.html')


@app.route('/parceiros')
def parceiros():
    return render_template('parceiros.html')


@app.route('/servicos')
def servicos():
    return render_template('servicos.html')


if __name__ == '__main__':
    app.run(debug=True)