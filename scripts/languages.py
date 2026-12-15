"""Cross-language links for source readers. The HTML reader has its own switch."""
import re

def switch(lang, filename, command=False):
    prefix = '../../' if command else '../'
    other, label = ('zh', '简体中文') if lang=='en' else ('en', 'English')
    folder = 'commands/' if command else ''
    return f'[{label}]({prefix}{other}/{folder}{filename})'

def add_switch(text, lang, filename, command=False):
    heading, body = text.split('\n\n',1)
    return heading+'\n\n'+switch(lang, filename, command)+'\n\n'+body

def for_reader(text):
    return re.sub(r'(?m)^\[(?:English|简体中文)\]\((?:\.\./){1,2}(?:en|zh)/(?:commands/)?[\w-]+\.md\)\n\n','',text,count=1)
