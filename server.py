import ssl
import argparse
import urllib.request
from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/stocks-data.json')
def get_data():
    try:
        url = "https://api.open-meteo.com/v1/forecast?latitude=55.75&longitude=37.62&current_weather=true"
        with urllib.request.urlopen(url) as response:
            return response.read()
    except Exception:
        return jsonify({"error": "Failed to fetch real data"})

if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--cert', choices=['valid', 'invalid'], default='valid', 
                        help='Выбор сертификата: valid (Certificate A) или invalid (Certificate B)')
    args = parser.parse_args()

    if args.cert == 'valid':
        cert_file, key_file = 'valid_cert.pem', 'valid_key.pem'
        print("Запуск сервера с валидным сертификатом (Certificate A)")
    else:
        cert_file, key_file = 'invalid_cert.pem', 'invalid_key.pem'
        print("Запуск сервера с невалидным сертификатом (Certificate B)")

    context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
    context.load_cert_chain(cert_file, key_file)
    
    app.run(host='127.0.0.1', port=8443, ssl_context=context)