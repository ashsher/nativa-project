"""
Translation Service (Hybrid: AI + Google Translate)
Handles all translation operations
"""
from googletrans import Translator
import os

translator = Translator()

# Check if AI is available
USE_AI_FOR_DEFINITIONS = os.environ.get('USE_AI_FOR_DEFINITIONS', 'true').lower() == 'true'

def translate_text(text, src='en', dest='uz'):
    """Translate text from source to destination language"""
    try:
        result = translator.translate(text, src=src, dest=dest)
        return result.text
    except Exception as e:
        print(f"Translation error: {e}")
        return text

def get_word_info(word, target_lang='uz'):
    """
    Get comprehensive word information
    Uses AI for definitions if available, falls back to Google Translate
    """
    try:
        # Try AI-powered definition first
        if USE_AI_FOR_DEFINITIONS:
            try:
                from services.ai_service import get_word_definition_ai, lemmatize_word_ai
                
                # Get lemmatized form
                lemma_info = lemmatize_word_ai(word)
                base_word = lemma_info.get('base_form', word)
                
                # Get AI definition
                ai_def = get_word_definition_ai(base_word, target_lang)
                
                # Get examples (still from our templates for now)
                examples_en = get_example_sentences(base_word)
                
                # Translate examples
                examples = []
                for ex_en in examples_en:
                    try:
                        ex_translation = translator.translate(ex_en, src='en', dest=target_lang)
                        examples.append({
                            'english': ex_en,
                            'translated': ex_translation.text
                        })
                    except:
                        examples.append({
                            'english': ex_en,
                            'translated': ex_en
                        })
                
                # Build response
                response = {
                    'word': word,
                    'base_form': base_word,
                    'translation': ai_def.get('translation', word),
                    'meaning': ai_def.get('definition', ''),
                    'usage_tip': ai_def.get('usage_tip', ''),
                    'pronunciation': f"/{base_word}/",
                    'examples': examples,
                    'is_inflected': lemma_info.get('is_inflected', False),
                    'grammar_note': lemma_info.get('grammar_note', '')
                }
                
                print(f"✅ AI definition for '{word}': {ai_def.get('translation')}")
                return response
                
            except Exception as e:
                print(f"⚠️ AI failed, using fallback: {e}")
                # Continue to fallback
        
        # Fallback to Google Translate
        translation = translator.translate(word, src='en', dest=target_lang)
        
        # Meaning/Definition
        meaning_text = f"The word '{word}' means"
        meaning_translation = translator.translate(meaning_text, src='en', dest=target_lang)
        
        # Examples
        examples_en = get_example_sentences(word)
        examples = []
        
        for ex_en in examples_en:
            try:
                ex_translation = translator.translate(ex_en, src='en', dest=target_lang)
                examples.append({
                    'english': ex_en,
                    'translated': ex_translation.text
                })
            except:
                examples.append({
                    'english': ex_en,
                    'translated': ex_en
                })
        
        return {
            'word': word,
            'translation': translation.text,
            'meaning': meaning_translation.text,
            'pronunciation': f"/{word}/",
            'examples': examples
        }
    
    except Exception as e:
        print(f"Error getting word info: {e}")
        return {
            'word': word,
            'translation': word,
            'meaning': 'Meaning unavailable',
            'pronunciation': f"/{word}/",
            'examples': []
        }

def get_example_sentences(word):
    """Get real example sentences for a word"""
    examples_dict = {
        'hello': ["Hello, how are you?", "She said hello to everyone.", "Hello! Nice to meet you!"],
        'world': ["The world is beautiful.", "I want to travel the world.", "World peace is important."],
        'learn': ["I learn something new every day.", "She wants to learn Spanish.", "Learning is fun!"],
        'read': ["I love to read books.", "Can you read this?", "She reads every night."],
        'write': ["Please write your name here.", "He writes in his journal daily.", "I need to write an email."],
        'speak': ["Do you speak English?", "She speaks three languages.", "Speak clearly please."],
        'listen': ["Listen carefully to the instructions.", "I like to listen to music.", "Please listen to me."],
        'understand': ["Do you understand the question?", "I understand what you mean.", "It's hard to understand."],
        'book': ["This is my favorite book.", "I bought a new book yesterday.", "She's reading a book."],
        'time': ["What time is it?", "We had a great time!", "Time flies when you're having fun."],
        'good': ["That's a good idea.", "Good morning!", "She's a good teacher."],
        'make': ["Let's make dinner together.", "He made a mistake.", "Make yourself at home."],
        'know': ["I know the answer.", "Do you know him?", "She knows everything about it."],
        'think': ["I think you're right.", "What do you think?", "He's thinking about the problem."],
        'come': ["Come here please.", "They came late.", "Spring is coming soon."],
        'go': ["Let's go to the park.", "She goes to work by bus.", "They went shopping yesterday."],
        'take': ["Take your time.", "She takes the train daily.", "They took a photo."],
        'see': ["I can see you.", "Did you see that?", "See you later!"],
        'want': ["I want to help you.", "What do you want?", "She wants a new car."],
        'use': ["Can I use your phone?", "We use this every day.", "He used to live here."],
    }
    
    return examples_dict.get(word.lower(), [
        f"I use {word} every day.",
        f"The {word} is very important.",
        f"She learned about {word} in school."
    ])

def explain_grammar(phrase, target_lang='uz'):
    """Explain grammar of a phrase"""
    # Try AI first
    if USE_AI_FOR_DEFINITIONS:
        try:
            from services.ai_service import explain_grammar_ai
            return explain_grammar_ai(phrase, target_lang)
        except Exception as e:
            print(f"⚠️ AI grammar failed: {e}")
    
    # Fallback
    explanation = f"Grammar explanation for '{phrase}'"
    
    try:
        translated = translator.translate(explanation, src='en', dest=target_lang)
        return {
            'phrase': phrase,
            'structure': 'Grammatik tuzilma',
            'explanation': translated.text,
            'example': f"Misol: {phrase}"
        }
    except:
        return {
            'phrase': phrase,
            'structure': 'Grammar structure',
            'explanation': 'AI xizmatini yoqing',
            'example': phrase
        }