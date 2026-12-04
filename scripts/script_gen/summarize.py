# -*- coding: utf-8 -*-
"""章の総集編 episodes/summary/epNNN_5_summary.md を data/ep_*.py と chapters.py から再生成する。
使い方:  python3 scripts/script_gen/summarize.py 3      # 第3章（037〜054 → 054.5）
         python3 scripts/script_gen/summarize.py        # 登録済みの全章
"""
import sys, glob, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen
from chapters import CH
EPS = {}
for f in sorted(glob.glob(os.path.join(HERE, 'data', 'ep_*.py'))):
    ns = {}; exec(open(f, encoding='utf-8').read(), ns); EPS.update(ns['EPS'])
SYS = gen.SYS
short = ["ハンムラビ","近代法","仏教","神道","キリスト","イスラム","ヒンドゥー","儒教","リベラル"]

def build(c):
    cfg = CH[c]; s0 = (c-1)*18+1; rng = list(range(s0, s0+18)); e1 = s0+17
    T = [[sum(int(x) for x in r[2]) for r in EPS[n]['rows']] for n in rng]
    sums = [sum(T[e][i] for e in range(18)) for i in range(9)]
    a = [round(x/18+1e-9, 1) for x in sums]
    order = sorted(range(9), key=lambda i: -sums[i])
    rank = {}; r = 0; prev = None
    for k, i in enumerate(order):
        if a[i] != prev: r = k+1; prev = a[i]
        rank[i] = r
    ax = [[sum(int(EPS[n]['rows'][i][2][j]) for n in rng)/18 for j in range(5)] for i in range(9)]
    L = []
    L.append("# 【%03d.5】第%d章 総集編（%03d〜%03d）：%s 評価マトリクス\n" % (e1, c, s0, e1, cfg['title_theme']))
    L.append("## 0. 動画メタ\n- 想定尺：__DUR__（2〜3分の総集編）\n- 共通仕様：`design/script_common.md`\n- 進行：未来の声（設計Dの声とシルエットのみ。順位には混ぜない）\n")
    L.append("## 1. 18理論 × 9システム 評価マトリクス（各回の5軸合計 /10）\n")
    L.append("| No. | ゲーム理論テーマ | " + " | ".join(short) + " |"); L.append("| :-: | :--- | " + " | ".join([":-:"]*9) + " |")
    for n in rng:
        L.append("| %03d | %s | " % (n, EPS[n]['term'].split('（')[0]) + " | ".join(str(x) for x in T[n-s0]) + " |")
    L.append("| **平均** | **総合スコア** | " + " | ".join("**%.1f**" % x for x in a) + " |")
    L.append("\n参考：D 設計は18回すべて10点（順位に混ぜない）。")
    L.append("\n## 2. 章内ランキング（平均点の高い順）")
    for i in order: L.append("%d. %s（%.1f点／合計%d点）" % (rank[i], SYS[i][1], a[i], sums[i]))
    L.append("\n（同率は同順位。点数は各回の5軸合計。平均は小数第1位。採点ルールは設計書 第5章。Dは参考で、順位に混ぜない。）\n")
    L.append("## 3. 軸別平均（脆弱性マップ：どの軸が穴として残ったか）\n")
    L.append("| システム | ①発生 | ②回復 | ③やり得 | ④穴・更新 | ⑤再現性 |"); L.append("| :--- | :-: | :-: | :-: | :-: | :-: |")
    for i in range(9): L.append("| %s | " % SYS[i][1] + " | ".join("%.2f" % v for v in ax[i]) + " |")
    L.append("| 参考：設計 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 |")
    L.append("\n## 4. 傾向分析")
    for t in cfg['analysis']: L.append("- " + t.format(a=a, ax=ax))
    L.append("")
    S = []; sp = []
    def V(x): S.append(x); sp.append(x)
    def narr(t): V("🎙️ 未来の声：「%s」" % t.replace("「", "『").replace("」", "』"))
    S.append("## 5. 動画台本（総集編）\n")
    S.append("### 【第1幕】総集編の開き（約20秒）")
    S.append("🎬 18枚のカードが盤上に並び、鋼灰のシルエット（未来の声）が青紫の回路光とともに現れる。")
    narr("先人の失敗データから学ぶ人生攻略、第%d章の総集編です。テーマは、%s。18の理論を、9人が同じ盤面で受けた結果を、まとめて見ます。点数は5つの軸、各0〜2点、合計10点。" % (c, cfg['name']))
    S.append("📺 題字：「第%d章 総集編　18理論×9システム」／区分帯：茶・緑・黄緑＋茶・緑＋ピンク＋黒" % c)
    S.append("🖼️ 共通ブロック＋「18枚の理論カードが並ぶ盤。中央に9人の小さな立ち絵。上に題字。」")
    S.append("")
    S.append("### 【第2幕】ランキング発表（9位から1位、約90秒）")
    S.append("🎬 最下位から順に、1人ずつ前に出る。頭上に平均点。")
    CM = cfg['CM']
    for i in reversed(order):
        s = SYS[i]
        narr("%d位、%s。平均%.1f点。%s" % (rank[i], s[1], a[i], CM[i]))
        S.append("📺 %s %s（%s）：%s　平均%.1f／合計%d点" % (s[5], s[6], s[7], s[1], a[i], sums[i]))
        S.append("🖼️ 共通ブロック＋キャラ画像ブロック（%s）＋「順位ボードの前に立つ。吹き出しは%s。」" % (s[1], '😢' if rank[i] >= 6 else ('☺️' if rank[i] >= 4 else '😎')))
    narr("参考として、設計を同じ18の盤に置くと、どの回も10点です。入口管理、損害の本人負担、裁量ゼロの自動執行などを使います。順位には混ぜません。")
    S.append("📺 🔷 参考：設計 18回すべて10点（順位外）")
    S.append("")
    S.append("### 【第3幕】どの軸が穴として残ったか（約50秒）")
    S.append("🎬 9人×5軸の色付きヒートマップ（0が赤、2が青）が出る。")
    for t in cfg['axis_narr']: narr(t)
    S.append("📺 ヒートマップ：行＝9システム、列＝①〜⑤（平均0.00〜2.00）")
    S.append("🖼️ 共通ブロック＋「9行5列のヒートマップ。行の左端にキャラの小さな顔アイコン。0は赤、2は青。」")
    S.append("")
    S.append("### 【第4幕】まとめと次章（約30秒）")
    narr(cfg['wrap'])
    narr("次は%s。%s次回、第%03dの煩悩『%s』。これは気持ちじゃなく、仕組みの結果です。" % (cfg['next_chapter'], cfg['next_pitch'], e1+1, cfg['next_title']))
    S.append("📺 次章予告：" + cfg['next_label'])
    S.append("🖼️ 共通ブロック＋「9人の集合カット。未来の声のシルエットが次章の扉を指さす。」")
    ch = 0
    for l in sp:
        m = re.search(r'「(.*)」\s*$', l); ch += len(m.group(1)) if m else 0
    S.append("")
    S.append("想定尺：読み上げ約%d字 ÷ 6字/秒 ＝ 約%d分%02d秒。" % (ch, int(ch/6//60), int(ch/6 % 60)))
    out = "\n".join(L+S) + "\n"
    out = out.replace("__DUR__", "約%d分%02d秒（読み上げ約%d字）" % (int(ch/6//60), int(ch/6 % 60), ch))
    return e1, out, a, rank, ch

if __name__ == '__main__':
    chs = [int(x) for x in sys.argv[1:]] or sorted(CH)
    for c in chs:
        if CH[c].get('final'):   # 第6章は、第1部の完結総集編（108.5）を別のスクリプトで作る
            import summarize_part1; summarize_part1.write(); continue
        e1, out, a, rank, ch = build(c)
        p = os.path.join(gen.REPO, 'episodes', 'summary', 'ep%03d_5_summary.md' % e1)
        open(p, 'w', encoding='utf-8').write(out); print(p, a, rank, ch)
