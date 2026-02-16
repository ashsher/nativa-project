"""
Database Models
SQLite database with SQLAlchemy ORM
"""
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(db.Model):
    """User model - supports both Telegram and regular users"""
    __tablename__ = 'users'
    
    id = db.Column(db.Integer, primary_key=True)
    
    # Telegram Authentication (Primary method)
    telegram_id = db.Column(db.BigInteger, unique=True, nullable=True, index=True)
    telegram_username = db.Column(db.String(100), nullable=True)
    telegram_first_name = db.Column(db.String(100), nullable=True)
    telegram_last_name = db.Column(db.String(100), nullable=True)
    telegram_photo_url = db.Column(db.String(500), nullable=True)
    
    # Regular Authentication (Fallback)
    email = db.Column(db.String(120), unique=True, nullable=True, index=True)
    username = db.Column(db.String(80), unique=True, nullable=True, index=True)
    password_hash = db.Column(db.String(200), nullable=True)
    
    # User Profile
    full_name = db.Column(db.String(200))
    native_language = db.Column(db.String(10), default='uz')  # uz, ru, etc.
    learning_language = db.Column(db.String(10), default='en')
    
    # User Preferences
    city = db.Column(db.String(100))
    country = db.Column(db.String(100))
    hobbies = db.Column(db.Text)  # JSON string
    interests = db.Column(db.Text)  # JSON string
    
    # Account Info
    is_active = db.Column(db.Boolean, default=True)
    is_premium = db.Column(db.Boolean, default=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    last_login = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Relationships
    vocabulary_words = db.relationship('VocabularyWord', backref='user', lazy='dynamic', cascade='all, delete-orphan')
    
    def set_password(self, password):
        """Hash and set password"""
        self.password_hash = generate_password_hash(password)
    
    def check_password(self, password):
        """Check password"""
        if not self.password_hash:
            return False
        return check_password_hash(self.password_hash, password)
    
    def to_dict(self):
        """Convert to dictionary"""
        return {
            'id': self.id,
            'telegram_id': self.telegram_id,
            'username': self.username or self.telegram_username,
            'full_name': self.full_name,
            'native_language': self.native_language,
            'learning_language': self.learning_language,
            'is_premium': self.is_premium,
            'created_at': self.created_at.isoformat() if self.created_at else None
        }
    
    def __repr__(self):
        return f'<User {self.username or self.telegram_id}>'


class VocabularyWord(db.Model):
    """Vocabulary words with SRS data"""
    __tablename__ = 'vocabulary_words'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    
    # Word Data
    word = db.Column(db.String(100), nullable=False, index=True)
    translation = db.Column(db.String(200), nullable=False)
    meaning = db.Column(db.Text)
    pronunciation = db.Column(db.String(100))
    examples = db.Column(db.Text)  # JSON string
    
    # SRS Data (Spaced Repetition System)
    next_review = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    interval = db.Column(db.Integer, default=1)  # days
    ease_factor = db.Column(db.Float, default=2.5)
    repetitions = db.Column(db.Integer, default=0)
    quality = db.Column(db.Integer)  # Last quality rating 0-5
    
    # Metadata
    source = db.Column(db.String(20))  # 'video', 'reading', 'manual'
    added_date = db.Column(db.DateTime, default=datetime.utcnow)
    last_reviewed = db.Column(db.DateTime)
    
    def to_dict(self):
        """Convert to dictionary"""
        import json
        return {
            'id': self.id,
            'word': self.word,
            'translation': self.translation,
            'meaning': self.meaning,
            'pronunciation': self.pronunciation,
            'examples': json.loads(self.examples) if self.examples else [],
            'next_review': self.next_review.isoformat() if self.next_review else None,
            'interval': self.interval,
            'ease_factor': self.ease_factor,
            'repetitions': self.repetitions,
            'quality': self.quality,
            'source': self.source,
            'added_date': self.added_date.isoformat() if self.added_date else None,
            'last_reviewed': self.last_reviewed.isoformat() if self.last_reviewed else None
        }
    
    def __repr__(self):
        return f'<VocabularyWord {self.word}>'


class UserActivity(db.Model):
    """Track user learning activity"""
    __tablename__ = 'user_activity'
    
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    
    activity_type = db.Column(db.String(20))  # 'video', 'reading', 'vocabulary', 'speaking'
    activity_data = db.Column(db.Text)  # JSON string with details
    duration_seconds = db.Column(db.Integer)  # How long they spent
    
    created_at = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    
    def __repr__(self):
        return f'<UserActivity {self.activity_type}>'


def init_db(app):
    """Initialize database"""
    db.init_app(app)
    with app.app_context():
        db.create_all()
        print("✅ Database initialized")