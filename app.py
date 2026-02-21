from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

def calculate_risk(exposure, weak_password, data_leakage):
    risk = (exposure * 0.4) + (weak_password * 0.3) + (data_leakage * 0.3)
    return round(risk, 2)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    data = request.json

    exposure = float(data["exposure"])
    weak_password = float(data["weak_password"])
    data_leakage = float(data["data_leakage"])

    risk_score = calculate_risk(exposure, weak_password, data_leakage)

    if risk_score < 4:
        level = "Low Risk"
    elif risk_score < 7:
        level = "Medium Risk"
    else:
        level = "High Risk"

    return jsonify({
        "risk_score": risk_score,
        "level": level
    })

if __name__ == "__main__":
    app.run(debug=True, port = 5001)
