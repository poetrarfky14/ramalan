from flask import Flask, render_template, request, url_for

app = Flask(__name__)

@app.route('/')
def index():
    return (
        "NILAI MAHASISWA STT MANDALA!<br>"
        f'<a href="{url_for("input_nilai")}">Input Nilai</a>'
    )

@app.route('/input_nilai', methods=['GET', 'POST'])
def input_nilai():
    if request.method == 'POST':
        nama = request.form['nama']
        nilai = request.form['nilai']
        return f"Nilai {nama} adalah {nilai}"
    return render_template('input_nilai.html')

if __name__ == '_main_':
    app.run(debug=True)