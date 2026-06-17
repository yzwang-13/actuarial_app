from flask import Flask, request, jsonify
import csv

app = Flask(__name__)

with open("actuarial_base_rate_table.csv") as f:
    RATES = {(r["AgeBand"], r["Gender"]): float(r["BaseMonthlyPremiumAUD"]) for r in csv.DictReader(f)}

@app.get("/healthz")
def healthz():
    return jsonify({"status": "ok"})

@app.post("/v1/rates/base-premium")
def base_premium():
    body = request.get_json(force=True)
    key = (body.get("ageBand"), body.get("gender"))
    rate = RATES.get(key)
    if rate is None:
        return jsonify({"error": f"No rate found for {key}"}), 404
    return jsonify({"baseMonthlyPremium": rate, "currency": "AUD"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080)