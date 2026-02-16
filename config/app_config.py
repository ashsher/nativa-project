"""
Backend Application Configuration
"""
import os

# Flask Settings
SECRET_KEY = os.environ.get('SECRET_KEY', 'nativa-dev-secret-key-2025')
DEBUG = True
PORT = 5000

# Database Settings
SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL', 'sqlite:///nativa.db')
SQLALCHEMY_TRACK_MODIFICATIONS = False

# Telegram Bot Settings (for Mini App authentication)
TELEGRAM_BOT_TOKEN = os.environ.get('TELEGRAM_BOT_TOKEN', '8121352452:AAHl2LQiQ_Ns8KREh6TUoVDjwHJEGrIjzVo')
TELEGRAM_BOT_USERNAME = os.environ.get('TELEGRAM_BOT_USERNAME', 'YourBotUsername')

# AI Settings
AI_PROVIDER = os.environ.get('AI_PROVIDER', 'gemini')
OPENAI_API_KEY = os.environ.get('OPENAI_API_KEY', '')
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', 'AIzaSyByoC2sYmMmdw00r_u7VGSubdHzqbkscO8')
USE_AI_FOR_DEFINITIONS = os.environ.get('USE_AI_FOR_DEFINITIONS', 'true')

# Translation Settings
DEFAULT_SOURCE_LANGUAGE = 'en'
DEFAULT_TARGET_LANGUAGE = 'uz'

# Text Settings
MAX_TEXT_LENGTH = 50000  # characters
MAX_WORDS_PER_TEXT = 10000

# Feature Flags
ENABLE_VIDEO_MODE = True
ENABLE_READING_MODE = True
ENABLE_VOCABULARY_MODE = True
ENABLE_SPEAKING_MODE = False
ENABLE_TELEGRAM_AUTH = True
ENABLE_REGULAR_AUTH = True  # For web-only users
ENABLE_AI_FEATURES = True  # Enable AI-powered features

# Session Settings
SESSION_PERMANENT = True
PERMANENT_SESSION_LIFETIME = 2592000  # 30 days in seconds