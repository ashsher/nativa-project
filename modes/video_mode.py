"""
Video Mode - YouTube Video Learning with Subtitles
"""
from flask import Blueprint, render_template, request, jsonify
import re
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from youtube_transcript_api import YouTubeTranscriptApi
from youtube_transcript_api._errors import TranscriptsDisabled, NoTranscriptFound
from services.translation_service import get_word_info, translate_text

video_bp = Blueprint('video', __name__, url_prefix='/video')

# Utility Functions
def extract_video_id(url):
    """Extract YouTube video ID from URL"""
    patterns = [
        r'(?:https?:\/\/)?(?:www\.)?youtube\.com\/watch\?v=([^&]+)',
        r'(?:https?:\/\/)?(?:www\.)?youtu\.be\/([^?]+)',
    ]
    for pattern in patterns:
        match = re.search(pattern, url)
        if match:
            return match.group(1)
    return None

def get_subtitles(video_id):
    """Fetch subtitles from YouTube"""
    print(f"\n{'='*60}")
    print(f"Fetching subtitles for: {video_id}")
    print(f"{'='*60}")
    
    try:
        api = YouTubeTranscriptApi()
        transcript_list = api.list(video_id)
        
        available = list(transcript_list)
        print(f"Found {len(available)} transcript(s)")
        
        # Find English transcript
        api = YouTubeTranscriptApi()
        transcript_list = api.list(video_id)
        for transcript in transcript_list:
            if 'en' in transcript.language_code.lower():
                print(f"✅ Using English transcript: {transcript.language}")
                return transcript.fetch()
        
        # Use first available
        api = YouTubeTranscriptApi()
        transcript_list = api.list(video_id)
        first = next(iter(transcript_list))
        print(f"Using: {first.language}")
        return first.fetch()
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return None

def process_subtitles(subtitles):
    """Process subtitles into clickable words"""
    processed = []
    for entry in subtitles:
        text = entry.text
        words = text.split()
        word_data = []
        for word in words:
            clean_word = re.sub(r'[^\w\s]', '', word.lower())
            if clean_word:
                word_data.append({
                    'original': word,
                    'clean': clean_word
                })
        
        if word_data:
            processed.append({
                'start': entry.start,
                'duration': entry.duration,
                'text': text,
                'words': word_data
            })
    return processed

def translate_full_subtitles(subtitles, target_lang='uz'):
    """Translate all subtitle text to target language"""
    try:
        translated_subtitles = []
        
        for entry in subtitles:
            translated_text = translate_text(entry['text'], src='en', dest=target_lang)
            translated_subtitles.append({
                'start': entry['start'],
                'duration': entry['duration'],
                'text': translated_text
            })
        
        return translated_subtitles
    except Exception as e:
        print(f"Translation error: {e}")
        return [{'start': 0, 'duration': 0, 'text': 'Translation unavailable'}]

# Routes
@video_bp.route('/')
def video_page():
    """Render video mode page"""
    from flask import session
    from config.languages import DEFAULT_LANGUAGE, get_all_texts
    
    language = session.get('language', DEFAULT_LANGUAGE)
    texts = get_all_texts(language)
    
    return render_template('modes/video.html', texts=texts, language=language)

@video_bp.route('/load', methods=['POST'])
def load_video():
    """Load YouTube video and fetch subtitles"""
    try:
        data = request.json
        video_url = data.get('url', '')
        target_lang = data.get('target_lang', 'uz')
        
        video_id = extract_video_id(video_url)
        if not video_id:
            return jsonify({'error': 'Invalid YouTube URL'}), 400
        
        subtitles = get_subtitles(video_id)
        if not subtitles:
            return jsonify({'error': 'No subtitles available'}), 400
        
        processed_subs = process_subtitles(subtitles)
        translated_subs = translate_full_subtitles(processed_subs, target_lang)
        
        print(f"✅ Returning {len(processed_subs)} subtitle lines")
        
        return jsonify({
            'video_id': video_id,
            'subtitles': processed_subs,
            'translated_subtitles': translated_subs,
            'count': len(processed_subs)
        })
        
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@video_bp.route('/word-info', methods=['POST'])
def get_word_details():
    """Get word translation, meaning, and examples"""
    try:
        data = request.json
        word = data.get('word', '').lower()
        target_lang = data.get('target_lang', 'uz')
        
        if not word:
            return jsonify({'error': 'No word provided'}), 400
        
        print(f"\nGetting info for word: '{word}'")
        
        info = get_word_info(word, target_lang)
        
        print(f"✅ Translation: {info['translation']}")
        
        return jsonify(info)
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return jsonify({
            'word': word,
            'translation': 'Translation error',
            'meaning': 'Unavailable',
            'pronunciation': f"/{word}/",
            'examples': []
        })