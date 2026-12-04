# -*- coding: utf-8 -*-
"""第2部 拡張（121〜）とバッチ総集編（144.5〜）を、scripts/data/part2_expansion.psv と data_p2/x_*.py から再生成する。
使い方:  python3 scripts/script_gen/run_part2x.py            # psv にあって X[n] もある全話と、バッチ総集編
         python3 scripts/script_gen/run_part2x.py 121 125    # 指定の回だけ
         python3 scripts/script_gen/run_part2x.py summary    # バッチ総集編（144.5）だけ
         python3 scripts/script_gen/run_part2x.py --check    # 書かずに検証だけ
注意: scripts/generate.sh は既存の epNNN.md を上書きしない。このスクリプトは上書きする。
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen_part2x as g, letters
REPO = g.REPO
if __name__ == '__main__':
    args = sys.argv[1:]; check = '--check' in args
    nums = [int(x) for x in args if x.isdigit()]
    todo = nums or ([] if 'summary' in args else sorted(g.ROWS))
    for n in todo:
        if n not in g.X:
            print(n, "X[n] が無いのでスキップ（data_p2/x_*.py に足す）"); continue
        out, ch, k = g.build(n)
        out, ch = letters.finalize(out)
        if not check: open(os.path.join(REPO, 'episodes', 'part2', 'ep%d.md' % n), 'w', encoding='utf-8').write(out)
        print(n, ch, "約%d分%02d秒" % (int(ch/6//60), int(ch/6 % 60)), "第1部の回%d" % k)
    if not nums or 'summary' in args:
        b = 0
        while g.bspan(b)[0] <= max(g.ROWS):
            ids = [n for n in range(g.bspan(b)[0], g.bspan(b)[1]+1) if n in g.ROWS]
            if ids and all(n in g.X for n in ids):
                out, ch = g.build_summary(b)
                out, ch = letters.finalize(out)
                if not check: open(os.path.join(REPO, 'episodes', 'summary', 'ep%d_5_summary.md' % g.bspan(b)[1]), 'w', encoding='utf-8').write(out)
                print("%d.5" % g.bspan(b)[1], ch, "約%d分%02d秒" % (int(ch/6//60), int(ch/6 % 60)))
            b += 1
