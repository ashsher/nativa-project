"""
Text Extractor Service
Extracts text from URLs and processes it
"""
import requests
from bs4 import BeautifulSoup
import re

def extract_from_url(url):
    """Extract text content from a web article URL"""
    try:
        # Add headers to avoid being blocked
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style", "nav", "header", "footer"]):
            script.decompose()
        
        # Try to find main content
        # Priority: article, main, content divs
        content = None
        
        # Try article tag first
        article = soup.find('article')
        if article:
            content = article.get_text()
        
        # Try main tag
        if not content:
            main = soup.find('main')
            if main:
                content = main.get_text()
        
        # Try common content divs
        if not content:
            for div_class in ['content', 'article', 'post', 'entry']:
                div = soup.find('div', class_=re.compile(div_class, re.I))
                if div:
                    content = div.get_text()
                    break
        
        # Fallback to body
        if not content:
            content = soup.get_text()
        
        # Clean up text
        lines = (line.strip() for line in content.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = ' '.join(chunk for chunk in chunks if chunk)
        
        return {
            'success': True,
            'text': text,
            'url': url,
            'title': soup.title.string if soup.title else 'Untitled'
        }
    
    except requests.exceptions.RequestException as e:
        return {
            'success': False,
            'error': f'Failed to fetch URL: {str(e)}',
            'text': ''
        }
    except Exception as e:
        return {
            'success': False,
            'error': f'Error extracting text: {str(e)}',
            'text': ''
        }

def process_text_for_reading(text):
    """Process text into clickable words"""
    # Split into sentences
    sentences = re.split(r'([.!?]+)', text)
    
    processed_sentences = []
    
    for i in range(0, len(sentences), 2):
        if i >= len(sentences):
            break
            
        sentence = sentences[i].strip()
        punctuation = sentences[i + 1] if i + 1 < len(sentences) else ''
        
        if not sentence:
            continue
        
        # Split into words
        words = sentence.split()
        word_data = []
        
        for word in words:
            # Clean word from punctuation
            clean_word = re.sub(r'[^\w\s]', '', word.lower())
            if clean_word:
                word_data.append({
                    'original': word,
                    'clean': clean_word
                })
        
        if word_data:
            processed_sentences.append({
                'text': sentence + punctuation,
                'words': word_data
            })
    
    return processed_sentences

def validate_text_length(text, max_length=50000):
    """Validate text length"""
    if len(text) > max_length:
        return {
            'valid': False,
            'error': f'Text is too long. Maximum {max_length} characters allowed.',
            'length': len(text)
        }
    
    if len(text) < 10:
        return {
            'valid': False,
            'error': 'Text is too short. Please provide more content.',
            'length': len(text)
        }
    
    return {
        'valid': True,
        'length': len(text)
    }