"""
Language utilities for number conversion
Supports English, Arabic, and Urdu numerals
"""
import arabic_reshaper
from bidi.algorithm import get_display

# Numeral systems for different languages
NUMERALS = {
    'English': ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9'],
    'Arabic': ['٠', '١', '٢', '٣', '٤', '٥', '٦', '٧', '٨', '٩'],
    'Urdu': ['۰', '۱', '۲', '۳', '۴', '۵', '۶', '۷', '۸', '۹']
}

def convert_number(number, language='English'):
    """
    Convert a number to the specified language's numeral system

    Args:
        number: Integer or string to convert
        language: Target language (English, Arabic, or Urdu)

    Returns:
        String with converted numerals
    """
    if language not in NUMERALS:
        language = 'English'

    number_str = str(number)
    result = ''

    for char in number_str:
        if char.isdigit():
            result += NUMERALS[language][int(char)]
        else:
            result += char

    return result

def get_available_languages():
    """Return list of available languages"""
    return list(NUMERALS.keys())

# Day names in different languages
DAY_NAMES = {
    'English': ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday'],
    'Arabic': ['الإثنين', 'الثلاثاء', 'الأربعاء', 'الخميس', 'الجمعة', 'السبت', 'الأحد'],
    'Urdu': ['پیر', 'منگل', 'بدھ', 'جمعرات', 'جمعہ', 'ہفتہ', 'اتوار']
}

# Month names in different languages
MONTH_NAMES = {
    'English': ['January', 'February', 'March', 'April', 'May', 'June',
                'July', 'August', 'September', 'October', 'November', 'December'],
    'Arabic': ['يناير', 'فبراير', 'مارس', 'أبريل', 'مايو', 'يونيو',
               'يوليو', 'أغسطس', 'سبتمبر', 'أكتوبر', 'نوفمبر', 'ديسمبر'],
    'Urdu': ['جنوری', 'فروری', 'مارچ', 'اپریل', 'مئی', 'جون',
             'جولائی', 'اگست', 'ستمبر', 'اکتوبر', 'نومبر', 'دسمبر']
}

# UI Text translations
TRANSLATIONS = {
    'English': {
        'title': 'Multilingual Clock',
        'digital_clock': 'Digital Clock',
        'analog_clock': 'Analog Clock',
        'instruction1': 'Click language buttons to change numerals',
        'instruction2': 'Press 1, 2, 3 for quick language switch',
        'instruction3': 'Press ESC or Q to quit'
    },
    'Arabic': {
        'title': 'ساعة متعددة اللغات',
        'digital_clock': 'ساعة رقمية',
        'analog_clock': 'ساعة تناظرية',
        'instruction1': 'انقر فوق أزرار اللغة لتغيير الأرقام',
        'instruction2': 'اضغط ١، ٢، ٣ للتبديل السريع للغة',
        'instruction3': 'Press ESC or Q to quit'
    },
    'Urdu': {
        'title': 'متعدد زبانوں کی گھڑی',
        'digital_clock': 'ڈیجیٹل گھڑی',
        'analog_clock': 'اینالاگ گھڑی',
        'instruction1': 'اعداد کو تبدیل کرنے کے لیے زبان کے بٹن پر کلک کریں',
        'instruction2': 'تیز رفتار زبان کی تبدیلی کے لیے ۱، ۲، ۳ دبائیں',
        'instruction3': 'Press ESC or Q to quit'
    }
}

def get_translation(language, key):
    """Get translated text for a given language and key"""
    if language not in TRANSLATIONS:
        language = 'English'
    return TRANSLATIONS[language].get(key, TRANSLATIONS['English'][key])

def get_day_name(day_index, language):
    """
    Get day name in the specified language
    day_index: 0=Monday, 1=Tuesday, ..., 6=Sunday
    """
    if language not in DAY_NAMES:
        language = 'English'
    return DAY_NAMES[language][day_index]

def get_month_name(month_index, language):
    """
    Get month name in the specified language
    month_index: 0=January, 1=February, ..., 11=December
    """
    if language not in MONTH_NAMES:
        language = 'English'
    return MONTH_NAMES[language][month_index]

def reshape_text(text, language):
    """
    Reshape text for proper display in Arabic and Urdu
    These languages require letter shaping and right-to-left display
    """
    if language in ['Arabic', 'Urdu']:
        # Reshape Arabic/Urdu text to connect letters properly
        reshaped_text = arabic_reshaper.reshape(text)
        # Apply bidirectional algorithm for right-to-left display
        bidi_text = get_display(reshaped_text)
        return bidi_text
    return text

def reshape_mixed_text(text, language):
    """
    Special handling for text with mixed Arabic/Urdu and Latin characters
    Protects Latin words like ESC, Q from being scrambled
    """
    if language not in ['Arabic', 'Urdu']:
        return text

    # Replace Latin markers with placeholders before reshaping
    text = text.replace('[ESC]', '<<<ESC>>>')
    text = text.replace('[Q]', '<<<Q>>>')

    # Reshape the text
    reshaped_text = arabic_reshaper.reshape(text)
    bidi_text = get_display(reshaped_text)

    # Put back the Latin text
    bidi_text = bidi_text.replace('<<<ESC>>>', 'ESC')
    bidi_text = bidi_text.replace('<<<Q>>>', 'Q')

    return bidi_text
