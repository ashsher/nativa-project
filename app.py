"""
Nativa - Language Learning Platform
Main Application
"""
from flask import Flask, render_template, session
import sys
import os

# Add project root to path
sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))

# Import configuration
try:
    from config.app_config import (
        SECRET_KEY, DEBUG, PORT,
        SQLALCHEMY_DATABASE_URI, SQLALCHEMY_TRACK_MODIFICATIONS
    )
    from config.languages import DEFAULT_LANGUAGE, get_all_texts
except ImportError:
    SECRET_KEY = 'nativa-dev-key-2025'
    DEBUG = True
    PORT = 5000
    SQLALCHEMY_DATABASE_URI = 'sqlite:///nativa.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DEFAULT_LANGUAGE = 'en'
    def get_all_texts(lang): return {}

# Initialize Flask app
app = Flask(__name__)
app.config['SECRET_KEY'] = SECRET_KEY
app.config['DEBUG'] = DEBUG
app.config['SQLALCHEMY_DATABASE_URI'] = SQLALCHEMY_DATABASE_URI
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = SQLALCHEMY_TRACK_MODIFICATIONS

# Initialize database
from models.database import db, init_db
init_db(app)

# Import and register mode blueprints
print("\n" + "=" * 60)
print("🎓 Nativa - Initializing Modes")
print("=" * 60)

# Authentication
try:
    from modes.auth_mode import auth_bp
    app.register_blueprint(auth_bp)
    print("✅ Authentication loaded")
except ImportError as e:
    print(f"❌ Authentication error: {e}")

# Video Mode
try:
    from modes.video_mode import video_bp
    app.register_blueprint(video_bp)
    print("✅ Video Mode loaded")
except ImportError as e:
    print(f"❌ Video Mode error: {e}")

# Reading Mode
try:
    from modes.reading_mode import reading_bp
    app.register_blueprint(reading_bp)
    print("✅ Reading Mode loaded")
except ImportError as e:
    print(f"❌ Reading Mode error: {e}")

# Vocabulary Mode
try:
    from modes.vocabulary_mode import vocabulary_bp
    app.register_blueprint(vocabulary_bp)
    print("✅ Vocabulary Mode loaded")
except ImportError as e:
    print(f"❌ Vocabulary Mode error: {e}")

# Main routes
@app.route('/')
def home():
    """Landing page"""
    language = session.get('language', DEFAULT_LANGUAGE)
    texts = get_all_texts(language)
    return render_template('home.html', texts=texts, language=language)

@app.route('/set-language/<lang>')
def set_language(lang):
    """Change interface language"""
    if lang in ['en', 'uz', 'ru']:
        session['language'] = lang
        print(f"✅ Language changed to: {lang}")
    from flask import redirect, request
    return redirect(request.referrer or '/')

# Context processor
@app.context_processor
def inject_globals():
    """Make variables available to all templates"""
    language = session.get('language', DEFAULT_LANGUAGE)
    texts = get_all_texts(language)
    return {
        'current_language': language,
        'texts': texts,
        'app_name': 'Nativa'
    }

if __name__ == '__main__':
    print("\n" + "=" * 60)
    print("🚀 Starting Nativa Server")
    print("=" * 60)
    print(f"📍 URL: http://localhost:{PORT}")
    print(f"🔧 Debug Mode: {DEBUG}")
    print("\n🎯 Available Features:")
    print("  📹 Video Mode: http://localhost:{}/video".format(PORT))
    print("  📖 Reading Mode: http://localhost:{}/reading".format(PORT))
    print("  📚 Vocabulary Mode: Coming Soon")
    print("  🗣️  Speaking Mode: Coming Soon")
    print("\n" + "=" * 60 + "\n")
    
    app.run(debug=DEBUG, port=PORT, host='0.0.0.0')