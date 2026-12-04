# -*- coding: utf-8 -*-
"""各話の台本(episodes/part1/epNNN.md)を data/ep_*.py から再生成する。
使い方:  python3 scripts/script_gen/run.py            # 全話
         python3 scripts/script_gen/run.py 37 38      # 指定話のみ
         python3 scripts/script_gen/run.py --check    # 書き込まず検証だけ
"""
import sys, glob, re, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen, letters
REPO = gen.REPO
OUT = os.path.join(REPO, 'episodes', 'part1')
EPS = {}
for f in sorted(glob.glob(os.path.join(HERE, 'data', 'ep_*.py'))):
    ns = {}; exec(open(f, encoding='utf-8').read(), ns); EPS.update(ns['EPS'])

def fill_title(n, E):
    """title/theme は data に無ければ、既存の epNNN.md の1行目と「- テーマ：」行から取る。"""
    if 'title' in E: return
    t = open(os.path.join(OUT, 'ep%03d.md' % n), encoding='utf-8').read().split('\n')
    E['title'] = re.sub(r'^# 【第\d+の煩悩 / 108】', '', t[0])
    th = [l for l in t if l.startswith('- テーマ：')]
    E['theme'] = th[0][len('- テーマ：'):] if th else E['title']

def nxt_text(n):
    if n == 18: return "次回は第1章の総集編、018.5。18理論と9システムのランキングを発表します。"  # 初版の文言を維持
    if n == 108: return "次回は第108.5回、第1部の完結総集編。全108回の総合ランキングを発表します。"
    if n % 18 == 0:
        c = n // 18
        return "次回は第%03d.5回、第%d章の総集編。18理論と9システムのランキングを発表します。" % (n, c)
    if n + 1 in EPS:
        return "次回は第%03dの煩悩『%s』。" % (n + 1, EPS[n + 1]['trans'])
    return "次回は第%03dの煩悩。" % (n + 1)

if __name__ == '__main__':
    args = sys.argv[1:]; check = '--check' in args
    only = [int(x) for x in args if x.isdigit()] or sorted(EPS)
    for n in only:
        fill_title(n, EPS[n])
        out, tot, dt, ch = gen.gen(EPS[n], nxt_text(n))   # 上限違反はここで AssertionError
        out, ch = letters.finalize(out)
        if not check:
            open(os.path.join(OUT, 'ep%03d.md' % n), 'w', encoding='utf-8').write(out)
        print(n, tot, sum(tot), dt, ch)
