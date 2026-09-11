#!/usr/bin/env python3
import json
import math
import os
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse

try:
    import numpy as np
    from sklearn.linear_model import LinearRegression
    HAS_SKLEARN = True
except Exception:  # pragma: no cover - fallback for fresh Python installs
    np = None
    LinearRegression = None
    HAS_SKLEARN = False

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))
INDEX_PATH = os.path.join(ROOT_DIR, "index.html")

CROPS = ["Rice", "Wheat", "Tomato", "Onion", "Potato", "Chili", "Grapes", "Mango"]
LOCATIONS = ["Nashik", "Pune", "Ahmednagar", "Satara", "Aurangabad", "Nagpur"]
SEASONS = ["Kharif", "Rabi", "Summer", "Monsoon"]
QUALITY_SCORES = {"A": 1.0, "B": 0.72, "C": 0.5}

HISTORICAL_DATA = [
    {"crop": "Rice", "quality": "A", "quantity_kg": 500, "location": "Nashik", "season": "Kharif", "price_per_kg": 29.5},
    {"crop": "Rice", "quality": "B", "quantity_kg": 720, "location": "Nashik", "season": "Kharif", "price_per_kg": 27.1},
    {"crop": "Rice", "quality": "A", "quantity_kg": 640, "location": "Pune", "season": "Rabi", "price_per_kg": 30.8},
    {"crop": "Rice", "quality": "C", "quantity_kg": 830, "location": "Pune", "season": "Rabi", "price_per_kg": 23.9},
    {"crop": "Wheat", "quality": "A", "quantity_kg": 600, "location": "Ahmednagar", "season": "Rabi", "price_per_kg": 25.8},
    {"crop": "Wheat", "quality": "B", "quantity_kg": 760, "location": "Ahmednagar", "season": "Rabi", "price_per_kg": 23.7},
    {"crop": "Wheat", "quality": "A", "quantity_kg": 820, "location": "Satara", "season": "Summer", "price_per_kg": 26.6},
    {"crop": "Wheat", "quality": "C", "quantity_kg": 530, "location": "Satara", "season": "Summer", "price_per_kg": 20.5},
    {"crop": "Tomato", "quality": "A", "quantity_kg": 420, "location": "Nashik", "season": "Summer", "price_per_kg": 34.9},
    {"crop": "Tomato", "quality": "B", "quantity_kg": 470, "location": "Nashik", "season": "Summer", "price_per_kg": 31.3},
    {"crop": "Tomato", "quality": "A", "quantity_kg": 540, "location": "Pune", "season": "Monsoon", "price_per_kg": 33.4},
    {"crop": "Tomato", "quality": "C", "quantity_kg": 430, "location": "Pune", "season": "Monsoon", "price_per_kg": 27.1},
    {"crop": "Onion", "quality": "A", "quantity_kg": 650, "location": "Nagpur", "season": "Kharif", "price_per_kg": 22.2},
    {"crop": "Onion", "quality": "B", "quantity_kg": 710, "location": "Nagpur", "season": "Kharif", "price_per_kg": 20.7},
    {"crop": "Onion", "quality": "A", "quantity_kg": 820, "location": "Aurangabad", "season": "Rabi", "price_per_kg": 24.4},
    {"crop": "Onion", "quality": "C", "quantity_kg": 760, "location": "Aurangabad", "season": "Rabi", "price_per_kg": 18.6},
    {"crop": "Potato", "quality": "A", "quantity_kg": 500, "location": "Pune", "season": "Rabi", "price_per_kg": 19.7},
    {"crop": "Potato", "quality": "B", "quantity_kg": 620, "location": "Pune", "season": "Rabi", "price_per_kg": 18.4},
    {"crop": "Potato", "quality": "A", "quantity_kg": 700, "location": "Nagpur", "season": "Kharif", "price_per_kg": 18.0},
    {"crop": "Potato", "quality": "C", "quantity_kg": 580, "location": "Nagpur", "season": "Kharif", "price_per_kg": 15.8},
    {"crop": "Chili", "quality": "A", "quantity_kg": 280, "location": "Nashik", "season": "Rabi", "price_per_kg": 45.1},
    {"crop": "Chili", "quality": "B", "quantity_kg": 360, "location": "Nashik", "season": "Rabi", "price_per_kg": 39.9},
    {"crop": "Chili", "quality": "A", "quantity_kg": 430, "location": "Ahmednagar", "season": "Summer", "price_per_kg": 44.8},
    {"crop": "Chili", "quality": "C", "quantity_kg": 540, "location": "Ahmednagar", "season": "Summer", "price_per_kg": 34.2},
    {"crop": "Grapes", "quality": "A", "quantity_kg": 300, "location": "Nashik", "season": "Monsoon", "price_per_kg": 52.4},
    {"crop": "Grapes", "quality": "B", "quantity_kg": 390, "location": "Nashik", "season": "Monsoon", "price_per_kg": 48.2},
    {"crop": "Grapes", "quality": "A", "quantity_kg": 480, "location": "Satara", "season": "Summer", "price_per_kg": 50.7},
    {"crop": "Grapes", "quality": "C", "quantity_kg": 430, "location": "Satara", "season": "Summer", "price_per_kg": 41.8},
    {"crop": "Mango", "quality": "A", "quantity_kg": 340, "location": "Aurangabad", "season": "Summer", "price_per_kg": 61.2},
    {"crop": "Mango", "quality": "B", "quantity_kg": 410, "location": "Aurangabad", "season": "Summer", "price_per_kg": 55.4},
    {"crop": "Mango", "quality": "A", "quantity_kg": 500, "location": "Nagpur", "season": "Monsoon", "price_per_kg": 58.9},
    {"crop": "Mango", "quality": "C", "quantity_kg": 470, "location": "Nagpur", "season": "Monsoon", "price_per_kg": 49.6},
]

