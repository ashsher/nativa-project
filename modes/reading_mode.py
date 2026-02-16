"""
Reading Mode - Text Reading with Translation
"""
from flask import Blueprint, render_template, request, jsonify
import sys
import os

# Add parent directory to path for imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from services.text_extractor import extract_from_url, process_text_for_reading, validate_text_length
from services.translation_service import get_word_info, explain_grammar, translate_text

reading_bp = Blueprint('reading', __name__, url_prefix='/reading')

@reading_bp.route('/')
def reading_page():
    """Render reading mode page"""
    from flask import session
    from config.languages import DEFAULT_LANGUAGE, get_all_texts
    
    language = session.get('language', DEFAULT_LANGUAGE)
    texts = get_all_texts(language)
    
    return render_template('modes/reading.html', texts=texts, language=language)

@reading_bp.route('/load-text', methods=['POST'])
def load_text():
    """Load text from pasted content or URL"""
    try:
        data = request.json
        text_content = data.get('text', '').strip()
        url = data.get('url', '').strip()
        target_lang = data.get('target_lang', 'uz')
        
        # Determine source
        if url:
            print(f"\nExtracting text from URL: {url}")
            result = extract_from_url(url)
            
            if not result['success']:
                return jsonify({'error': result['error']}), 400
            
            text_content = result['text']
            title = result.get('title', 'Article')
        
        elif text_content:
            print(f"\nProcessing pasted text ({len(text_content)} chars)")
            title = 'Pasted Text'
        
        else:
            return jsonify({'error': 'Please provide text or URL'}), 400
        
        # Validate length
        validation = validate_text_length(text_content)
        if not validation['valid']:
            return jsonify({'error': validation['error']}), 400
        
        # Process text
        processed_sentences = process_text_for_reading(text_content)
        
        # Translate full text
        try:
            translated_text = translate_text(text_content, src='en', dest=target_lang)
        except:
            translated_text = 'Translation unavailable'
        
        print(f"✅ Processed {len(processed_sentences)} sentences")
        
        return jsonify({
            'success': True,
            'title': title,
            'sentences': processed_sentences,
            'translated_text': translated_text,
            'word_count': sum(len(s['words']) for s in processed_sentences),
            'char_count': len(text_content)
        })
    
    except Exception as e:
        print(f"❌ Error: {e}")
        import traceback
        traceback.print_exc()
        return jsonify({'error': f'Server error: {str(e)}'}), 500

@reading_bp.route('/word-info', methods=['POST'])
def get_word_details():
    """Get word translation and details"""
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

@reading_bp.route('/explain-grammar', methods=['POST'])
def explain_grammar_phrase():
    """Explain grammar of selected phrase using AI"""
    try:
        data = request.json
        phrase = data.get('phrase', '').strip()
        target_lang = data.get('target_lang', 'uz')
        
        if not phrase:
            return jsonify({'error': 'No phrase provided'}), 400
        
        print(f"\n🤖 AI Grammar explanation for: '{phrase}'")
        
        # Use AI service for grammar explanation
        from services.ai_service import explain_grammar_ai
        
        try:
            explanation = explain_grammar_ai(phrase, target_lang)
            print(f"✅ AI Response: {explanation.get('explanation', '')[:100]}...")
        except Exception as e:
            print(f"⚠️ AI failed, using fallback: {e}")
            # Fallback to basic explanation
            explanation = {
                'structure': 'Grammatik tuzilma',
                'explanation': f"'{phrase}' iborasi uchun AI grammatik tushuntirish. AI xizmatini yoqing.",
                'example': f"Misol: {phrase}"
            }
        
        return jsonify(explanation)
    
    except Exception as e:
        print(f"❌ Error: {e}")
        return jsonify({
            'phrase': phrase,
            'structure': 'Xato',
            'explanation': 'Grammatik tushuntirishda xatolik yuz berdi',
            'example': ''
        })