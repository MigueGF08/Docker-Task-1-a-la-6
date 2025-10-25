#!/usr/bin/env python3
from flask import Flask
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def home():
    return f'''
    <h1>🐍 Python Flask App in Docker</h1>
    <p>Current time: {datetime.now()}</p>
    <p>This app is running in a Docker container!</p>
    '''

@app.route('/health')
def health():
    return {'status': 'healthy', 'timestamp': datetime.now().isoformat()}

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
