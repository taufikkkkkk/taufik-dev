import os
from flask import Flask, render_template

app = Flask(__name__)
app.config["SECRET_KEY"] = os.environ.get("SECRET_KEY", "taufik-dev-secure-key-2026-change-in-prod")


@app.after_request
def add_security_headers(response):
    # Mencegah website di-embed dalam iframe situs lain (Anti-Clickjacking)
    response.headers["X-Frame-Options"] = "DENY"
    # Mencegah browser menebak tipe konten/MIME berbahaya (Anti-MIME Sniffing)
    response.headers["X-Content-Type-Options"] = "nosniff"
    # Memaksa browser selalu menggunakan koneksi HTTPS terenkripsi
    response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
    # Membatasi pengiriman informasi URL asal saat klik link eksternal
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    # Memblokir akses kamera, mikrofon, dan lokasi dari skrip yang tidak diizinkan
    response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
    return response


@app.route("/")
def index():
    return render_template("index.html")


@app.errorhandler(404)
def page_not_found(e):
    return render_template("index.html"), 404


if __name__ == "__main__":
    app.run(debug=False)