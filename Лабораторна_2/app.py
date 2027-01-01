from datetime import date, timedelta

import requests
from flask import Flask, request

app = Flask(__name__)
API_URL = "https://bank.gov.ua/NBU_Exchange/exchange_site"


def get_usd_rate(day):
    params = {
        "start": day.strftime("%Y%m%d"),
        "end": day.strftime("%Y%m%d"),
        "valcode": "usd",
        "json": "",
    }
    response = requests.get(API_URL, params=params, timeout=10)
    response.raise_for_status()
    data = response.json()[0]
    return f"USD на {data['exchangedate']}: {data['rate']} UAH"


@app.route("/currency")
def currency():
    if "today" in request.args:
        day = date.today()
    elif "yesterday" in request.args:
        day = date.today() - timedelta(days=1)
    else:
        return "Використовуйте /currency?today або /currency?yesterday", 400

    try:
        return get_usd_rate(day)
    except (requests.RequestException, ValueError, IndexError, KeyError):
        return "Не вдалося отримати курс від НБУ", 502


if __name__ == "__main__":
    app.run(port=8000)
