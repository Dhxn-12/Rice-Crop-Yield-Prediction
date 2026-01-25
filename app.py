from flask import Flask, render_template, request, redirect, url_for, jsonify, session
import os
import pickle
import numpy as np
import sqlite3
import rasterio
import pandas as pd
import time

app = Flask(__name__)
app.secret_key = "super_secret_key_123"

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# Load model and data ONCE
model = pickle.load(open("models/crop_model.pkl", "rb"))
avg_yield = pd.read_csv("final_satellite_dataset.csv")["yield"].mean()


@app.route("/")
def home():
    return redirect(url_for("login"))


@app.route("/login", methods=["GET", "POST"])
def login():
    error = None
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        conn = sqlite3.connect("users.db")
        c = conn.cursor()
        c.execute(
            "SELECT * FROM users WHERE username=? AND password=?",
            (username, password),
        )
        user = c.fetchone()
        conn.close()

        if user:
            session["username"] = username
            return redirect(url_for("main"))
        else:
            error = "Invalid username or password"

    return render_template("login.html", error=error)

@app.route("/signup", methods=["GET", "POST"])
def signup():
    error = None
    if request.method == "POST":
        username = request.form["username"]
        email = request.form["email"]
        password = request.form["password"]

        conn = sqlite3.connect("users.db")
        c = conn.cursor()

        # Create table if it doesn't exist
        c.execute("""CREATE TABLE IF NOT EXISTS users (
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        username TEXT UNIQUE,
                        email TEXT,
                        password TEXT
                     )""")

        # Check if username already exists
        c.execute("SELECT * FROM users WHERE username=?", (username,))
        if c.fetchone():
            error = "Username already exists!"
        else:
            # Insert new user
            c.execute(
                "INSERT INTO users (username, email, password) VALUES (?, ?, ?)",
                (username, email, password)
            )
            conn.commit()
            conn.close()
            return redirect(url_for("login"))

        conn.close()

    return render_template("signup.html", error=error)


@app.route("/main")
def main():
    print("🔥 /predict HIT")
    if "username" not in session:
        return redirect(url_for("login"))

    return render_template("main.html", username=session["username"])


@app.route("/predict", methods=["POST"])
def predict():
    print("🔥 /predict HIT")
    files = request.files.getlist("image")

    if not files:
        return jsonify({"error": "No images uploaded"}), 400

    results = []

    for file in files:
        path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
        file.save(path)

        try:
            # ✅ FAST & SAFE raster read
            with rasterio.open(path) as src:
                if src.count < 2:
                    results.append({
                        "filename": file.filename,
                        "error": "At least 2 bands required"
                    })
                    continue

                ndvi_band = src.read(1, out_dtype="float32").copy()
                evi_band = src.read(2, out_dtype="float32").copy()

            # ✅ Calculations (file already closed)
            ndvi = float(np.nanmean(ndvi_band))
            evi = float(np.nanmean(evi_band))

            X = np.array([[0, 0, ndvi, evi]])
            pred = float(model.predict(X)[0])

            if ndvi > 0.6:
                health = "Healthy 🌱"
            elif ndvi > 0.4:
                health = "Moderate ⚠️"
            else:
                health = "Poor ❌"

            results.append({
                "filename": file.filename,
                "ndvi": round(ndvi, 3),
                "evi": round(evi, 3),
                "predicted_yield": round(pred, 2),
                "average_yield": round(avg_yield, 2),
                "crop_health": health
            })

        except Exception as e:
            results.append({
                "filename": file.filename,
                "error": str(e)
            })

        finally:
            # ✅ Windows-safe delete
            time.sleep(0.05)
            if os.path.exists(path):
                try:
                    os.remove(path)
                except PermissionError:
                    pass

    return jsonify(results)


@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))


if __name__ == "__main__":
    # ✅ CRITICAL FIX
    app.run(debug=False, threaded=True)

