from rembg import remove;
from flask import Flask, render_template

app = Flask(__name__,template_folder='pages',static_folder='public');

@app.post('/')
def home() :
    return render_template('index.html')


if __name__ == '__main__' :
    app.run(debug=True)