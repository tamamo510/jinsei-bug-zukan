# -*- coding: utf-8 -*-
"""歴史シリーズの台本を生成する。使い方：python3 scripts/script_gen/run_history.py [01 02 …] [--check]
引数なし＝H01〜H10 と HR01〜HR10 のすべて。番号を渡すと、その番号の出題編と解答編だけ。--check は書かずに長さだけ確認する。"""
import sys, os, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_history as gh
args = sys.argv[1:]
only = [a.zfill(2) for a in args if a.isdigit()] or None
d = tempfile.mkdtemp() if '--check' in args else None
for name, n, ab in gh.write_all(only, d):
    s = round(n / 6)
    print(name, n, "約%d分%02d秒" % (s // 60, s % 60), ("採点 %d→%d" % ab) if ab else "", "" if 1080 <= n <= 1800 else "← 3〜5分の範囲外")
