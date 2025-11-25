from flask import Flask, render_template, request
from fuzzy import compute_irrigation

app = Flask(__name__)

@app.route('/', methods = ['GET'])
def index():
    return render_template('home.html')

@app.route("/calculate", methods=["GET", "POST"])
def home():
    result = None
    kelembaban_input = 0
    curah_hujan_input = 0
    if request.method == "POST":
        kelembaban_input = float(request.form.get("lembab", 0))
        curah_hujan_input = float(request.form.get("curah", 0))
        
        result = round(compute_irrigation(kelembaban_input, curah_hujan_input))

    return render_template("page.html", result=result, kelembaban = kelembaban_input, curah_hujan=curah_hujan_input)

if __name__ == "__main__":
    app.run(debug=True)
