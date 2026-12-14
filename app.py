from flask import Flask,render_template
from datetime import datetime
app=Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/sobre')
def sobre ():
    return render_template(sobre.html)

@app.route('/parceiros')
def parceiros ():
    return render_template(parceiros.html)
if __name__ == '__main__':
    app.run(debug=True)