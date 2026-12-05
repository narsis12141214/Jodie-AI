#!/usr/bin/env python3
"""Machine check for customer-facing copy. Blocking checks fail the run; soft checks print warnings.

Usage:
  python3 tools/copy_check.py <draft.md|.txt|.html|.py> [--deliverable] [--justify "word:reason" ...]
    .py  = a copy module with NEW = [(old, new), ...]; only the new text is checked
    .html = tags stripped
    --deliverable  also requires the sections READ RECEIPT, TRACE, FACTS USED, H1 TEST, SELF-CHECK
    --justify      keep a banned word with a written reason (printed, counted as justified)

Blocking: em dashes, exclamation marks, unjustified banned words, missing deliverable sections,
          audience lines not on the allowed list.
Warnings: method-teaching sentences, abstractions about the photographs, sentences over 25 words,
          ALL-CAPS emphasis, "I/we" heavier than "you".
List: .claude/skills/copy-playbook/banned-words.md
"""
import sys, os, re, html, argparse, importlib.util

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIST = os.path.join(ROOT, '.claude', 'skills', 'copy-playbook', 'banned-words.md')
ALWAYS_ALLOWED = {'documentary'}
CAPS_OK = {'UK', 'USA', 'US', 'EU', 'WSJ', 'FAQ', 'GBP', 'SEO', 'H1', 'H2', 'CTA', 'PDF', 'HTML', 'LGBTQ', 'AI', 'OK', 'ID'}

def load_list():
    banned, audience = [], []
    sec = None
    for raw in open(LIST, encoding='utf-8'):
        line = raw.strip()
        if line.startswith('## '):
            sec = line[3:].lower(); continue
        if not line or line.startswith('-') or line.startswith('#'):
            if sec and 'audience' in sec and line.startswith('-'): pass
            continue
        if sec and ('crutches' in sec or 'forbidden' in sec):
            head = line.split(' (')[0]
            for v in head.split('|'):
                v = v.strip().lower()
                if v and v not in ALWAYS_ALLOWED: banned.append(v)
        elif sec and 'audience' in sec:
            for v in re.split(r';', line):
                v = re.sub(r'\(.*?\)', '', v).strip().lower()
                if v: audience.append(v)
    return banned, audience

def extract(path):
    if path.endswith('.py'):
        spec = importlib.util.spec_from_file_location('c', path); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        return '\n'.join(re.sub(r'<[^>]+>', ' ', new) for _, new in getattr(m, 'NEW', []))
    t = open(path, encoding='utf-8').read()
    if path.endswith('.html'):
        t = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', t, flags=re.S)
        t = re.sub(r'<br\s*/?>|</(p|div|li|h[1-6])>', '\n', t)
        t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
    return t

def sentences(text):
    out = []
    for para in text.splitlines():
        para = para.strip()
        if not para: continue
        out += [s.strip() for s in re.split(r'(?<=[.!?])\s+', para) if s.strip()]
    return out

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('path'); ap.add_argument('--deliverable', action='store_true')
    ap.add_argument('--justify', action='append', default=[])
    a = ap.parse_args()
    banned, audience = load_list()
    justified = {j.split(':', 1)[0].strip().lower(): j.split(':', 1)[1].strip() for j in a.justify if ':' in j}
    text = extract(a.path); low = text.lower()
    sents = sentences(text)
    fails, warns = [], []

    em = text.count('—'); en = text.count('–')
    if em: fails.append(f"{em} em dash(es)")
    if en: warns.append(f"{en} en dash(es): check they are ranges, not sentence breaks")
    ex = len(re.findall(r'!', re.sub(r'\!\[', '', text)))
    if ex: fails.append(f"{ex} exclamation mark(s)")

    hits = []
    for w in sorted(set(banned), key=len, reverse=True):
        for m in re.finditer(r'(?<![\w-])' + re.escape(w) + r'(?![\w-])', low):
            s = next((s for s in sents if w in s.lower()), '')
            in_quote = s.lstrip().startswith(('“', '"', '‘', "'"))
            hits.append((w, s[:110], in_quote))
    seen = set(); uniq = [h for h in hits if not (h[:2] in seen or seen.add(h[:2]))]
    unj = [h for h in uniq if not h[2] and h[0] not in justified]
    if unj: fails.append(f"{len(unj)} unjustified banned word/phrase hit(s)")

    aud = [s for s in sents if re.search(r'\bfor (\w+ ){0,3}couples\b', s, re.I)]
    bad_aud = [s for s in aud if not any(p in s.lower() for p in audience)]
    if bad_aud: fails.append(f"{len(bad_aud)} audience line(s) not on the allowed list")

    teach = [s for s in sents if re.search(r'\b(pose|poses|posing|posed|prompt|prompts|my (method|approach|process) is|i use |direction that|not a pose|stiff|awkward)\b', s, re.I) and not s.lstrip().startswith(('“', '"'))]
    if teach: warns.append(f"{len(teach)} sentence(s) that name or explain the method (show, don't teach)")
    abstract = [s for s in sents if re.search(r'\b(about (you|the two of you|them)|feel like you|look like you|who you (are|really are)|be yourselves|yourselves)\b', s, re.I)]
    if abstract: warns.append(f"{len(abstract)} abstraction(s) about the photographs: each needs a concrete image beside it")
    long = [s for s in sents if len(s.split()) > 25]
    if long: warns.append(f"{len(long)} sentence(s) over 25 words")
    caps = sorted({w for w in re.findall(r'\b[A-Z]{3,}\b', text) if w not in CAPS_OK})
    if caps: warns.append(f"ALL-CAPS words: {', '.join(caps[:10])}")
    you = len(re.findall(r'\b(you|your|yours)\b', low)); me = len(re.findall(r'\b(i|we|my|our|me|us)\b', low))
    if me > you: warns.append(f"'I/we' ({me}) outnumber 'you' ({you}); Maddie's audit: talk to the couple")

    if a.deliverable:
        missing = [k for k in ['READ RECEIPT', 'TRACE', 'FACTS USED', 'H1 TEST', 'SELF-CHECK'] if k not in text.upper()]
        if missing: fails.append("deliverable sections missing: " + ', '.join(missing))

    print(f"# copy_check: {os.path.relpath(a.path, ROOT)}\n")
    print(f"Sentences {len(sents)}, words {len(text.split())}, average sentence {sum(len(s.split()) for s in sents)/max(1,len(sents)):.0f} words, longest {max((len(s.split()) for s in sents), default=0)}.\n")
    print("## " + ("FAIL" if fails else "PASS (blocking checks)"))
    for f in fails: print(f"- {f}")
    if unj:
        print("\nBanned hits (unjustified):")
        for w, s, _ in unj: print(f"- **{w}**: {s}")
    kept = [h for h in uniq if h[2] or h[0] in justified]
    if kept:
        print("\nBanned words kept (in quotes or justified):")
        for w, s, q in kept: print(f"- {w}: {'verbatim quote' if q else justified.get(w)}: {s}")
    if bad_aud:
        print("\nAudience lines not on the allowed list:")
        for s in bad_aud: print(f"- {s[:140]}")
    print("\n## Warnings")
    for w in warns: print(f"- {w}")
    for label, rows in [("Method-teaching sentences", teach), ("Abstractions", abstract), ("Over 25 words", long)]:
        if rows:
            print(f"\n{label}:")
            for s in rows[:12]: print(f"- {s[:140]}")
    sys.exit(1 if fails else 0)

if __name__ == '__main__':
    main()
