import re
import html


def text_formatting(text: str) -> str:
    text = html.unescape(text)
    text = re.sub(r'<br\s*/?>', '\n', text, flags=re.IGNORECASE)
    text = re.sub(r'<[^>]+>', '', text)
    text = re.sub(r'\\\(|\\\)', '', text)
    replacements = {
        r'\\leq': '<=',
        r'\\ge': '>=',
        r'\\lt': '<',
        r'\\gt': '>',
        r'\\ne': '!=',
        r'\\cdot': '*',
        r'\\times': '×',
        r'\\div': '/',
        r'\\pm': '±',
        r'\\mp': '∓',
        r'\\approx': '≈',
        r'\\equiv': '≡',
        r'\\sqrt': 'sqrt',
        r'\\infty': '∞',
        r'\\partial': '∂',
        r'\\nabla': '∇',
    }
    for cmd, repl in replacements.items():
        text = text.replace(cmd, repl)
    text = re.sub(r' +', ' ', text)
    text = re.sub(r' \.', '.', text)
    text = re.sub(r' ,', ',', text)
    return text.strip()