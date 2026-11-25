"""Convert a CLDR keyboard XML (ldmlKeyboard, release-42) into one layout entry for keyboards.json.
Usage: python3 -I cldr2json.py <cldr.xml> <out.json>
Only the base and Shift maps are used. ISO positions are turned into KeyboardEvent.code values."""
import sys, json, re, xml.etree.ElementTree as ET

ISO2CODE = {'E00': 'Backquote', 'E11': 'Minus', 'E12': 'Equal',
            'D11': 'BracketLeft', 'D12': 'BracketRight', 'D13': 'Backslash',
            'C10': 'Semicolon', 'C11': 'Quote', 'C12': 'Backslash',
            'B00': 'IntlBackslash', 'B08': 'Comma', 'B09': 'Period', 'B10': 'Slash', 'A03': 'Space'}
for i in range(1, 11):
    ISO2CODE['E%02d' % i] = 'Digit%d' % (i % 10)
for row, letters in (('D', 'QWERTYUIOP'), ('C', 'ASDFGHJKL'), ('B', 'ZXCVBNM')):
    for i, ch in enumerate(letters, 1):
        ISO2CODE['%s%02d' % (row, i)] = 'Key' + ch


def unesc(s):
    return re.sub(r'\\u\{([0-9a-fA-F]+)\}', lambda m: chr(int(m.group(1), 16)), s)


root = ET.parse(sys.argv[1]).getroot()
maps = {}
for km in root.findall('keyMap'):
    mod = km.get('modifiers') or ''
    if mod in ('', 'shift'):
        maps[mod] = {m.get('iso'): unesc(m.get('to')) for m in km.findall('map')}
keys = []
for iso, lo in maps[''].items():
    if iso == 'A03':
        continue
    keys.append({'code': ISO2CODE[iso], 'iso': iso, 'lo': lo, 'up': maps['shift'].get(iso, lo)})
order = ['E', 'D', 'C', 'B']
keys.sort(key=lambda k: (order.index(k['iso'][0]), k['iso']))
json.dump(keys, open(sys.argv[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(keys), 'keys')
