import os
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# =====================================================================
# JANGAN DIUBAH (IDENTITY INJECTION)
# =====================================================================
nama_owner = os.environ.get('NAMA_PRAKTIKAN', 'Misterius')
nim_owner = os.environ.get('NIM_PRAKTIKAN', '00000000')

# =====================================================================
# DATA KATALOG (TEMA MUSIK)
# =====================================================================
katalog_data = {
    "nama": nama_owner,
    "nim": nim_owner,
    "katalog": {
        "judul_katalog": f"Playlist Musik Favorit {nama_owner}",
        "daftar_lagu": [
            "Boyz II Men - On Bended Knee",
            "Hindia - Cincin"
        ]
    }
}

# =====================================================================
# API ENDPOINT
# =====================================================================

# GET DATA
@app.route('/api/info', methods=['GET'])
def get_info():
    return jsonify(katalog_data)


# TAMBAH LAGU
@app.route('/api/add-item', methods=['POST'])
def add_item():
    data = request.get_json()
    new_item = data.get('item') if data else None

    if new_item:
        katalog_data["katalog"]["daftar_lagu"].append(new_item)
        return jsonify({
            "message": "Lagu berhasil ditambahkan!",
            "daftar_lagu": katalog_data["katalog"]["daftar_lagu"]
        }), 201

    return jsonify({"error": "Data tidak valid"}), 400


# =====================================================================
# RUN APP
# =====================================================================
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)