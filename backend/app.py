from flask import Flask, render_template
from config import Config

# Blueprints (we will create code inside these files later)
from routes.auth import auth_bp
from routes.charities import charities_bp
from routes.donations import donations_bp
from routes.feed import feed_bp

app = Flask(__name__)
app.config.from_object(Config)

# Register blueprints
app.register_blueprint(auth_bp, url_prefix="/auth")
app.register_blueprint(charities_bp, url_prefix="/charities")
app.register_blueprint(donations_bp, url_prefix="/donate")
app.register_blueprint(feed_bp, url_prefix="/feed")

@app.route('/')
def index():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
