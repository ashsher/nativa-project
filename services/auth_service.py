"""
Authentication Service
Handles Telegram Mini App authentication and regular login
"""
import hashlib
import hmac
import json
from datetime import datetime
from urllib.parse import parse_qs

def verify_telegram_auth(init_data, bot_token):
    """
    Verify Telegram Mini App authentication data
    
    init_data: The initData string from Telegram WebApp
    bot_token: Your Telegram Bot Token
    
    Returns: (is_valid, user_data)
    """
    try:
        # Parse init_data
        parsed_data = parse_qs(init_data)
        
        # Extract hash
        received_hash = parsed_data.get('hash', [None])[0]
        if not received_hash:
            return False, None
        
        # Remove hash from data
        data_check_string_parts = []
        for key in sorted(parsed_data.keys()):
            if key != 'hash':
                values = parsed_data[key]
                for value in values:
                    data_check_string_parts.append(f"{key}={value}")
        
        data_check_string = '\n'.join(data_check_string_parts)
        
        # Calculate hash
        secret_key = hmac.new(
            "WebAppData".encode(),
            bot_token.encode(),
            hashlib.sha256
        ).digest()
        
        calculated_hash = hmac.new(
            secret_key,
            data_check_string.encode(),
            hashlib.sha256
        ).hexdigest()
        
        # Verify hash
        if calculated_hash != received_hash:
            return False, None
        
        # Extract user data
        user_json = parsed_data.get('user', [None])[0]
        if not user_json:
            return False, None
        
        user_data = json.loads(user_json)
        
        return True, user_data
    
    except Exception as e:
        print(f"Error verifying Telegram auth: {e}")
        return False, None


def create_or_update_telegram_user(user_data, db, User):
    """
    Create or update user from Telegram data
    
    user_data: User data from Telegram
    db: Database instance
    User: User model
    
    Returns: User object
    """
    telegram_id = user_data.get('id')
    
    # Find or create user
    user = User.query.filter_by(telegram_id=telegram_id).first()
    
    if not user:
        # Create new user
        user = User(
            telegram_id=telegram_id,
            telegram_username=user_data.get('username'),
            telegram_first_name=user_data.get('first_name'),
            telegram_last_name=user_data.get('last_name'),
            telegram_photo_url=user_data.get('photo_url'),
            full_name=f"{user_data.get('first_name', '')} {user_data.get('last_name', '')}".strip(),
            username=user_data.get('username') or f"user_{telegram_id}",
            is_active=True
        )
        db.session.add(user)
        print(f"✅ Created new Telegram user: {user.username}")
    else:
        # Update existing user
        user.telegram_username = user_data.get('username')
        user.telegram_first_name = user_data.get('first_name')
        user.telegram_last_name = user_data.get('last_name')
        user.telegram_photo_url = user_data.get('photo_url')
        user.last_login = datetime.utcnow()
        print(f"✅ Updated Telegram user: {user.username}")
    
    db.session.commit()
    return user


def create_regular_user(email, username, password, full_name, db, User):
    """
    Create regular user (for web-only access)
    
    Returns: (success, user_or_error_message)
    """
    try:
        # Check if user exists
        if User.query.filter_by(email=email).first():
            return False, "Email already registered"
        
        if User.query.filter_by(username=username).first():
            return False, "Username already taken"
        
        # Create user
        user = User(
            email=email,
            username=username,
            full_name=full_name,
            is_active=True
        )
        user.set_password(password)
        
        db.session.add(user)
        db.session.commit()
        
        print(f"✅ Created regular user: {username}")
        return True, user
    
    except Exception as e:
        db.session.rollback()
        print(f"❌ Error creating user: {e}")
        return False, str(e)


def authenticate_user(username_or_email, password, User):
    """
    Authenticate regular user with username/email and password
    
    Returns: User object or None
    """
    # Try email first
    user = User.query.filter_by(email=username_or_email).first()
    
    # Try username
    if not user:
        user = User.query.filter_by(username=username_or_email).first()
    
    if user and user.check_password(password):
        user.last_login = datetime.utcnow()
        return user
    
    return None


def require_auth(f):
    """
    Decorator to require authentication
    Usage: @require_auth
    """
    from functools import wraps
    from flask import session, redirect, url_for, request
    
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            # Save the original URL to redirect back after login
            session['next_url'] = request.url
            return redirect(url_for('auth.login'))
        return f(*args, **kwargs)
    return decorated_function


def get_current_user(User):
    """Get current logged-in user"""
    from flask import session
    
    user_id = session.get('user_id')
    if not user_id:
        return None
    
    return User.query.get(user_id)