"""
Authentication Mode - Login, Register, Telegram Auth
"""
from flask import Blueprint, render_template, request, jsonify, session, redirect, url_for
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from models.database import db, User
from services.auth_service import (
    verify_telegram_auth, create_or_update_telegram_user,
    create_regular_user, authenticate_user, get_current_user
)
from config.app_config import TELEGRAM_BOT_TOKEN

auth_bp = Blueprint('auth', __name__, url_prefix='/auth')

@auth_bp.route('/login', methods=['GET'])
def login_page():
    """Login page"""
    from config.languages import DEFAULT_LANGUAGE, get_all_texts
    
    language = session.get('language', DEFAULT_LANGUAGE)
    texts = get_all_texts(language)
    
    return render_template('auth/login.html', texts=texts, language=language)

@auth_bp.route('/register', methods=['GET'])
def register_page():
    """Register page"""
    from config.languages import DEFAULT_LANGUAGE, get_all_texts
    
    language = session.get('language', DEFAULT_LANGUAGE)
    texts = get_all_texts(language)
    
    return render_template('auth/register.html', texts=texts, language=language)

@auth_bp.route('/telegram-auth', methods=['POST'])
def telegram_auth():
    """Authenticate via Telegram Mini App"""
    try:
        data = request.json
        init_data = data.get('initData')
        
        if not init_data:
            return jsonify({'error': 'No init data provided'}), 400
        
        # Verify Telegram authentication
        is_valid, user_data = verify_telegram_auth(init_data, TELEGRAM_BOT_TOKEN)
        
        if not is_valid:
            return jsonify({'error': 'Invalid Telegram authentication'}), 401
        
        # Create or update user
        user = create_or_update_telegram_user(user_data, db, User)
        
        # Set session
        session['user_id'] = user.id
        session['username'] = user.username
        session['is_telegram'] = True
        
        print(f"✅ Telegram user logged in: {user.username}")
        
        return jsonify({
            'success': True,
            'user': user.to_dict()
        })
    
    except Exception as e:
        print(f"❌ Telegram auth error: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/login', methods=['POST'])
def login():
    """Regular login"""
    try:
        data = request.json
        username = data.get('username', '').strip()
        password = data.get('password', '')
        
        if not username or not password:
            return jsonify({'error': 'Username and password required'}), 400
        
        user = authenticate_user(username, password, User)
        
        if not user:
            return jsonify({'error': 'Invalid username or password'}), 401
        
        # Set session
        session['user_id'] = user.id
        session['username'] = user.username
        session['is_telegram'] = False
        
        print(f"✅ User logged in: {user.username}")
        
        return jsonify({
            'success': True,
            'user': user.to_dict()
        })
    
    except Exception as e:
        print(f"❌ Login error: {e}")
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/register', methods=['POST'])
def register():
    """Register new user"""
    try:
        data = request.json
        email = data.get('email', '').strip()
        username = data.get('username', '').strip()
        password = data.get('password', '')
        full_name = data.get('full_name', '').strip()
        
        if not all([email, username, password, full_name]):
            return jsonify({'error': 'All fields are required'}), 400
        
        success, result = create_regular_user(email, username, password, full_name, db, User)
        
        if not success:
            return jsonify({'error': result}), 400
        
        user = result
        
        # Auto login after registration
        session['user_id'] = user.id
        session['username'] = user.username
        session['is_telegram'] = False
        
        print(f"✅ User registered and logged in: {user.username}")
        
        return jsonify({
            'success': True,
            'user': user.to_dict()
        })
    
    except Exception as e:
        print(f"❌ Registration error: {e}")
        return jsonify({'error': str(e)}), 500

@auth_bp.route('/logout', methods=['POST'])
def logout():
    """Logout user"""
    username = session.get('username', 'Unknown')
    session.clear()
    print(f"✅ User logged out: {username}")
    
    return jsonify({'success': True})

@auth_bp.route('/current-user', methods=['GET'])
def current_user():
    """Get current logged-in user"""
    user = get_current_user(User)
    
    if not user:
        return jsonify({'authenticated': False}), 401
    
    return jsonify({
        'authenticated': True,
        'user': user.to_dict()
    })

@auth_bp.route('/update-profile', methods=['POST'])
def update_profile():
    """Update user profile"""
    try:
        user = get_current_user(User)
        if not user:
            return jsonify({'error': 'Not authenticated'}), 401
        
        data = request.json
        
        # Update allowed fields
        if 'full_name' in data:
            user.full_name = data['full_name']
        if 'city' in data:
            user.city = data['city']
        if 'country' in data:
            user.country = data['country']
        if 'native_language' in data:
            user.native_language = data['native_language']
        if 'learning_language' in data:
            user.learning_language = data['learning_language']
        if 'hobbies' in data:
            import json
            user.hobbies = json.dumps(data['hobbies'])
        if 'interests' in data:
            import json
            user.interests = json.dumps(data['interests'])
        
        db.session.commit()
        
        print(f"✅ Profile updated: {user.username}")
        
        return jsonify({
            'success': True,
            'user': user.to_dict()
        })
    
    except Exception as e:
        db.session.rollback()
        print(f"❌ Profile update error: {e}")
        return jsonify({'error': str(e)}), 500