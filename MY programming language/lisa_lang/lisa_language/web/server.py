from flask import Flask, request, jsonify
from pathlib import Path
import sys

# Add parent directory to path to import lisa.py
sys.path.append(str(Path(__file__).parent.parent))
from lisa import LisaInterpreter

app = Flask(__name__)
interpreter = LisaInterpreter()

@app.route('/')
def home():
    return app.send_static_file('index.html')

@app.route('/run', methods=['POST'])
def run_code():
    try:
        code = request.json.get('code', '')
        result = interpreter.run(code)
        return jsonify({'result': str(result), 'error': None})
    except Exception as e:
        return jsonify({'result': None, 'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True)
