# -*- coding: utf-8 -*-
"""視聴者に見える文章から、A/B/C/D の記号を消す。
A〜D と L は、制作側の分類記号（内部ID）であり、ジェネレーターの中と design/ の文書だけで使う。
動画に出す文章では、タイプの表示名（規律・祈り・結束・理想・設計）で呼ぶ。出力の最後に finalize() をかける。
"""
import re
# タイプD（鋼＋ドラゴン）の表示名。名前を変えるときは、ここを直して全ジェネレーターを再実行する（手書きの文書の一覧は HANDOFF.md）。
DNAME = "最適"
RULES = [
    (r'繰り返す者D', '繰り返す者'),
    (r'カテゴリD：', ''), (r'カテゴリ[ABCL]：', ''), (r'設計（D）', DNAME), (r'設計D', DNAME), (r'D 設計', DNAME), (r'D設計', DNAME),
    (r'岩（A）', '規律（岩）'), (r'岩（C）', '結束（岩）'), (r'草（B・L）', '祈り・理想（草）'), (r'草（B）', '祈り（草）'),
    (r'結束（C）', '結束'), (r'虫（C）', '結束（虫）'), (r'エスパー（L）', '理想（エスパー）'), (r'悪（L）', '理想（悪）'),
    (r'鋼（D）', DNAME + '（鋼）'), (r'ドラゴン（D）', DNAME + '（ドラゴン）'), (r'炎（D）', DNAME + '（炎）'),
    (r'（B・リベラル）', '（祈り・理想）'), (r'（B・C・リベラル）', '（祈り・結束・理想）'), (r'（A・C上位者・B）', '（規律・結束の上位者・祈り）'),
    (r'A・Cに', '規律・結束に'), (r'B・リベラルに', '祈り・理想に'), (r'CはAの岩', '結束は規律の岩'), (r'Bは虫に2倍', '祈りは虫に2倍'), (r'Cは虫として', '結束は虫として'),
    (r'(?<![A-Za-z0-9ン])[ABCL] ?(?=規律|祈り|結束|理想)', ''),
    (r'A・B・C', '規律・祈り・結束'),
    (r'（A）', '（規律）'), (r'（B）', '（祈り）'), (r'（C）', '（結束）'), (r'（L）', '（理想）'),
    (r'(?<![A-Za-z0-9_`/.\-])D(?![A-Za-z0-9_`/.\-])', DNAME),
]
RX = [(re.compile(a), b) for a, b in RULES]

def clean(t):
    for rx, b in RX: t = rx.sub(b, t)
    return t.replace(DNAME + DNAME, DNAME)

def spoken(text):
    """台本部分（「動画台本」見出し以降）の、🎙️行と🗨️行の「」の中の文字数。"""
    n = 0; on = False
    for l in text.split('\n'):
        if l.startswith('## ') and '動画台本' in l: on = True; continue
        if not on: continue
        if l.startswith('🎙️') or '🗨️' in l:
            m = re.search(r'「(.*)」\s*$', l)
            if m: n += len(m.group(1))
    return n

def finalize(text):
    text = clean(text)
    n = spoken(text); s = int(n / 6)
    dur = "約%d分%02d秒" % (s // 60, s % 60)
    text = re.sub(r'想定尺：約\d+分\d+秒（読み上げ約\d+字）', '想定尺：%s（読み上げ約%d字）' % (dur, n), text)
    text = re.sub(r'想定尺：読み上げ約\d+字 ÷ 6字/秒 ＝ 約\d+分\d+秒。', '想定尺：読み上げ約%d字 ÷ 6字/秒 ＝ %s。' % (n, dur), text)
    return text, n
