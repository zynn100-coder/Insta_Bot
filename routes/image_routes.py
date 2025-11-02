from flask import Blueprint, request, jsonify, current_app
from pipelines.image_pipeline import process_image_pipeline

image_bp = Blueprint('image', __name__)

@image_bp.route('/process/image', methods=['POST'])
def process_image_endpoint():
    file = request.files.get('image')
    if not file:
        return jsonify({'error': 'no image provided'}), 400
    try:
        result = process_image_pipeline(file)
        return jsonify(result), 200
    except Exception as e:
        current_app.logger.exception("Image processing failed")
        return jsonify({'error': str(e)}), 500