BUYERS = [
    {"name": "Sahyadri Fresh", "distance_km": 18, "demand_index": 96, "margin_bias": 0.04, "crop_bias": {"Tomato": 1.06, "Grapes": 1.04, "Mango": 1.08}},
    {"name": "AgriNova Co-op", "distance_km": 26, "demand_index": 91, "margin_bias": 0.02, "crop_bias": {"Rice": 1.03, "Wheat": 1.05, "Onion": 1.02}},
    {"name": "FarmForge Buyers", "distance_km": 14, "demand_index": 89, "margin_bias": 0.03, "crop_bias": {"Chili": 1.1, "Tomato": 1.04, "Grapes": 1.08}},
    {"name": "Krishi Connect", "distance_km": 32, "demand_index": 87, "margin_bias": 0.01, "crop_bias": {"Potato": 1.09, "Rice": 1.06, "Onion": 1.04}},
]


class PriceModel:
    def __init__(self):
        self.crops = CROPS
        self.locations = LOCATIONS
        self.seasons = SEASONS
        self.quality_order = ["A", "B", "C"]
        self.trained_model = None
        self.coefficients = None
        self.training_rmse = 0.0
        self._fit(HISTORICAL_DATA)

    def _feature_vector(self, crop, quantity_kg, quality, location, season):
        quality_value = QUALITY_SCORES.get(quality.upper(), 0.72)
        vector = [1.0, quantity_kg / 100.0, quality_value]
        for crop_name in self.crops:
            vector.append(1.0 if crop_name.lower() == str(crop).lower() else 0.0)
        for location_name in self.locations:
            vector.append(1.0 if location_name.lower() == str(location).lower() else 0.0)
        for season_name in self.seasons:
            vector.append(1.0 if season_name.lower() == str(season).lower() else 0.0)
        return vector

    def _fit(self, rows):
        xs = []
        ys = []
        for row in rows:
            xs.append(self._feature_vector(row["crop"], row["quantity_kg"], row["quality"], row["location"], row["season"]))
            ys.append(float(row["price_per_kg"]))

        if HAS_SKLEARN and LinearRegression is not None:
            x_matrix = np.asarray(xs, dtype=float)
            y_vector = np.asarray(ys, dtype=float)
            self.trained_model = LinearRegression()
            self.trained_model.fit(x_matrix, y_vector)
            preds = self.trained_model.predict(x_matrix)
            self.training_rmse = float(np.sqrt(np.mean((preds - y_vector) ** 2)))
            return

        self.coefficients = self._ols_coefficients(xs, ys)
        self.training_rmse = self._rmse(xs, ys, self.coefficients)

    def _ols_coefficients(self, xs, ys):
        feature_count = len(xs[0])
        xtx = [[0.0 for _ in range(feature_count)] for _ in range(feature_count)]
        xty = [0.0 for _ in range(feature_count)]

        for row, target in zip(xs, ys):
            for i in range(feature_count):
                xty[i] += row[i] * target
                for j in range(feature_count):
                    xtx[i][j] += row[i] * row[j]

        augmented = [xtx[i] + [xty[i]] for i in range(feature_count)]
        for pivot_index in range(feature_count):
            pivot_row = max(range(pivot_index, feature_count), key=lambda idx: abs(augmented[idx][pivot_index]))
            if abs(augmented[pivot_row][pivot_index]) < 1e-9:
                continue
            augmented[pivot_index], augmented[pivot_row] = augmented[pivot_row], augmented[pivot_index]
            pivot_value = augmented[pivot_index][pivot_index]
            for j in range(pivot_index, feature_count + 1):
                augmented[pivot_index][j] /= pivot_value
            for row_index in range(feature_count):
                if row_index == pivot_index:
                    continue
                factor = augmented[row_index][pivot_index]
                if abs(factor) < 1e-9:
                    continue
                for j in range(pivot_index, feature_count + 1):
                    augmented[row_index][j] -= factor * augmented[pivot_index][j]
        return [augmented[i][feature_count] for i in range(feature_count)]

    def _rmse(self, xs, ys, coefficients):
        errors = []
        for row, target in zip(xs, ys):
            predicted = sum(coef * value for coef, value in zip(coefficients, row))
            errors.append((predicted - target) ** 2)
        return math.sqrt(sum(errors) / len(errors)) if errors else 0.0

    def predict(self, crop, quantity_kg, quality, location, season="Rabi"):
        features = self._feature_vector(crop, quantity_kg, quality, location, season)
        if self.trained_model is not None:
            return float(self.trained_model.predict(np.asarray([features], dtype=float))[0])
        return float(sum(coef * value for coef, value in zip(self.coefficients, features)))

    def confidence(self):
        return max(0.72, min(0.96, 0.92 - (self.training_rmse / 20.0)))


