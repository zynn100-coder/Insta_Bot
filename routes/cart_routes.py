from flask import Blueprint, abort
from core.db import get_db

cart_bp = Blueprint('cart', __name__)

@cart_bp.route('/cart/view/<cart_id>')
def view_cart(cart_id):
    db = get_db()
    cart = db.execute('SELECT * FROM carts WHERE id=?', (cart_id,)).fetchone()
    if not cart:
        abort(404, 'Cart not found')
    products = db.execute('SELECT * FROM products WHERE cart_id=?', (cart_id,)).fetchall()
    html = '<html><body><h1>Your Cart</h1><ul>'
    for p in products:
        html += f"<li>{p.get('product_name') or p.get('name') or 'Unnamed'}</li>"
    html += '</ul></body></html>'
    return html
