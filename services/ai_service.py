"""
AI Service - OpenAI GPT & Google Gemini Integration
Provides: Word definitions, grammar explanations, contextual translations
"""
import os
import json

# Import from config if available
try:
    from config.app_config import AI_PROVIDER as CONFIG_AI_PROVIDER
    from config.app_config import OPENAI_API_KEY as CONFIG_OPENAI_KEY
    from config.app_config import GEMINI_API_KEY as CONFIG_GEMINI_KEY
    
    # Use config values if environment variables not set
    AI_PROVIDER = os.environ.get('AI_PROVIDER', CONFIG_AI_PROVIDER)
    OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY', CONFIG_OPENAI_KEY)
    GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', CONFIG_GEMINI_KEY)
except ImportError:
    # Fallback to environment variables only
    AI_PROVIDER = os.environ.get('AI_PROVIDER', 'openai')
    OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY', '')
    GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', '')

print(f"🤖 AI Service initialized: Provider={AI_PROVIDER}")
if AI_PROVIDER == 'gemini' and GEMINI_API_KEY:
    print(f"✅ Gemini API key found: {GEMINI_API_KEY[:20]}...")
    # Test which models are available
    try:
        import google.generativeai as genai
        genai.configure(api_key=GEMINI_API_KEY)
        available_models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
        print(f"📋 Available Gemini models: {available_models[:3]}")  # Show first 3
    except Exception as e:
        print(f"⚠️  Could not list models: {e}")
elif AI_PROVIDER == 'openai' and OPENAI_API_KEY:
    print(f"✅ OpenAI API key found: {OPENAI_API_KEY[:20]}...")
else:
    print(f"⚠️  No API key found for {AI_PROVIDER}")

def get_word_definition_ai(word, target_language='uz'):
    """
    Get AI-powered word definition in target language
    
    Returns:
    - translation: Direct translation
    - definition: Contextual explanation
    - usage_tips: How to use the word naturally
    """
    
    prompt = f"""You are a language learning assistant helping Uzbek speakers learn English.

Word: "{word}"

Provide:
1. Translation to Uzbek (o'zbek tilida)
2. A SHORT definition/explanation in Uzbek (1-2 sentences max)
3. One key usage tip in Uzbek

Format your response as JSON:
{{
    "translation": "o'zbek tilidagi tarjima",
    "definition": "qisqa tushuntirish o'zbek tilida",
    "usage_tip": "ishlatish bo'yicha maslahat"
}}

IMPORTANT: Keep it SHORT and SIMPLE. Target language learners need clear, concise explanations."""

    try:
        if AI_PROVIDER == 'openai':
            return _call_openai(prompt, temperature=0.3)
        elif AI_PROVIDER == 'gemini':
            return _call_gemini(prompt, temperature=0.3)
        else:
            return _fallback_definition(word, target_language)
    
    except Exception as e:
        print(f"❌ AI definition error: {e}")
        return _fallback_definition(word, target_language)


def explain_grammar_ai(phrase, target_language='uz'):
    """
    Get AI-powered grammar explanation for highlighted phrase
    
    Returns detailed grammar breakdown in target language
    """
    
    prompt = f"""You are a grammar expert helping Uzbek speakers understand English grammar.

Phrase: "{phrase}"

Explain the grammar of this phrase in Uzbek language. Include:
1. What grammar structure is used
2. Why this structure is used
3. One similar example

Keep explanation SIMPLE and CLEAR (2-3 sentences max).
Write ONLY in Uzbek language (o'zbek tilida).

Format as JSON:
{{
    "structure": "grammatik tuzilma nomi",
    "explanation": "tushuntirish o'zbek tilida",
    "example": "o'xshash misol"
}}"""

    try:
        if AI_PROVIDER == 'openai':
            return _call_openai(prompt, temperature=0.4)
        elif AI_PROVIDER == 'gemini':
            return _call_gemini(prompt, temperature=0.4)
        else:
            return _fallback_grammar(phrase, target_language)
    
    except Exception as e:
        print(f"❌ AI grammar error: {e}")
        return _fallback_grammar(phrase, target_language)


def get_contextual_translation_ai(text, source_lang='en', target_lang='uz'):
    """
    Get AI-powered contextual translation
    Better than Google Translate for nuanced meanings
    """
    
    prompt = f"""Translate this English text to Uzbek (o'zbek tiliga).
Make it natural and contextual, not word-for-word.

Text: "{text}"

Respond with ONLY the translation, nothing else."""

    try:
        if AI_PROVIDER == 'openai':
            result = _call_openai(prompt, temperature=0.3, json_mode=False)
            return result.strip()
        elif AI_PROVIDER == 'gemini':
            result = _call_gemini(prompt, temperature=0.3, json_mode=False)
            return result.strip()
        else:
            # Fallback to Google Translate
            from services.translation_service import translate_text
            return translate_text(text, src=source_lang, dest=target_lang)
    
    except Exception as e:
        print(f"❌ AI translation error: {e}")
        from services.translation_service import translate_text
        return translate_text(text, src=source_lang, dest=target_lang)