MODEL = PriceModel()


def make_response(status, payload):
    body = json.dumps(payload).encode("utf-8")
    return body, status


def parse_json_body(handler):
    if "Content-Length" not in handler.headers:
        return {}
    try:
        length = int(handler.headers["Content-Length"])
    except ValueError:
        return {}
    raw = handler.rfile.read(length)
    if not raw:
        return {}
    try:
        return json.loads(raw.decode("utf-8"))
    except json.JSONDecodeError:
        return {}


def normalize_value(raw_value, default):
    try:
        return float(raw_value)
    except (TypeError, ValueError):
        return default


def compute_range(predicted_price, spread=0.12):
    spread_amount = predicted_price * spread
    return {
        "low": round(predicted_price - spread_amount, 2),
        "high": round(predicted_price + spread_amount, 2),
    }


def make_explanation(crop, quantity_kg, quality, location, predicted_price, season):
    quality_label = quality.upper()
    return (
        f"Recent {crop} sales in {location} are tracking above the regional baseline, with {quality_label} grading and a {quantity_kg} kg harvest load "
        f"lifting the fair-price signal to ₹{predicted_price:.2f}/kg for the {season} cycle."
    )


def build_matches(crop, quantity_kg, predicted_price, location):
    results = []
    for buyer in BUYERS:
        bias = buyer["crop_bias"].get(crop, 1.0)
        distance_factor = max(0.86, 1.18 - (buyer["distance_km"] / 100.0))
        demand_factor = 1 + ((buyer["demand_index"] - 80) / 180.0)
        offer = predicted_price * bias * distance_factor * demand_factor * (1 + buyer["margin_bias"])
        results.append({
            "name": buyer["name"],
            "distance_km": buyer["distance_km"],
            "demand_index": buyer["demand_index"],
            "offer_per_kg": round(offer, 2),
            "quantity_kg": int(quantity_kg),
            "logistics": "Direct pickup" if buyer["distance_km"] < 20 else "Logistics transfer",
            "location": location,
            "badge": "High demand" if buyer["demand_index"] > 90 else "Active",
        })
    return sorted(results, key=lambda item: item["offer_per_kg"], reverse=True)


