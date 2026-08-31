
from flask import Flask, jsonify
from random import randint
from datetime import datetime

app = Flask(__name__)

@app.after_request
def add_cors_headers(response):
    response.headers['Access-Control-Allow-Origin'] = '*'
    response.headers['Access-Control-Allow-Methods'] = 'GET, OPTIONS'
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type'
    return response

@app.route('/api/metrics')
def metrics():
    cpu = randint(32, 86)
    memory = randint(45, 92)
    storage = randint(38, 78)
    network = randint(18, 74)
    availability = 99 + randint(-1, 2)

    return jsonify({
        "cpu": cpu,
        "memory": memory,
        "storage": storage,
        "network": network,
        "availability": availability,
        "instances": 4,
        "updated_at": datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
