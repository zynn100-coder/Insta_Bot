from flask import Flask
from core.db import close_db
from routes.health_routes import health_bp
from routes.reel_routes import reel_bp
from routes.image_routes import image_bp
from routes.cart_routes import cart_bp
from routes.prices_routes import prices_bp

app = Flask(__name__)
app.teardown_appcontext(close_db)

# Register blueprints
app.register_blueprint(health_bp)
app.register_blueprint(reel_bp)
app.register_blueprint(image_bp)
app.register_blueprint(cart_bp)
app.register_blueprint(prices_bp)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