ACTIVITY = [
    {
        "id": "ORD-1048",
        "buyer": "Sahyadri Fresh",
        "crop": "Tomato",
        "quantity_kg": 480,
        "status": "Confirmed",
        "price_per_kg": 33.2,
        "time": "08:42 AM",
        "notes": "Truck assigned",
    },
    {
        "id": "ORD-1047",
        "buyer": "Krishi Connect",
        "crop": "Rice",
        "quantity_kg": 610,
        "status": "Packed",
        "price_per_kg": 29.4,
        "time": "Yesterday",
        "notes": "Quality check signed",
    },
]


class DemoHTTPHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        parsed = urlparse(self.path)
        path = parsed.path

        if path in ("/", "/index.html"):
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.end_headers()
            with open(INDEX_PATH, "rb") as html_file:
                self.wfile.write(html_file.read())
            return

        if path == "/api/health":
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            self.wfile.write(json.dumps({"status": "ok", "model": "linear-regression", "sklearn": HAS_SKLEARN}).encode("utf-8"))
            return

        self.send_response(404)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json.dumps({"error": "Not found"}).encode("utf-8"))

    def do_POST(self):
        parsed = urlparse(self.path)
        path = parsed.path
        payload = parse_json_body(self)

        if path == "/api/predict":
            crop = str(payload.get("crop") or "Tomato").strip()
            quantity = normalize_value(payload.get("quantity_kg") or payload.get("quantity"), 500)
            quality = str(payload.get("quality") or "A").upper()
            location = str(payload.get("location") or "Nashik").strip()
            season = str(payload.get("season") or "Rabi").strip() or "Rabi"

            if crop not in CROPS:
                crop = "Tomato"
            if quality not in QUALITY_SCORES:
                quality = "A"
            if location not in LOCATIONS:
                location = "Nashik"

            predicted_price = MODEL.predict(crop, quantity, quality, location, season)
            range_values = compute_range(predicted_price)
            confidence = MODEL.confidence()
            farmer_share = min(0.82, max(0.66, 0.74 + (QUALITY_SCORES[quality] * 0.1)))
            middleman_share = 1.0 - farmer_share

            response_payload = {
                "crop": crop,
                "quantity_kg": int(quantity),
                "quality": quality,
                "location": location,
                "season": season,
                "predicted_price_per_kg": round(predicted_price, 2),
                "price_range": {"low": round(range_values["low"], 2), "high": round(range_values["high"], 2)},
                "confidence": round(confidence, 4),
                "farmer_share": round(farmer_share, 3),
                "middleman_share": round(middleman_share, 3),
                "explanation": make_explanation(crop, quantity, quality, location, predicted_price, season),
                "sparkline": [62, 68, 71, 81, 86, 92, 94, 103, 101, 108],
                "matches": build_matches(crop, quantity, predicted_price, location),
            }
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            self.wfile.write(json.dumps(response_payload).encode("utf-8"))
            return

        if path == "/api/send_offer":
            buyer = str(payload.get("buyer") or "Sahyadri Fresh")
            crop = str(payload.get("crop") or "Tomato")
            quantity = normalize_value(payload.get("quantity_kg") or payload.get("quantity"), 500)
            offered = normalize_value(payload.get("offer_per_kg") or payload.get("offer"), 32.4)
            order_id = f"ORD-{1000 + len(ACTIVITY)}"
            entry = {
                "id": order_id,
                "buyer": buyer,
                "crop": crop,
                "quantity_kg": int(quantity),
                "status": "Offer accepted",
                "price_per_kg": round(offered, 2),
                "time": "Now",
                "notes": "Buyer approval in progress",
            }
            ACTIVITY.insert(0, entry)
            self.send_response(200)
            self.send_header("Content-Type", "application/json; charset=utf-8")
            self.end_headers()
            self.wfile.write(json.dumps({"status": "success", "message": f"Offer sent to {buyer}", "activity": ACTIVITY[:5]}).encode("utf-8"))
            return

        self.send_response(404)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.end_headers()
        self.wfile.write(json.dumps({"error": "Not found"}).encode("utf-8"))

    def log_message(self, format, *args):
        return


def main():
    server = ThreadingHTTPServer(("0.0.0.0", 8000), DemoHTTPHandler)
    print("KisanLink demo running at http://127.0.0.1:8000")
    server.serve_forever()


if __name__ == "__main__":
    main()
