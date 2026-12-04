# -*- coding: utf-8 -*-
"""全話の台本の冒頭に置く固定の前置き。短い版（約7秒）を全話に、長い版（3行・約15秒）を第001回と総集編（x.5）に置く。
文言を変えるときは、ここだけを直して全ジェネレーターを再実行する。"""
SHORT = ["ゲーム理論と、歴史の中で起動されてきた仕組みたちを理解し、現代の攻略として利用していく。"]
FULL = SHORT + ["9つの規範を同じ盤面に並べ、どこで詰むかを数字で確かめます。",
                "点数は、気持ちではなく、仕組みとして回した結果です。"]

def head(full=False):
    n = sum(len(t) for t in (FULL if full else SHORT))
    return "### 【前置き】（固定・約%d秒）" % round(n / 6)

def add(S, V, full=False):
    """S: 台本の行リストに行を足す関数 or リスト、V: 読み上げ行を足す関数（S と sp の両方に足す）。"""
    L = FULL if full else SHORT
    S.append(head(full))
    for t in L: V("🎙️ 未来の声：「%s」" % t)
    S.append("📺 前置き字幕：「%s」" % L[0])
    S.append("")
