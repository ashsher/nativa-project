"""
Vocabulary Mode - Spaced Repetition System (SRS)
"""
from flask import Blueprint, render_template, request, jsonify, session, redirect, url_for
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from services.vocabulary_service import (
    add_word_db, get_words_for_review_db, review_word_db,
    get_all_words_db, get_vocabulary_stats_db, delete_word_db
)
from services.translation_service import get_word_info
from services.auth_service import get_current_user
from models.database import User

vocabulary_bp = Blueprint('vocabulary', __name__, url_prefix='/vocabulary')

def require_login():
    """Check if user is logged in"""
    if 'user_id' not in session:
        return False
    return True

@vocabulary_bp.route('/')
def vocabulary_page():
    """Render vocabulary mode page"""
    # Require authentication
    if not require_login():
        return redirect(url_for('auth.login_page'))
    
    from config.languages import DEFAULT_LANGUAGE, get_all_texts
    
    language = session.get('language', DEFAULT_LANGUAGE)
    texts = get_all_texts(language)
    
    return render_template('modes/vocabulary.html', texts=texts, language=language)

@vocabulary_bp.route('/stats', methods=['GET'])
def get_stats():
    """Get vocabulary statistics"""
    if not require_login():
        return jsonify({'error': 'Not authenticated'}), 401
    
    try:
        user_id = session.get('user_id')
        stats = get_vocabulary_stats_db(user_id)
        return jsonify(stats)
    except Exception as e:
        print(f"❌ Error: {e}")
        return jsonify({'error': str(e)}), 500

@vocabulary_bp.route('/review-cards', methods=['GET'])
def get_review_cards():
    """Get cards due for review"""
    if not require_login():
        return jsonify({'error': 'Not authenticated'}), 401
    
    try:
        user_id = session.get('user_id')
        limit = request.args.get('limit', 20, type=int)
        cards = get_words_for_review_db(user_id, limit=limit)
        
        print(f"📚 Returning {len(cards)} cards for review (user_id: {user_id})")
        
        return jsonify({
            'success': True,
            'cards': cards,
            'count': len(cards)
        })
    except Exception as e:
        print(f"❌ Error: {e}")
        return jsonify({'error': str(e)}), 500

@vocabulary_bp.route('/review', methods=['POST'])
def submit_review():
    """Submit card review result"""
    if not require_login():
        return jsonify({'error': 'Not authenticated'}), 401
    
    try:
        user_id = session.get('user_id')
        data = request.json
        word_id = data.get('word_id')
        quality = data.get('quality')
        
        if quality is None or word_id is None:
            return jsonify({'error': 'Missing word_id or quality'}), 400
        
        result = review_word_db(user_id, word_id, quality)
        
        return jsonify(result)
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return jsonify({'error': str(e)}), 500

@vocabulary_bp.route('/add-word', methods=['POST'])
def add_word_route():
    """Add word to vocabulary"""
    if not require_login():
        return jsonify({'error': 'Not authenticated'}), 401
    
    try:
        user_id = session.get('user_id')
        data = request.json
        word = data.get('word', '').strip().lower()
        target_lang = data.get('target_lang', 'uz')
        
        if not word:
            return jsonify({'error': 'No word provided'}), 400
        
        # Get word info from translation service
        info = get_word_info(word, target_lang)
        
        # Add to database
        result = add_word_db(
            user_id=user_id,
            word=info['word'],
            translation=info['translation'],
            meaning=info['meaning'],
            pronunciation=info['pronunciation'],
            examples=info['examples'],
            source='manual'
        )
        
        return jsonify(result)
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return jsonify({'error': str(e)}), 500

@vocabulary_bp.route('/save-word', methods=['POST'])
def save_word():
    """Save word from Video/Reading mode"""
    if not require_login():
        return jsonify({'error': 'Not authenticated'}), 401
    
    try:
        user_id = session.get('user_id')
        data = request.json
        word = data.get('word', '').strip().lower()
        translation = data.get('translation', '')
        meaning = data.get('meaning', '')
        pronunciation = data.get('pronunciation', f"/{word}/")
        examples = data.get('examples', [])
        source = data.get('source', 'manual')  # 'video', 'reading', or 'manual'
        
        if not word:
            return jsonify({'error': 'No word provided'}), 400
        
        result = add_word_db(user_id, word, translation, meaning, pronunciation, examples, source)
        
        return jsonify(result)
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return jsonify({'error': str(e)}), 500

@vocabulary_bp.route('/all-words', methods=['GET'])
def get_all_words_route():
    """Get all vocabulary words"""
    if not require_login():
        return jsonify({'error': 'Not authenticated'}), 401
    
    try:
        user_id = session.get('user_id')
        words = get_all_words_db(user_id)
        return jsonify({
            'success': True,
            'words': words,
            'count': len(words)
        })
    except Exception as e:
        print(f"❌ Error: {e}")
        return jsonify({'error': str(e)}), 500

@vocabulary_bp.route('/delete-word/<int:word_id>', methods=['DELETE'])
def delete_word_route(word_id):
    """Delete a word"""
    if not require_login():
        return jsonify({'error': 'Not authenticated'}), 401
    
    try:
        user_id = session.get('user_id')
        result = delete_word_db(user_id, word_id)
        return jsonify(result)
    except Exception as e:
        print(f"❌ Error: {e}")
        return jsonify({'error': str(e)}), 500