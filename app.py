from flask import Flask, render_template

app = Flask(__name__)

# 1. Route Home (Halaman Utama)
@app.route('/')
def home():
    return render_template('index.html')

# 2. Route Profil
@app.route('/profil')
def profil():
    return render_template('profil.html')

# 3. Route Kontak
@app.route('/kontak')
def kontak():
    return render_template('kontak.html')

if __name__ == '__main__':
    app.run(debug=True)

    #WEBSITE SEDRHANA FLASK