from flask import Flask, request, jsonify
from backend import nlp_parser, test_generator, test_verifier, feedback_trainer
app = Flask(__name__)

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status':'ok'})

@app.route('/generate', methods=['POST'])
def generate():
    data = request.json or {}
    spec_path = data.get('spec_path')
    if not spec_path:
        return jsonify({'error':'spec_path required'}), 400
    entities = nlp_parser.parse_spec(spec_path)
    tests = test_generator.generate_tests(entities)
    return jsonify({'tests': tests})

@app.route('/simulate', methods=['POST'])
def simulate():
    body = request.json or {}
    tests = body.get('tests')
    if tests is None:
        return jsonify({'error':'tests required'}), 400
    results = test_verifier.run_tests(tests)
    return jsonify({'results': results})

@app.route('/feedback', methods=['POST'])
def feedback():
    body = request.json or {}
    results = body.get('results')
    if results is None:
        return jsonify({'error':'results required'}), 400
    feedback_trainer.train_from_results(results)
    return jsonify({'status':'trained'})

if __name__ == '__main__':
    app.run(port=8000)