def detect_collocations(text):
    """
    Detect common English collocations and phrasal verbs
    
    Returns list of multi-word expressions that should be treated as single units
    """
    
    prompt = f"""Identify all collocations, phrasal verbs, and idioms in this text that should be learned as single units.

Text: "{text}"

Return ONLY a JSON array of these expressions:
["expression 1", "expression 2", ...]

Examples of what to detect:
- Phrasal verbs: "look after", "give up", "take care of"
- Collocations: "make a decision", "pay attention", "take a break"
- Idioms: "piece of cake", "break the ice"
- Fixed expressions: "New Testament", "United States"

If no collocations found, return empty array []."""

    try:
        if AI_PROVIDER == 'openai':
            result = _call_openai(prompt, temperature=0.2)
            if isinstance(result, list):
                return result
            return json.loads(result) if result else []
        elif AI_PROVIDER == 'gemini':
            result = _call_gemini(prompt, temperature=0.2)
            if isinstance(result, list):
                return result
            return json.loads(result) if result else []
        else:
            return []
    
    except Exception as e:
        print(f"❌ Collocation detection error: {e}")
        return []


def lemmatize_word_ai(word):
    """
    Get base form of word with explanation
    Examples: "goes" → "go" (3rd person singular present)
              "children" → "child" (plural)
    """
    
    prompt = f"""Analyze this English word and provide its base form with grammatical info.

Word: "{word}"

Return JSON:
{{
    "base_form": "base word",
    "original_form": "{word}",
    "grammar_note": "short note (e.g., '3rd person singular', 'past tense', 'plural')",
    "is_inflected": true/false
}}

If already in base form, set is_inflected to false."""

    try:
        if AI_PROVIDER == 'openai':
            return _call_openai(prompt, temperature=0.1)
        elif AI_PROVIDER == 'gemini':
            return _call_gemini(prompt, temperature=0.1)
        else:
            return {
                "base_form": word,
                "original_form": word,
                "grammar_note": "",
                "is_inflected": False
            }
    
    except Exception as e:
        print(f"❌ Lemmatization error: {e}")
        return {
            "base_form": word,
            "original_form": word,
            "grammar_note": "",
            "is_inflected": False
        }


# ==================== AI Provider Implementations ====================

def _call_openai(prompt, temperature=0.3, json_mode=True):
    """Call OpenAI GPT API"""
    try:
        import openai
        
        if not OPENAI_API_KEY:
            raise ValueError("OPENAI_API_KEY not set")
        
        client = openai.OpenAI(api_key=OPENAI_API_KEY)
        
        messages = [
            {"role": "system", "content": "You are a helpful language learning assistant. Always respond concisely."},
            {"role": "user", "content": prompt}
        ]
        
        kwargs = {
            "model": "gpt-4o-mini",  # Cost-effective model
            "messages": messages,
            "temperature": temperature,
            "max_tokens": 500
        }
        
        if json_mode:
            kwargs["response_format"] = {"type": "json_object"}
        
        response = client.chat.completions.create(**kwargs)
        
        result = response.choices[0].message.content
        
        if json_mode:
            return json.loads(result)
        return result
    
    except Exception as e:
        print(f"OpenAI API error: {e}")
        raise


def _call_gemini(prompt, temperature=0.3, json_mode=True):
    """Call Google Gemini API"""
    try:
        import google.generativeai as genai
        
        if not GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY not set")
        
        genai.configure(api_key=GEMINI_API_KEY)
        
        # Use the latest available model
        model = genai.GenerativeModel('gemini-2.5-flash')  # Fast and cost-effective
        
        generation_config = {
            "temperature": temperature,
            "max_output_tokens": 500,
        }
        
        # Add JSON instruction to prompt if json_mode is True
        if json_mode:
            prompt = prompt + "\n\nIMPORTANT: Respond with valid JSON only, no markdown formatting or code blocks."
        
        response = model.generate_content(
            prompt,
            generation_config=generation_config
        )
        
        result = response.text.strip()
        
        # Clean up response - remove markdown code blocks if present
        if result.startswith('```json'):
            result = result[7:]  # Remove ```json
        if result.startswith('```'):
            result = result[3:]  # Remove ```
        if result.endswith('```'):
            result = result[:-3]  # Remove trailing ```
        result = result.strip()
        
        if json_mode:
            return json.loads(result)
        return result
    
    except Exception as e:
        print(f"Gemini API error: {e}")
        raise


# ==================== Fallback Functions ====================

def _fallback_definition(word, target_language):
    """Fallback when AI is unavailable - uses simple Google Translate only"""
    from services.translation_service import translate_text
    
    # Simple translation without calling get_word_info (which would call AI again)
    translation = translate_text(word, src='en', dest=target_language)
    
    return {
        "translation": translation,
        "definition": f"Bu so'z '{translation}' degan ma'noni anglatadi.",
        "usage_tip": "AI xizmati mavjud emas. Faqat Google Translate tarjimasi."
    }


def _fallback_grammar(phrase, target_language):
    """Fallback grammar explanation"""
    return {
        "structure": "Grammatik tuzilma",
        "explanation": f"'{phrase}' iborasi grammatik tuzilmasi haqida batafsil tushuntirish uchun AI xizmatini yoqing.",
        "example": "Misol: " + phrase
    }