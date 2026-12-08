"""Compute the letter path (the order of learning letters) from words.json.

How it works:
- every word gets a weight: top-500 words and hand-added short words count 1.0,
  ranks 501-1000 count 0.6, the rest 0.35;
- the first letters are fixed to ա մ ի (the most common vowel plus two letters
  that already make real words: մի, իմ);
- then letters are added one by one, each time taking the letter that unlocks the most
  weighted words now, plus half of what the best next letter would add (a small look-ahead);
- the result is cut into steps of 3. Look-alike letters (դ/ղ, գ/զ, ո/ս/ռ, հ/ի, պ/փ, չ/ջ)
  were checked by hand not to share a step.

Run:  python3 tools/letter_path.py
Copy the printed steps into PATH in index.html if words.json changes a lot.
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(os.path.join(HERE, '..', 'words.json'), encoding='utf-8'))['words']
FREQ = ['ա', 'ն', 'ր', 'ո', 'ե', 'ի', 'մ', 'ու', 'կ', 'տ', 'յ', 'վ', 'ս', 'լ', 'հ', 'թ', 'գ', 'ը', 'դ', 'ց',
        'բ', 'է', 'պ', 'ք', 'ղ', 'ծ', 'շ', 'և', 'զ', 'ռ', 'խ', 'ջ', 'չ', 'ժ', 'փ', 'ձ', 'ֆ', 'օ', 'ճ']
START = ['ա', 'մ', 'ի']
STEP = 3


def units(s):
    out, i, s = [], 0, s.lower()
    while i < len(s):
        if s[i] == ' ':
            i += 1
        elif s[i] == 'ո' and s[i + 1:i + 2] == 'ւ':
            out.append('ու'); i += 2
        else:
            out.append(s[i]); i += 1
    return out


def weight(w):
    if w.get('extra'):
        return 1.0
    r = w.get('rank')
    return 1.0 if r and r <= 500 else 0.6 if r and r <= 1000 else 0.35


W = [(set(u for u in units(w['hy']) if u in FREQ), weight(w)) for w in WORDS]
W = [x for x in W if x[0]]


def score(K):
    return sum(wt for us, wt in W if us <= K)


def count(K):
    return sum(1 for us, _ in W if us <= K)


K, order = set(START), list(START)
while len(K) < len(FREQ):
    rest = [l for l in FREQ if l not in K]
    best = None
    for a in rest:
        s1 = score(K | {a})
        s2 = max([score(K | {a, b}) for b in rest if b != a] or [s1])
        v = s1 + 0.5 * s2 - 0.001 * FREQ.index(a)
        if best is None or v > best[0]:
            best = (v, a)
    K.add(best[1]); order.append(best[1])

steps = [order[i:i + STEP] for i in range(0, len(order), STEP)]
print('PATH=[' + ','.join('[' + ','.join("'%s'" % l for l in st) + ']' for st in steps) + '];')
for name, o in (('frequency', FREQ), ('path', order)):
    print('%-9s words open after N letters:' % name,
          ', '.join('%d→%d' % (n, count(set(o[:n]))) for n in (3, 6, 9, 12, 15, 18, 21, 24, 30)))
