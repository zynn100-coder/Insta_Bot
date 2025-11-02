from flask import Blueprint, request, jsonify, current_app
from pipelines.reel_pipeline import process_reel_pipeline

reel_bp = Blueprint('reel', __name__)

@reel_bp.route('/process/reel', methods=['POST'])
def process_reel_endpoint():
    body = request.get_json(force=True)
    reel_url = body.get('reel_url')
    if not reel_url:
        return jsonify({'error': 'reel_url required'}), 400
    try:
        res = process_reel_pipeline(reel_url)
        return jsonify(res), 200
    except Exception as e:
        current_app.logger.exception('Reel processing failed')
        return jsonify({'error': str(e)}), 500
