from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    return '<h1>🚀 Hello from Retro AI!</h1><p>Deployed automatically by 天才くん</p>', 200

@app.route('/health')
def health():
    return 'ok', 200

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 8080))
    app.run(host='0.0.0.0', port=port)
