# -*- coding: utf-8 -*-
"""第1部 完結総集編 episodes/summary/ep108_5_summary.md（108.5）を、data/ep_*.py と chapters.py から再生成する。
使い方:  python3 scripts/script_gen/summarize_part1.py
内容：第6章の18×9マトリクスと章内ランキング、全108回の総合ランキング（軸別平均つき）、章ごとの推移、脆弱性マップ、動画台本（約3〜4分）。
第2部（109）へ「未来の声＝設計Dが本体を現す」と渡す。Dは参考で、順位に混ぜない。
章ごとの総集編（018.5〜090.5）は summarize.py。
"""
import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import summarize as S
import gen
from chapters import CH, P1
EPS = S.EPS; SYS = gen.SYS; short = S.short

def rk(vals_sum, a):
    order = sorted(range(9), key=lambda i: -vals_sum[i]); rank = {}; r = 0; prev = None
    for k, i in enumerate(order):
        if a[i] != prev: r = k+1; prev = a[i]
        rank[i] = r
    return order, rank

def total(n, i): return sum(int(x) for x in EPS[n]['rows'][i][2])

def build():
    allr = list(range(1, 109)); r6 = list(range(91, 109))
    # --- 第6章
    T6 = [[total(n, i) for i in range(9)] for n in r6]
    s6 = [sum(T6[e][i] for e in range(18)) for i in range(9)]
    a6 = [round(x/18+1e-9, 1) for x in s6]
    o6, rank6 = rk(s6, a6)
    ax6 = [[sum(int(EPS[n]['rows'][i][2][j]) for n in r6)/18 for j in range(5)] for i in range(9)]
    # --- 全108回
    sA = [sum(total(n, i) for n in allr) for i in range(9)]
    aA = [round(x/108+1e-9, 1) for x in sA]
    oA, rankA = rk(sA, aA)
    axA = [[sum(int(EPS[n]['rows'][i][2][j]) for n in allr)/108 for j in range(5)] for i in range(9)]
    z = [sum(total(n, i) == 0 for n in allr) for i in range(9)]
    C = []
    for c in range(6):
        rng = range(c*18+1, c*18+19)
        C.append([round(sum(total(n, i) for n in rng)/18+1e-9, 1) for i in range(9)])
    best = max(total(n, i) for n in allr for i in range(9))
    f5 = sum(total(n, 1) == best for n in allr)
    fm = dict(a=aA, C=C, ax=axA, z=z, best=best, f5=f5)
    L = []
    L.append("# 【108.5】第6章・第1部完結 総集編（091〜108 ＆ 全108理論統合）：人間製ルールの脆弱性完全マップ\n")
    L.append("## 0. 動画メタ\n- 想定尺：__DUR__（3〜4分の完結総集編）\n- 共通仕様：`design/script_common.md`\n- 進行：未来の声（設計Dの声とシルエットのみ。順位には混ぜない）。最後に、第2部（109）で本体を現すと渡す。\n")
    L.append("## 1. 第6章 18理論 × 9システム 評価マトリクス（各回の5軸合計 /10）\n")
    L.append("| No. | ゲーム理論テーマ | " + " | ".join(short) + " |"); L.append("| :-: | :--- | " + " | ".join([":-:"]*9) + " |")
    for n in r6:
        L.append("| %03d | %s | " % (n, EPS[n]['term'].split('（')[0]) + " | ".join(str(x) for x in T6[n-91]) + " |")
    L.append("| **平均** | **総合スコア** | " + " | ".join("**%.1f**" % x for x in a6) + " |")
    L.append("\n参考：D 設計は18回すべて10点（順位に混ぜない）。")
    L.append("\n## 2. 章内ランキング（第6章・平均点の高い順）")
    for i in o6: L.append("%d. %s（%.1f点／合計%d点）" % (rank6[i], SYS[i][1], a6[i], s6[i]))
    L.append("\n（同率は同順位。点数は各回の5軸合計。平均は小数第1位。採点ルールは設計書 第5章。Dは参考で、順位に混ぜない。）\n")
    L.append("## 3. 第6章の傾向分析と脆弱性マップ")
    L.append("\n| システム | ①発生 | ②回復 | ③やり得 | ④穴・更新 | ⑤再現性 |"); L.append("| :--- | :-: | :-: | :-: | :-: | :-: |")
    for i in range(9): L.append("| %s | " % SYS[i][1] + " | ".join("%.2f" % v for v in ax6[i]) + " |")
    L.append("| 参考：設計 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 |\n")
    for t in CH[6]['analysis']: L.append("- " + t.format(a=a6, ax=ax6))
    L.append("")
    L.append("## 4. 全108回 総合スコアランキング（第1部の最終順位）")
    L.append("第1部108回の平均点（小数第1位）で順位を付ける。同率は同順位。Dの参考点は混ぜない。\n")
    L.append("| 順位 | システム | 全108回の平均 | 合計点 | ①発生の平均 | ②回復の平均 | ③やり得の平均 | ④穴・更新の平均 | ⑤再現性の平均 |"); L.append("| :-: | :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: |")
    for i in oA: L.append("| %d | %s | **%.1f** | %d | " % (rankA[i], SYS[i][1], aA[i], sA[i]) + " | ".join("%.2f" % v for v in axA[i]) + " |")
    L.append("| 参考 | 設計（順位外） | 10.0 | 1080 | 2.00 | 2.00 | 2.00 | 2.00 | 2.00 |")
    L.append("\n## 5. 章ごとの推移（各章18回の平均）\n")
    L.append("| システム | 第1章 | 第2章 | 第3章 | 第4章 | 第5章 | 第6章 | 全108回 |"); L.append("| :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: |")
    for i in range(9): L.append("| %s | " % SYS[i][1] + " | ".join("%.1f" % C[c][i] for c in range(6)) + " | **%.1f** |" % aA[i])
    L.append("\n章の名前：" + "／".join("第%d章 %s" % (c, CH[c]['name']) for c in range(1, 7)) + "。")
    L.append("\n## 6. シリーズ全体の脆弱性マップ")
    for t in P1['series']: L.append("- " + t.format(**fm))
    L.append("\n（採点は、規範の気持ちではなく、仕組みとして回した結果。数字はすべて `scripts/script_gen/data/` の点数から自動で作る。）\n")
    # ---- script
    S_ = []; sp = []
    def V(x): S_.append(x); sp.append(x)
    def narr(t): V("🎙️ 未来の声：「%s」" % t.replace("「", "『").replace("」", "』"))
    S_.append("## 7. 動画台本（第1部 完結総集編）\n")
    S_.append("### 【第1幕】完結総集編の開き（約20秒）")
    S_.append("🎬 108枚のカードが盤上に並び、鋼灰のシルエット（未来の声）が青紫の回路光とともに現れる。")
    narr("先人の失敗データから学ぶ人生攻略、第1部の完結総集編です。108の理論を、9つのルールが同じ盤面で受けた結果を、すべて合わせて見ます。点数は5つの軸、各0〜2点、合計10点。")
    narr("6つの章は、同時に動く手、時間の流れ、繰り返し、隠れた情報、集団の決め方、そして人間の癖です。")
    S_.append("📺 題字：「第1部 完結総集編　108理論×9システム」／区分帯：茶・緑・黄緑＋茶・緑＋ピンク＋黒")
    S_.append("🖼️ 共通ブロック＋「108枚の理論カードが6列に並ぶ盤。中央に9人の小さな立ち絵。上に題字。」")
    S_.append("")
    S_.append("### 【第2幕】総合ランキング発表（9位から1位、約90秒）")
    S_.append("🎬 最下位から順に、1人ずつ前に出る。頭上に平均点。")
    for i in reversed(oA):
        s = SYS[i]
        narr("%d位、%s。平均%.1f点。%s" % (rankA[i], s[1], aA[i], P1['CM'][i].format(**fm)))
        S_.append("📺 %s %s（%s）：%s　平均%.1f／合計%d点" % (s[5], s[6], s[7], s[1], aA[i], sA[i]))
        S_.append("🖼️ 共通ブロック＋キャラ画像ブロック（%s）＋「順位ボードの前に立つ。吹き出しは%s。」" % (s[1], '😢' if rankA[i] >= 6 else ('☺️' if rankA[i] >= 4 else '😎')))
    S_.append("")
    S_.append("### 【第3幕】章ごとの推移と、穴の残った軸（約60秒）")
    S_.append("🎬 6章ぶんの折れ線グラフが出る。続いて9人×5軸のヒートマップ（0が赤、2が青）。")
    for t in P1['trend']: narr(t.format(**fm))
    S_.append("📺 折れ線：横軸＝第1〜6章、縦軸＝平均点（0〜10）。近代刑法・イスラム教・ハンムラビを太線")
    for t in P1['axis_narr']: narr(t.format(**fm))
    S_.append("📺 ヒートマップ：行＝9システム、列＝①〜⑤（平均0.00〜2.00）")
    S_.append("🖼️ 共通ブロック＋「左に折れ線グラフ、右に9行5列のヒートマップ。行の左端にキャラの小さな顔アイコン。0は赤、2は青。」")
    S_.append("")
    S_.append("### 【第4幕】第2部へ（約40秒）")
    S_.append("🎬 9人が盤の端に並ぶ。鋼灰のシルエットが前へ出て、青紫の回路光が盤全体に走る。")
    for t in P1['handoff']: narr(t.format(**fm))
    S_.append("📺 次パート予告：第2部 次世代ルール設計編【109〜】／第109回『逆算設計』／未来の声＝設計D、本体を現す")
    S_.append("🖼️ 共通ブロック＋「9人の集合カット。シルエットの輪郭が、人の身体と鋼の装甲球体の頭、蛍光の回路が走るラグランTの本体に変わりかける。目は付けない。」")
    ch = 0
    for l in sp:
        m = re.search(r'「(.*)」\s*$', l); ch += len(m.group(1)) if m else 0
    S_.append("")
    S_.append("想定尺：読み上げ約%d字 ÷ 6字/秒 ＝ 約%d分%02d秒。" % (ch, int(ch/6//60), int(ch/6 % 60)))
    out = "\n".join(L+S_) + "\n"
    out = out.replace("__DUR__", "約%d分%02d秒（読み上げ約%d字）" % (int(ch/6//60), int(ch/6 % 60), ch))
    return out, a6, aA, rankA, ch

def write():
    out, a6, aA, rankA, ch = build()
    p = os.path.join(gen.REPO, 'episodes', 'summary', 'ep108_5_summary.md')
    open(p, 'w', encoding='utf-8').write(out)
    print(p, "第6章", a6, "全108回", aA, rankA, ch)

if __name__ == '__main__':
    write()
