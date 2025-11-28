from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Data menu
menu = {
    "roti": 10000,
    "air mineral": 5000,
    "kopi": 15000,
    "mie instan": 8000,
    "snack": 12000
}

keranjang = {}
total_harga = 0

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    global total_harga, keranjang
    pesan = request.json["message"].lower().strip()
    response = ""

    if pesan == "menu":
        response = "<b>Daftar Menu:</b><br>"
        for item, harga in menu.items():
            response += f"{item.title()} - Rp{harga}<br>"
        response += "<br>Ketik nama item untuk memesan."

    elif pesan in menu:
        if pesan in keranjang:
            keranjang[pesan] += 1
        else:
            keranjang[pesan] = 1
        total_harga += menu[pesan]
        response = f"Ditambahkan 1 {pesan.title()} (Rp{menu[pesan]}). Total sementara: Rp{total_harga}"

    elif pesan == "selesai":
        if not keranjang:
            response = "Anda belum memesan apapun."
        else:
            ringkasan = "<b>Ringkasan Pesanan Anda:</b><br>"
            for item, jumlah in keranjang.items():
                ringkasan += f"{item.title()} x {jumlah} = Rp{menu[item]*jumlah}<br>"
            ringkasan += f"<b>Total Bayar: Rp{total_harga}</b><br>Terima kasih sudah berbelanja! 😊"
            response = ringkasan

    elif pesan == "keluar":
        response = "Terima kasih, sampai jumpa! 👋"

    else:
        response = "Saya tidak mengerti. Ketik 'menu' untuk melihat daftar menu."

    return jsonify({"reply": response, "total": total_harga})

if __name__ == "__main__":
    app.run(debug=True)
