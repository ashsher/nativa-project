"""
Vocabulary Service (Database Version)
Handles vocabulary storage and SRS using SQLAlchemy
"""
from datetime import datetime, timedelta
import json
from models.database import db, VocabularyWord

def add_word_db(user_id, word, translation, meaning, pronunciation, examples, source='manual'):
    """Add a new word to vocabulary (database version)"""
    try:
        # Check if word already exists for this user
        existing = VocabularyWord.query.filter_by(
            user_id=user_id,
            word=word.lower()
        ).first()
        
        if existing:
            print(f"Word '{word}' already exists in vocabulary")
            return {'success': False, 'message': 'Word already exists'}
        
        # Create new word
        new_word = VocabularyWord(
            user_id=user_id,
            word=word.lower(),
            translation=translation,
            meaning=meaning,
            pronunciation=pronunciation,
            examples=json.dumps(examples) if isinstance(examples, list) else examples,
            source=source,
            next_review=datetime.utcnow(),
            interval=1,
            ease_factor=2.5,
            repetitions=0
        )
        
        db.session.add(new_word)
        db.session.commit()
        
        print(f"✅ Added word to database: {word}")
        return {'success': True, 'message': 'Word added successfully', 'word': new_word.to_dict()}
    
    except Exception as e:
        db.session.rollback()
        print(f"❌ Error adding word: {e}")
        return {'success': False, 'message': str(e)}

def get_words_for_review_db(user_id, limit=20):
    """Get words due for review (database version)"""
    try:
        now = datetime.utcnow()
        
        due_words = VocabularyWord.query.filter(
            VocabularyWord.user_id == user_id,
            VocabularyWord.next_review <= now
        ).order_by(VocabularyWord.next_review).limit(limit).all()
        
        return [word.to_dict() for word in due_words]
    
    except Exception as e:
        print(f"❌ Error getting review words: {e}")
        return []

def calculate_next_interval(quality, current_interval, ease_factor, repetitions):
    """
    Calculate next review interval using SM-2 algorithm
    Same as before - Anki-style SRS
    """
    if quality < 3:
        return 1, ease_factor, 0
    
    repetitions += 1
    
    if repetitions == 1:
        interval = 1
    elif repetitions == 2:
        interval = 6
    else:
        interval = round(current_interval * ease_factor)
    
    ease_factor = ease_factor + (0.1 - (5 - quality) * (0.08 + (5 - quality) * 0.02))
    
    if ease_factor < 1.3:
        ease_factor = 1.3
    
    return interval, ease_factor, repetitions

def review_word_db(user_id, word_id, quality):
    """Review a word and update SRS data (database version)"""
    try:
        word = VocabularyWord.query.filter_by(
            id=word_id,
            user_id=user_id
        ).first()
        
        if not word:
            return {'success': False, 'message': 'Word not found'}
        
        # Calculate next interval
        new_interval, new_ease, new_reps = calculate_next_interval(
            quality,
            word.interval,
            word.ease_factor,
            word.repetitions
        )
        
        # Update word
        word.interval = new_interval
        word.ease_factor = new_ease
        word.repetitions = new_reps
        word.quality = quality
        word.last_reviewed = datetime.utcnow()
        word.next_review = datetime.utcnow() + timedelta(days=new_interval)
        
        db.session.commit()
        
        print(f"✅ Reviewed '{word.word}' - Quality: {quality}, Next in: {new_interval} days")
        return {
            'success': True,
            'next_interval': new_interval,
            'message': f"Next review in {new_interval} day(s)"
        }
    
    except Exception as e:
        db.session.rollback()
        print(f"❌ Error reviewing word: {e}")
        return {'success': False, 'message': str(e)}

def get_all_words_db(user_id):
    """Get all words for a user (database version)"""
    try:
        words = VocabularyWord.query.filter_by(user_id=user_id).all()
        return [word.to_dict() for word in words]
    
    except Exception as e:
        print(f"❌ Error getting all words: {e}")
        return []

def get_vocabulary_stats_db(user_id):
    """Get vocabulary statistics (database version)"""
    try:
        total_words = VocabularyWord.query.filter_by(user_id=user_id).count()
        
        due_today = VocabularyWord.query.filter(
            VocabularyWord.user_id == user_id,
            VocabularyWord.next_review <= datetime.utcnow()
        ).count()
        
        mastered = VocabularyWord.query.filter(
            VocabularyWord.user_id == user_id,
            VocabularyWord.repetitions >= 5
        ).count()
        
        learning = total_words - mastered
        
        return {
            'total_words': total_words,
            'due_today': due_today,
            'mastered': mastered,
            'learning': learning
        }
    
    except Exception as e:
        print(f"❌ Error getting stats: {e}")
        return {
            'total_words': 0,
            'due_today': 0,
            'mastered': 0,
            'learning': 0
        }

def delete_word_db(user_id, word_id):
    """Delete a word (database version)"""
    try:
        word = VocabularyWord.query.filter_by(
            id=word_id,
            user_id=user_id
        ).first()
        
        if not word:
            return {'success': False, 'message': 'Word not found'}
        
        db.session.delete(word)
        db.session.commit()
        
        print(f"✅ Deleted word: {word.word}")
        return {'success': True, 'message': 'Word deleted'}
    
    except Exception as e:
        db.session.rollback()
        print(f"❌ Error deleting word: {e}")
        return {'success': False, 'message': str(e)}