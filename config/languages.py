"""
Multilingual UI Text Configuration
"""

LANGUAGES = {
    'en': {
        # App
        'app_name': 'Nativa',
        'tagline': 'Language Learning Platform',
        
        # Navigation
        'nav_home': 'Home',
        'nav_video': 'Video Mode',
        'nav_reading': 'Reading Mode',
        'nav_vocabulary': 'Vocabulary',
        'nav_speaking': 'Speaking',
        
        # Home Page
        'welcome': 'Welcome to Nativa',
        'choose_mode': 'Choose Your Learning Mode',
        'video_mode_title': 'Video Mode',
        'video_mode_desc': 'Learn from YouTube videos with interactive subtitles',
        'reading_mode_title': 'Reading Mode',
        'reading_mode_desc': 'Read articles and texts with instant translation',
        'vocabulary_mode_title': 'Vocabulary',
        'vocabulary_mode_desc': 'Review saved words with spaced repetition',
        'speaking_mode_title': 'Speaking',
        'speaking_mode_desc': 'Practice speaking with other learners',
        
        # Video Mode
        'video_instructions': 'Enter a YouTube URL with subtitles enabled',
        'video_url_placeholder': 'Paste YouTube URL here...',
        'load_video_btn': 'Load Video',
        'original_subtitles': 'Original Subtitles',
        'translated_subtitles': 'Full Translation',
        'click_word_hint': 'Click any word for translation',
        
        # Reading Mode
        'reading_instructions': 'Paste text or enter article URL',
        'paste_text_placeholder': 'Paste your text here...',
        'article_url_placeholder': 'Or enter article URL...',
        'load_text_btn': 'Load Text',
        'process_text_btn': 'Process Text',
        'text_content_title': 'Text Content',
        'highlight_for_ai': 'Highlight text and click "Ask AI" for grammar explanation',
        
        # Translation Popup
        'translating': 'Translating...',
        'translation': 'Translation',
        'meaning': 'Meaning',
        'pronunciation': 'Pronunciation',
        'listen_btn': 'Listen',
        'examples_title': 'Example Sentences',
        'save_to_vocab_btn': 'Save to Vocabulary',
        'ask_ai_btn': 'Ask AI',
        
        # Messages
        'loading': 'Loading...',
        'word_saved': 'Word saved to vocabulary!',
        'error': 'Error',
        'no_subtitles': 'No subtitles available for this video',
        'invalid_url': 'Invalid URL',
        'text_too_long': 'Text is too long. Maximum 50,000 characters.',
        'coming_soon': 'Coming Soon',
        
        # Vocabulary Mode
        'stat_label_total_words': 'Total Words',
        'stat_label_due_today_words': 'Due Today',
        'stat_label_learning_words': 'Learning',
        'stat_label_mastered_words': 'Mastered',
        'voc_start_review_button': 'Start Review',
        'voc_add_word_button': 'Add Word',
    },
    'uz': {
        # App
        'app_name': 'Nativa',
        'tagline': "Til O'rganish Platformasi",
        
        # Navigation
        'nav_home': 'Bosh sahifa',
        'nav_video': 'Video rejimi',
        'nav_reading': "O'qish rejimi",
        'nav_vocabulary': "Lug'at",
        'nav_speaking': 'Gapirish',
        
        # Home Page
        'welcome': "Nativa'ga xush kelibsiz",
        'choose_mode': "O'rganish rejimini tanlang",
        'video_mode_title': 'Video Rejimi',
        'video_mode_desc': "YouTube videolardan interaktiv subtitrlar bilan o'rganing",
        'reading_mode_title': "O'qish Rejimi",
        'reading_mode_desc': "Maqolalar va matnlarni tezkor tarjima bilan o'qing",
        'vocabulary_mode_title': "Lug'at",
        'vocabulary_mode_desc': "Saqlangan so'zlarni takrorlang",
        'speaking_mode_title': 'Gapirish',
        'speaking_mode_desc': "Boshqa o'rganuvchilar bilan gaplashing",
        
        # Video Mode
        'video_instructions': 'Subtitrli YouTube havolasini kiriting',
        'video_url_placeholder': 'YouTube havolasini bu yerga qo\'ying...',
        'load_video_btn': 'Videoni Yuklash',
        'original_subtitles': 'Asl Subtitrlar',
        'translated_subtitles': "To'liq Tarjima",
        'click_word_hint': "Tarjima uchun har qanday so'zni bosing",
        
        # Reading Mode
        'reading_instructions': "Matnni qo'ying yoki maqola havolasini kiriting",
        'paste_text_placeholder': "Matningizni bu yerga qo'ying...",
        'article_url_placeholder': "Yoki maqola havolasini kiriting...",
        'load_text_btn': 'Matnni Yuklash',
        'process_text_btn': 'Matnni Qayta Ishlash',
        'text_content_title': 'Matn',
        'highlight_for_ai': 'Grammatika tushuntirishini olish uchun matnni belgilang va "AI dan so\'rang" tugmasini bosing',
        
        # Translation Popup
        'translating': 'Tarjima qilinmoqda...',
        'translation': 'Tarjima',
        'meaning': "Ma'no",
        'pronunciation': 'Talaffuz',
        'listen_btn': 'Tinglash',
        'examples_title': 'Misol Jumlalar',
        'save_to_vocab_btn': "Lug'atga Saqlash",
        'ask_ai_btn': "AI dan so'rang",
        
        # Messages
        'loading': 'Yuklanmoqda...',
        'word_saved': "So'z lug'atga saqlandi!",
        'error': 'Xato',
        'no_subtitles': 'Bu video uchun subtitrlar mavjud emas',
        'invalid_url': "Noto'g'ri havola",
        'text_too_long': 'Matn juda uzun. Maksimal 50,000 belgi.',
        'coming_soon': 'Tez orada',
        
        # Vocabulary Mode
        'stat_label_total_words': "Jami So'zlar",
        'stat_label_due_today_words': 'Bugungi Vazifa',
        'stat_label_learning_words': "O'rganilmoqda",
        'stat_label_mastered_words': "O'zlashtirilgan",
        'voc_start_review_button': "Boshlash",
        'voc_add_word_button': "So'z qo'shish",
    },
    'ru': {
        # App
        'app_name': 'Nativa',
        'tagline': 'Платформа для изучения языков',
        
        # Navigation
        'nav_home': 'Главная',
        'nav_video': 'Видео режим',
        'nav_reading': 'Режим чтения',
        'nav_vocabulary': 'Словарь',
        'nav_speaking': 'Разговорная практика',
        
        # Home Page
        'welcome': 'Добро пожаловать в Nativa',
        'choose_mode': 'Выберите режим обучения',
        'video_mode_title': 'Видео режим',
        'video_mode_desc': 'Изучайте язык по видео с YouTube с интерактивными субтитрами',
        'reading_mode_title': 'Режим чтения',
        'reading_mode_desc': 'Читайте статьи и тексты с мгновенным переводом',
        'vocabulary_mode_title': 'Словарь',
        'vocabulary_mode_desc': 'Повторяйте сохранённые слова с интервальным повторением',
        'speaking_mode_title': 'Разговорная практика',
        'speaking_mode_desc': 'Практикуйте разговор с другими учениками',
        
        # Video Mode
        'video_instructions': 'Введите ссылку на YouTube с включёнными субтитрами',
        'video_url_placeholder': 'Вставьте ссылку на YouTube сюда...',
        'load_video_btn': 'Загрузить видео',
        'original_subtitles': 'Оригинальные субтитры',
        'translated_subtitles': 'Полный перевод',
        'click_word_hint': 'Нажмите на любое слово для перевода',
        
        # Reading Mode
        'reading_instructions': 'Вставьте текст или введите ссылку на статью',
        'paste_text_placeholder': 'Вставьте текст сюда...',
        'article_url_placeholder': 'Или введите ссылку на статью...',
        'load_text_btn': 'Загрузить текст',
        'process_text_btn': 'Обработать текст',
        'text_content_title': 'Содержимое текста',
        'highlight_for_ai': 'Выделите текст и нажмите "Спросить ИИ" для объяснения грамматики',
        
        # Translation Popup
        'translating': 'Перевод...',
        'translation': 'Перевод',
        'meaning': 'Значение',
        'pronunciation': 'Произношение',
        'listen_btn': 'Прослушать',
        'examples_title': 'Примеры предложений',
        'save_to_vocab_btn': 'Сохранить в словарь',
        'ask_ai_btn': 'Спросить ИИ',
        
        # Messages
        'loading': 'Загрузка...',
        'word_saved': 'Слово сохранено в словарь!',
        'error': 'Ошибка',
        'no_subtitles': 'Для этого видео нет субтитров',
        'invalid_url': 'Неверная ссылка',
        'text_too_long': 'Текст слишком длинный. Максимум 50 000 символов.',
        'coming_soon': 'Скоро будет доступно',
        
        # Vocabulary Mode
        'stat_label_total_words': 'Всего слов',
        'stat_label_due_today_words': 'На сегодня',
        'stat_label_learning_words': 'Изучаются',
        'stat_label_mastered_words': 'Освоены',
        'voc_start_review_button': 'Начать повторение',
        'voc_add_word_button': 'Добавить слово',
    },

}

DEFAULT_LANGUAGE = 'en'

def get_text(key, language=DEFAULT_LANGUAGE):
    """Get translated text by key"""
    return LANGUAGES.get(language, LANGUAGES[DEFAULT_LANGUAGE]).get(key, key)

def get_all_texts(language=DEFAULT_LANGUAGE):
    """Get all texts for a specific language"""
    return LANGUAGES.get(language, LANGUAGES[DEFAULT_LANGUAGE])