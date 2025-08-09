from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_URL = "https://sajumanseapi.onrender.com/jit_plugin/getSaju"
TEST_KEY = "test_key"  # 테스트 키 자리

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/result", methods=["POST"])
def result():
    name = request.form["name"]
    gender = request.form["gender"]
    year = int(request.form["year"])
    month = int(request.form["month"])
    day = int(request.form["day"])
    hour = int(request.form["hour"])

    params = {
        "y": year,
        "m": month,
        "d": day,
        "hh": hour,
        "calendar": "solar"
    }

    try:
        res = requests.get(API_URL, params=params)
        data = res.json()
        result_text = str(data)  # 테스트용 원본 데이터 출력
    except Exception as e:
        result_text = f"API 호출 오류: {e}"

    return render_template("result.html", name=name, result=result_text)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
