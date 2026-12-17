#!/usr/bin/env python3
"""md2html.py: wrap a markdown report in the repo's report style (stdlib only).

Usage: python3 tools/md2html.py <src.md> <head-source.html> <out.html> "<title>"

The style block is copied from <head-source.html> (any earlier report, e.g.
projects/photography/08-12-26/authority-list.html). Handles headings, paragraphs,
bold, italic, inline code, links, bare URLs, fenced code, tables (wrapped in
div.tw), nested bullet and numbered lists, blockquotes and horizontal rules.
Added 17 Dec 2026 after the scratchpad copy was pruned mid-session.
"""
import html
import re
import sys


def esc(s):
    return html.escape(s, quote=False)


def inline(s):
    s = esc(s)
    parts = re.split(r'(`[^`]+`)', s)
    out = []
    for p in parts:
        if len(p) > 1 and p.startswith('`') and p.endswith('`'):
            out.append('<code>' + p[1:-1] + '</code>')
            continue
        p = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', p)
        p = re.sub(r'(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', p)
        p = re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', r'<a href="\2">\1</a>', p)
        p = re.sub(r'(?<![="\'>/])(https?://[^\s<)]+)', r'<a href="\1">\1</a>', p)
        out.append(p)
    return ''.join(out)


def split_cells(line):
    line = line.strip()
    if line.startswith('|'):
        line = line[1:]
    if line.endswith('|'):
        line = line[:-1]
    cells, cur, in_code = [], '', False
    for ch in line:
        if ch == '`':
            in_code = not in_code
        if ch == '|' and not in_code:
            cells.append(cur.strip())
            cur = ''
        else:
            cur += ch
    cells.append(cur.strip())
    return cells


SEP_RE = re.compile(r'^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$')
LIST_RE = re.compile(r'^(\s*)([-*]|\d+[.)])\s+(.*)$')
HEAD_RE = re.compile(r'^(#{1,6})\s+(.*?)\s*#*\s*$')


def render_list(items):
    """items: list of (indent, marker, text). Returns html with simple nesting."""
    out = []
    stack = []  # (indent, tag)

    def close_to(indent):
        while stack and stack[-1][0] > indent:
            out.append('</li></%s>' % stack.pop()[1])

    for indent, marker, text in items:
        tag = 'ol' if marker[0].isdigit() else 'ul'
        if not stack:
            out.append('<%s><li>%s' % (tag, inline(text)))
            stack.append((indent, tag))
            continue
        if indent > stack[-1][0]:
            out.append('<%s><li>%s' % (tag, inline(text)))
            stack.append((indent, tag))
        else:
            close_to(indent)
            if stack and stack[-1][1] != tag and stack[-1][0] == indent:
                out.append('</li></%s><%s><li>%s' % (stack.pop()[1], tag, inline(text)))
                stack.append((indent, tag))
            else:
                out.append('</li><li>%s' % inline(text))
    while stack:
        out.append('</li></%s>' % stack.pop()[1])
    return ''.join(out)


def convert(md):
    lines = md.split('\n')
    out, i, n = [], 0, len(lines)
    while i < n:
        line = lines[i]
        if not line.strip():
            i += 1
            continue
        if line.strip().startswith('```'):
            j = i + 1
            buf = []
            while j < n and not lines[j].strip().startswith('```'):
                buf.append(lines[j])
                j += 1
            out.append('<pre>' + esc('\n'.join(buf)) + '</pre>')
            i = j + 1
            continue
        m = HEAD_RE.match(line)
        if m:
            lvl = len(m.group(1))
            out.append('<h%d>%s</h%d>' % (lvl, inline(m.group(2)), lvl))
            i += 1
            continue
        if re.match(r'^\s*([-*_])\s*(\1\s*){2,}$', line):
            out.append('<hr>')
            i += 1
            continue
        if line.lstrip().startswith('|') and i + 1 < n and SEP_RE.match(lines[i + 1]):
            header = split_cells(line)
            j = i + 2
            rows = []
            while j < n and lines[j].lstrip().startswith('|'):
                rows.append(split_cells(lines[j]))
                j += 1
            t = ['<div class="tw"><table><thead><tr>']
            t += ['<th>%s</th>' % inline(c) for c in header]
            t.append('</tr></thead><tbody>')
            for r in rows:
                t.append('<tr>' + ''.join('<td>%s</td>' % inline(c) for c in r) + '</tr>')
            t.append('</tbody></table></div>')
            out.append(''.join(t))
            i = j
            continue
        if line.lstrip().startswith('>'):
            buf = []
            while i < n and lines[i].lstrip().startswith('>'):
                buf.append(re.sub(r'^\s*>\s?', '', lines[i]))
                i += 1
            out.append('<blockquote>' + convert('\n'.join(buf)) + '</blockquote>')
            continue
        m = LIST_RE.match(line)
        if m:
            items = []
            while i < n:
                m = LIST_RE.match(lines[i])
                if m:
                    items.append([len(m.group(1).expandtabs(4)), m.group(2), m.group(3)])
                    i += 1
                elif lines[i].strip() and lines[i].startswith((' ', '\t')) and items:
                    items[-1][2] += ' ' + lines[i].strip()
                    i += 1
                else:
                    break
            out.append(render_list(items))
            continue
        buf = [line.strip()]
        i += 1
        while i < n and lines[i].strip() and not HEAD_RE.match(lines[i]) \
                and not lines[i].strip().startswith(('```', '|', '>')) \
                and not LIST_RE.match(lines[i]) \
                and not re.match(r'^\s*([-*_])\s*(\1\s*){2,}$', lines[i]):
            buf.append(lines[i].strip())
            i += 1
        out.append('<p>' + inline(' '.join(buf)) + '</p>')
    return '\n'.join(out)


def main():
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    src, head_src, out_path, title = sys.argv[1:5]
    md = open(src, encoding='utf-8').read()
    head = open(head_src, encoding='utf-8').read()
    m = re.search(r'<style>(.*?)</style>', head, re.S)
    style = m.group(1) if m else 'body{font-family:sans-serif;max-width:60rem;margin:2rem auto;padding:0 1rem}'
    body = convert(md)
    doc = ('<!doctype html><html lang="en-GB"><head><meta charset="utf-8">'
           '<meta name="viewport" content="width=device-width,initial-scale=1">'
           '<title>%s</title><style>%s</style></head><body>\n%s\n</body></html>\n'
           % (esc(title), style, body))
    open(out_path, 'w', encoding='utf-8').write(doc)
    print('wrote', out_path, len(doc), 'bytes')


if __name__ == '__main__':
    main()
