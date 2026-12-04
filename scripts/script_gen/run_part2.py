# -*- coding: utf-8 -*-
"""第2部 基幹 109〜120 と 120.5 を再生成する。
使い方:  python3 scripts/script_gen/run_part2.py            # 109〜120 と 120.5
         python3 scripts/script_gen/run_part2.py 109 112    # 指定の回だけ
         python3 scripts/script_gen/run_part2.py --check    # 書き込まず検証だけ
         python3 scripts/script_gen/run_part2.py summary    # 120.5 だけ
注意: scripts/generate.sh は既存ファイルを上書きしない。このスクリプトは上書きする（中身は data_p2/ から作る）。
"""
import sys, os
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen_part2 as g, letters
REPO = g.REPO
if __name__ == '__main__':
    args = sys.argv[1:]; check = '--check' in args
    nums = [int(x) for x in args if x.isdigit()] or list(g.ORDER)
    for n in nums:
        out, ch, (mb, ma), k = g.build(n)
        out, ch = letters.finalize(out)
        if not check: open(os.path.join(REPO, 'episodes', 'part2', 'ep%03d.md' % n), 'w', encoding='utf-8').write(out)
        print(n, ch, "約%d分%02d秒" % (int(ch/6//60), int(ch/6 % 60)), "救う回%d" % k, "平均 %.1f→%.1f" % (mb, ma))
    if (not [x for x in args if x.isdigit()]) or 'summary' in args:
        out, ch = g.build_summary()
        out, ch = letters.finalize(out)
        if not check: open(os.path.join(REPO, 'episodes', 'summary', 'ep120_5_summary.md'), 'w', encoding='utf-8').write(out)
        print("120.5", ch, "約%d分%02d秒" % (int(ch/6//60), int(ch/6 % 60)))
