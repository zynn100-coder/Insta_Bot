from flask import Blueprint, request, jsonify
from services.price_service import find_prices_for_product_enhanced

prices_bp = Blueprint('prices', __name__)

@prices_bp.route('/prices/find', methods=['POST'])
def prices_find():
    body = request.get_json(force=True)
    name = body.get('product_name')
    brand = body.get('brand')
    if not name:
        return jsonify({'error': 'product_name required'}), 400
    res = find_prices_for_product_enhanced(name, brand=brand)
    return jsonify({'results': res})
