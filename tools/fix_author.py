#!/usr/bin/env python3
"""외국어판 저자 이름을 모두 Ahn Sangsun으로 맞춘다 (바닥글·저작권 문장·인용 문구·README).
번역 도구가 이름을 安相善, Ан Сансун, An Sangsun 등으로 바꿔 놓은 것을 되돌린다. 한국어판의 '안상선'은 건드리지 않는다.
외국어판을 다시 조립한 뒤 한 번 돌리면 된다.  사용: python3 tools/fix_author.py"""
import glob, html, json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAME = 'Ahn Sangsun'
ONE = (r'安 ?[相尚商上][善宣仙船选先]|アン・サンソン|アン・サンスン|А(?:н|нь) Сан(?:г|ъ)?-? ?[Сс][уо]н[ау]?(?![а-яё])|Ан Санcon'
       r'|\b(?:An|Anh|Anhn|Anxn|Anon|Anna|Anvar|Anshan) Sangs(?:un|eon)\b|\bAn(?:x)?sangsun\b')
WRONG = re.compile(r'(?:%s)(?:（(?:%s|Ahn Sangsun)）)?' % (ONE, ONE))
WORD = re.compile(r'[぀-ヿ一-鿿]')
# 인용 문구: 연도 앞에 적힌 이름은 무엇이든 저자 이름이어야 한다
CITE = re.compile(r'("suggestedCitation"\s*:\s*"|<p id="cite-text">)[^"<(（]{1,40}?(\s*[(（]20\d\d[)）])')


def fix(s):
    def one(m):
        a, b = s2[m.start() - 1:m.start()], s2[m.end():m.end() + 1]
        return (' ' if WORD.match(a) else '') + NAME + (' ' if WORD.match(b) else '')
    s2 = CITE.sub(lambda m: m[1] + NAME + m[2], s)
    return WRONG.sub(one, s2)


if __name__ == '__main__':
    n = 0
    fs = [f for L in ('en', 'zh', 'ja', 'uz', 'ru', 'vi') for f in glob.glob(os.path.join(ROOT, '**', '*.%s.html' % L), recursive=True)]
    for f in sorted(fs) + [os.path.join(ROOT, 'README.md')]:
        s = open(f, encoding='utf-8', newline='').read()
        t = fix(s)
        if t != s:
            open(f, 'w', encoding='utf-8', newline='').write(t)
            n += 1
    print('고친 파일', n)
