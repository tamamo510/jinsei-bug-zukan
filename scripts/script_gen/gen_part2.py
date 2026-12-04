# -*- coding: utf-8 -*-
"""第2部 基幹（109〜120）と 120.5 総集編の生成器。第1部の gen.py と同じ道具立て（SYS・NICK・spoken_len）を使う。
入力: data/ep_*.py（第1部の点数）、data_p2/stubs.py（元の見出し・課題・仕組み・タイプ相性。変えない）、
      data_p2/p_109_114.py と p_115_120.py（各プロトコルの中身）、data_p2/ep120_5_stub.md（120.5 の元の第1〜3節）。
出力: episodes/part2/epNNN.md、episodes/summary/ep120_5_summary.md（run_part2.py が呼ぶ）。

点数の規則（水増し防止）:
  ・「載せた後」は、そのプロトコルが閉じる軸（closes）だけを、旧システムの点にかかわらず2にする。他の軸は第1部のまま。
  ・対象は、第1部の各回のDの行が、そのプロトコル番号を引いている回（data の d[3]）。120 だけは108回すべて。
  ・残す部品はそのまま使うので、点は下がらない。入力の真正性・参加制約・炎の比例性は、設計に組み込まれた条件として、各回の4.に書く。
"""
import sys, re, glob, os, copy
import preface
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen
from gen import SYS, NICK, spoken_len, REPO

EPS = {}
for f in sorted(glob.glob(os.path.join(HERE, 'data', 'ep_*.py'))):
    ns = {}; exec(open(f, encoding='utf-8').read(), ns); EPS.update(ns['EPS'])
ns = {}; exec(open(os.path.join(HERE, 'data_p2', 'stubs.py'), encoding='utf-8').read(), ns); STUB = ns['STUB']
P = {}
for fn in ('p_109_114.py', 'p_115_120.py'):
    ns = {}; exec(open(os.path.join(HERE, 'data_p2', fn), encoding='utf-8').read(), ns); P.update(ns['P'])
NICK['設計'] = (10, "D 次世代設計", "設計", "設計係", "鋼＋ドラゴン／鋼灰＋青紫", "🔷", "設計", "鋼灰＋青紫", 'D')
AXN = "①②③④⑤"
AXNAME = ["①発生", "②回復", "③やり得", "④穴・更新", "⑤再現性"]
SHORT = ["ハンムラビ", "近代法", "仏教", "神道", "キリスト", "イスラム", "ヒンドゥー", "儒教", "リベラル"]
ORDER = list(range(109, 121))

def axs(cl): return "".join(AXN[x-1] for x in cl)
def fid(n): return "F%02d" % (n-108)
def flaw_body(n): return re.sub(r'（[^）]*）', '', re.sub(r'^F\d\d\s*', '', STUB[n]['flaw']))

def cited(n):
    if n == 120: return sorted(EPS)
    return sorted(e for e, E in EPS.items() if str(n) in re.findall(r'\d{3}', E['d'][3]))

def digits(e, i): return [int(c) for c in EPS[e]['rows'][i][2]]

def score_stats(n, eps=None, cl=None):
    """cited 回の平均。before[i][j], after[i][j]（9システム×5軸）と合計の平均。"""
    eps = eps or cited(n); cl = cl or P[n]['closes']
    b = [[sum(digits(e, i)[j] for e in eps)/len(eps) for j in range(5)] for i in range(9)]
    a = [[2.0 if (j+1) in cl else b[i][j] for j in range(5)] for i in range(9)]
    return b, a

def ep_avg(e, cl):
    tb = sum(sum(digits(e, i)) for i in range(9))/9
    ta = sum(sum(2 if (j+1) in cl else digits(e, i)[j] for j in range(5)) for i in range(9))/9
    return tb, ta

def featured(n, k):
    eps = cited(n)
    if n == 120:
        t = {e: ep_avg(e, [])[0] for e in eps}
        return sorted({1, 108, min(t, key=t.get), max(t, key=t.get)})
    by = {}
    for e in eps: by.setdefault((e-1)//18+1, []).append(e)
    pick = [v[0] for c, v in sorted(by.items())]
    if len(pick) > k:
        idx = [round(i*(len(pick)-1)/(k-1)) for i in range(k)]; pick = [pick[i] for i in idx]
    return pick

def ntxt(n):
    if n == 120: return "次回は第120.5回、基幹の総集編。12本を、1つの設計仕様書にまとめます。"
    return "次回は第%03d回『%s』。" % (n+1, P[n+1]['trans'])

def psv_first():
    for l in open(os.path.join(REPO, 'scripts', 'data', 'part2_expansion.psv'), encoding='utf-8'):
        if l.startswith('121|'): return l.split('|')[2]
    return ""

def overall():
    """第1部108回の全体統計（120 と 120.5 で使う）。"""
    tot = [sum(sum(digits(e, i)) for e in EPS)/len(EPS) for i in range(9)]
    return tot

def build(n):
    p = P[n]; st = STUB[n]; N = "%03d" % n
    eps = cited(n); k = len(eps)
    b, a = score_stats(n)
    tb = [sum(r) for r in b]; ta = [sum(r) for r in a]
    mb = sum(tb)/9; ma = sum(ta)/9
    cl = p['closes']
    ov = overall(); best = max(range(9), key=lambda i: ov[i])
    cov = [sum(1 for m in ORDER[:-1] if (j+1) in P[m]['closes']) for j in range(5)]
    ctx = dict(old_avg="%.1f" % (sum(ov)/9), old_best_name=SYS[best][1], old_best="%.1f" % ov[best],
               **{"c%d" % (j+1): cov[j] for j in range(5)})
    def F(t): return t.format(**ctx) if n == 120 and '{' in t else t
    feat = featured(n, 6); fs = feat[:4]
    L = []
    L.append("# " + st['title']); L.append("")
    L.append("## 0. 動画メタ")
    L.append("- 想定尺：__DUR__（3〜5分）")
    L.append("- 今回のプロトコルのタイプ：鋼＋ドラゴン（%s）" % st['types'])
    L.append("- 使うキャラ：設計Dと、その回で出る旧システムの役。進行は未来の声（109で設計Dの本体を現す。以後は設計Dが進行し、採点の順位には混ぜない）。第2幕の主役：%s" % "と".join(p['demo']['who']))
    L.append("- 共通仕様：`design/script_common.md`（色・記法・画像プロンプト共通ブロック）")
    L.append("- サムネ案：大きな題字『%s』。左に設計D、右に旧システムの役。背景に利得表の2×2マスと、青紫の回路光。" % p['trans'])
    L.append("")
    L.append("## 1. 解消すべき旧世界の構造的欠陥（第1部からの引き継ぎ）")
    L.append("- 対象となる課題：" + st['task'])
    L.append("- 第1部で突かれる欠陥：" + st['flaw'])
    L.append("- 第1部で落ちた場面：" + p['fell'])
    L.append("- 救われる第1部の回（%d回）：%s" % (k, "、".join("%03d" % e for e in eps)) + ("（第1部のDの行が、このプロトコルを使うとした回）" if n != 120 else "（全108回）"))
    L.append("")
    L.append("## 2. 応用する数理モデル（客観的事実・定義）")
    L.append("- 学習項目：" + st['term'])
    L.append("- わかりやすい翻訳タイトル：" + p['trans'])
    L.append("- 定理・アルゴリズムの厳密な定義：" + p['defn'])
    L.append("")
    L.append("## 3. 次世代ルールの設計モデル（カテゴリD：設計（鋼＋ドラゴン）／AI・ロボティクス基盤）")
    L.append("- プロトコルの仕組み：" + st['mech'])
    for i, h in enumerate(p['how']): L.append("  %d. %s" % (i+1, h))
    L.append("- タイプ相性の根拠：" + st['types'])
    L.append("- 利得構造の再設計（インセンティブ設計）：" + p['incentive'])
    L.append("- 運営の分担（人間＝目的／AI＝検知・計算・執行・記録／全員＝監査）：")
    L.append("  - 人間（目的の層）：" + p['layers'][0]); L.append("  - AI（執行の層。裁量ゼロ）：" + p['layers'][1]); L.append("  - 全員（監査の層。改ざん不能ログ）：" + p['layers'][2])
    L.append("- 旧9システム（法・宗教・現代思想）との決定的な構造差：" + p['diff'])
    L.append("")
    L.append("### 3-a. 第1部の旧9システムは、どう変わるか（前→後。%d回の平均）" % k)
    L.append("閉じる軸：%s。「後」は、閉じる軸を2にした値（他の軸は第1部のまま）。残す部品はそのまま使う。" % "・".join(AXNAME[j-1] for j in cl))
    L.append("")
    L.append("| No. | システム | ①発生 | ②回復 | ③やり得 | ④穴・更新 | ⑤再現性 | 合計 前→後 (/10) |")
    L.append("| :-: | :--- | :-: | :-: | :-: | :-: | :-: | :-: |")
    for i in range(9):
        cells = [("%.2f→2.00" % b[i][j]) if (j+1) in cl else "%.2f" % b[i][j] for j in range(5)]
        L.append("| %d | %s | %s | %.1f→%.1f |" % (i+1, SYS[i][1], " | ".join(cells), tb[i], ta[i]))
    L.append("| 平均 | 旧9システム | " + " | ".join(("%.2f→2.00" % (sum(b[i][j] for i in range(9))/9)) if (j+1) in cl else "%.2f" % (sum(b[i][j] for i in range(9))/9) for j in range(5)) + " | **%.1f→%.1f** |" % (mb, ma))
    L.append("| 参考 | D 設計 | 2 | 2 | 2 | 2 | 2 | 10（順位に混ぜない） |")
    L.append("")
    L.append("### 3-b. 救われる第1部の回（代表）")
    L.append("")
    L.append("| 回 | 第1部の翻訳タイトル | 旧9システム平均 前→後 | Dを置いたときの帰結（第1部の参考行） |")
    L.append("| :-: | :--- | :-: | :--- |")
    for e in feat:
        x, y = ep_avg(e, cl)
        L.append("| %03d | %s | %.1f→%.1f | %s |" % (e, EPS[e]['trans'], x, y, EPS[e]['d'][1]))
    L.append("")
    L.append("### 3-c. 温故知新：Dは旧システムの上位互換（残すもの・捨てるもの）")
    L.append("")
    L.append("| No. | 旧システム | Dが残す（そのまま取り込む） | Dが捨てる（外す） |")
    L.append("| :-: | :--- | :--- | :--- |")
    for i, (kp, dr) in enumerate(p['keep']): L.append("| %d | %s | %s | %s |" % (i+1, SYS[i][1], kp, dr))
    L.append("")
    L.append("上位互換の意味：旧システムが持っていた予見可能性・回復経路・結束・対話の窓口は、どれも残る。外すのは、穴・固定・裁量・他責・無条件の前提だけ。")
    L.append("")
    L.append("## 4. 設計制約（設計に組み込まれた条件）")
    L.append("- 入力の真正性・参加制約・炎の比例性（第3章3-6）に照らした、このプロトコル固有の制約：" + p['constraint'])
    L.append("")
    L.append("## 5. 実生活での見抜き方と2つのカウンターフレーズ")
    L.append("- 見抜き方のサイン：" + p['sign'])
    L.append("- パターンA【実生活（学校・家庭）】：" + p['cA'][0] + "「" + p['cA'][1] + "」")
    L.append("- パターンB【ネット・SNS（掲示板レスバ）】：" + p['cB'][0] + "「" + p['cB'][1] + "」")
    L.append("")
    # ---- script
    S = []; sp = []
    def V(x): S.append(x); sp.append(x)
    def q(t): return t.replace("「", "『").replace("」", "』")
    def say(spk, emo, txt):
        s = NICK[spk]; V("%s %s 🗨️%s「%s」" % (s[5], s[2], emo, q(txt)))
    def narr(t): V("🎙️ 未来の声：「%s」" % q(t))
    S.append("## 6. 動画台本（フル）"); S.append("")
    preface.add(S, V)
    S.append("### 【第1幕】攻略アイテムの獲得（約30秒）")
    if n == 109:
        S.append("🎬 暗転。鋼灰のシルエットに、青紫の回路光が走る。輪郭が、人の身体と、鋼の装甲球体の頭、蛍光の回路が走るラグランTの本体に変わる。面には『設計』。")
        narr("第2部の始まりです。ここで、本体を現します。未来の声の正体は、設計D。鋼とドラゴンのタイプです。")
        narr("設計Dは、鍋のなかの強い毒ではなく、鍋そのものを割る設計です。")
        S.append("📺 設計D＝鋼＋ドラゴン／役割：目的は人間、執行はAI、監査は全員／三つの動作：鍋を開ける・共食いを不利にする・勝ち残りに毒を持たせない")
        S.append("🖼️ 共通ブロック＋キャラ画像ブロック（設計D）＋「暗転から本体が現れる。鋼の装甲球体の頭に蛍光の回路、面に『設計』。目は付けない。背後に、割れかけた大きな鍋。」")
    else:
        S.append("🎬 暗転から、設計Dが青紫の回路光とともに現れる。背景に題字。")
    narr("先人の失敗データから学ぶ人生攻略。今日の武器は『%s』。意味は『%s』です。" % (st['term'], p['trans']))
    S.append("📺 題字：「第%s回　%s」（正式用語は小さく、翻訳タイトルを大きく）" % (N, p['trans']))
    narr("第1部の欠陥は、%s。%s" % (fid(n), flaw_body(n) + "。"))
    narr(p['kid'])
    S.append("🖼️ 共通ブロック＋「題字カード。設計Dが中央、背後に青紫の回路光。下に『%s』の大きな文字。」" % p['trans'])
    S.append("")
    S.append("### 【第2幕】仕組みの証明（約60秒）")
    S.append("🎬 " + p['demo']['scene'])
    narr("HPとコインの足し算引き算で、仕組みを確かめます。主役は、%sです。" % "と".join(p['demo']['who']))
    for s_ in p['demo']['steps']:
        if s_[0] == 'L': say(s_[1], s_[2], F(s_[3]))
        else:
            narr(F(s_[0])); S.append("📺 " + F(s_[1]))
    narr(F(p['demo']['conc']))
    if n != 120: narr("運営は、3つの層です。人間は、%s。AIは、%s。全員は、%s。" % tuple(p['layers']))
    S.append("📺 運営：人間＝目的／AI＝検知・計算・執行・記録（裁量ゼロ）／全員＝改ざん不能ログの監査")
    S.append("🖼️ 共通ブロック＋「%s」" % p['demo']['img'])
    S.append("")
    S.append("### 【第3幕】温故知新：旧9システムの上位互換（約2分）")
    S.append("🎬 9人が横一列に並び、点数ボードが頭上に出る。設計Dが隣に立ち、1人ずつから部品を受け取る。")
    if n == 120:
        narr("第1部の108回に、12本を重ねると、旧9システムの平均は、%s点から、10点になります。5つの軸が、すべて2点になるからです。" % ctx['old_avg'])
    else:
        titles = "、".join("第%d回『%s』" % (e, EPS[e]['trans']) for e in fs[:3])
        narr("このプロトコルで救われる第1部の回は、%d回。たとえば、%s。" % (k, titles))
    S.append("📺 救われる回：" + "・".join("%03d" % e for e in (eps if n != 120 else feat)) + ("" if n != 120 else "（代表）"))
    if n != 120:
        narr("旧9システムの平均は、%.1f点。このプロトコルを載せると、%.1f点。閉じる軸は、%s。他の軸は、第1部のままです。" % (mb, ma, "と".join(AXNAME[j-1] for j in cl)))
        S.append("📺 旧9システム平均 %.1f→%.1f／閉じる軸：%s／他の軸は第1部のまま" % (mb, ma, axs(cl)))
    narr("ここからは温故知新です。9システムから、残すものと、外すものを見ます。")
    for i, (kp, dr) in enumerate(p['keep']):
        s = SYS[i]
        narr("%d番、%s。残すのは、%s。外すのは、%s。" % (i+1, s[1], kp, dr))
        S.append("📺 %s %s／残す：%s／外す：%s" % (s[5], s[1], kp, dr))
    S.append("🖼️ 共通ブロック＋「9人が一列。設計Dが1人ずつから部品を受け取り、捨てる部品は脇の箱へ入れる。各人の頭上に点数ボード（前→後）。」")
    narr("下がる点は、ありません。残す部品は、そのまま使うので、上位互換です。設計の条件は、入力の真正性、参加制約、炎の比例性。この3つを、設計に組み込んでいます。")
    S.append("")
    S.append("### 【第4幕】見抜き方のサイン（約40秒）")
    S.append("🎬 学校の教室とSNSの画面が左右に並ぶ。サインの言葉が点滅する。")
    narr("見抜き方のサイン。%s" % p['sign'])
    S.append("📺 合図：「あ、これ今、%sが必要だ！」" % p['short'])
    S.append("🖼️ 共通ブロック＋「教室の1コマ（先生と児童）と、スマホの掲示板画面の2分割。サインの言葉が吹き出しに出る。聖なる記号は描かない。」")
    S.append("")
    S.append("### 【第5幕】実践！詰みルートを回避する2つのカウンターフレーズ（約40秒）")
    narr("パターンA、実生活編。場面は、%s言い返す一言は、『%s』" % (p['cA'][0], p['cA'][1]))
    S.append("📺 🟢パターンA【学校・家庭】「%s」" % p['cA'][1])
    narr("パターンB、ネット・SNS編。場面は、%s一撃で終わらせる一言は、『%s』" % (p['cB'][0], p['cB'][1]))
    S.append("📺 🔵パターンB【ネット・SNS】「%s」" % p['cB'][1])
    S.append("🖼️ 共通ブロック＋「パターンA：子どもと大人の対面。パターンB：掲示板風のコメント欄に1行の返信。どちらも文字が大きく読める。」")
    S.append("")
    S.append("### 【第6幕】まとめと次回（約20秒）")
    narr("復習です。今日の武器は『%s』、つまり『%s』。サインと、AとBの2つのフレーズで、詰みルートは避けられます。全採点データと図解は、サイトとリポジトリにまとまっています。" % (st['term'], p['trans']))
    nt = ntxt(n)
    narr("これは気持ちじゃなく、仕組みの結果です。" + nt[:-1] + "。")
    S.append("📺 次回予告：" + nt + "／採点データはサイトとリポジトリ")
    S.append("🖼️ 共通ブロック＋「設計Dが手を振る。下に次回予告の帯。」")
    ch = spoken_len(sp)
    S.append(""); S.append("想定尺：読み上げ約%d字 ÷ 6字/秒 ＝ 約%d分%02d秒。" % (ch, int(ch/6//60), int(ch/6 % 60)))
    out = "\n".join(L+S) + "\n"
    out = out.replace("__DUR__", "約%d分%02d秒（読み上げ約%d字）" % (int(ch/6//60), int(ch/6 % 60), ch))
    return out, ch, (mb, ma), k

# ---------------- 120.5 ----------------
def cum_table():
    """109 から順に載せたときの、旧9システム平均（第1部108回）。"""
    cl = set(); rows = []; eps = sorted(EPS)
    for m in ORDER:
        cl |= set(P[m]['closes'])
        tot = sum(sum(2 if (j+1) in cl else digits(e, i)[j] for j in range(5)) for e in eps for i in range(9))/(9*len(eps))
        rows.append((m, sorted(cl), tot))
    return rows

def build_summary():
    ov = overall(); best = max(range(9), key=lambda i: ov[i]); oavg = sum(ov)/9
    eps = sorted(EPS)
    ax_old = [sum(digits(e, i)[j] for e in eps for i in range(9))/(9*len(eps)) for j in range(5)]
    cov = [[m for m in ORDER[:-1] if (j+1) in P[m]['closes']] for j in range(5)]
    mincov = min(len(c) for c in cov)
    cum = cum_table()
    first10 = next(m for m, c, t in cum if len(c) == 5)
    stub = open(os.path.join(HERE, 'data_p2', 'ep120_5_stub.md'), encoding='utf-8').read().split('\n')
    # 元の第1〜3節（表・構造比較・総括）を、そのまま使う
    i2 = next(i for i, l in enumerate(stub) if l.startswith('## 2.'))
    i1 = next(i for i, l in enumerate(stub) if l.startswith('## 1.'))
    L = [stub[0], "", "## 0. 動画メタ",
         "- 想定尺：__DUR__（3〜4分の総集編）",
         "- 進行：未来の声＝設計D（本体は109で登場済み。順位には混ぜない）",
         "- 共通仕様：`design/script_common.md`", ""]
    L += stub[i1:]
    while L[-1] == "": L.pop()
    L.append("")
    L.append("## 4. 旧世界108回の平均点（第1部の全採点から再計算）")
    L.append("")
    L.append("| No. | システム | 平均点 (/10) | ①発生 | ②回復 | ③やり得 | ④穴・更新 | ⑤再現性 |"); L.append("| :-: | :--- | :-: | :-: | :-: | :-: | :-: | :-: |")
    for i in range(9):
        L.append("| %d | %s | %.1f | %s |" % (i+1, SYS[i][1], ov[i], " | ".join("%.2f" % (sum(digits(e, i)[j] for e in eps)/len(eps)) for j in range(5))))
    L.append("| 平均 | 旧9システム | **%.1f** | %s |" % (oavg, " | ".join("%.2f" % x for x in ax_old)))
    L.append("")
    L.append("## 5. 12本の積み上げ（109から順に載せたときの旧9システム平均）")
    L.append("")
    L.append("閉じる軸の対応：" + "、".join("%d＝%s" % (m, axs(P[m]['closes'])) for m in ORDER[:-1]) + "。120は、これらを一つの仕様に統合する。")
    L.append("")
    L.append("| 載せたプロトコル | 閉じた軸（累計） | 旧9システム平均 (/10) |"); L.append("| :-: | :-: | :-: |")
    L.append("| なし（第1部のまま） | なし | %.1f |" % oavg)
    for m, c, t in cum[:-1]: L.append("| %d まで | %s | %.1f |" % (m, axs(c), t))
    L.append("| 120 統合仕様 | ①②③④⑤ | 10.0 |")
    L.append("")
    L.append("- 5つの軸がすべて2になるのは、%d まで載せた時点。残りは、同じ軸を別の手で重ねて閉じるための冗長性。" % first10)
    L.append("- 各軸を閉じるプロトコルの数：" + "、".join("%s＝%d本（%s）" % (AXNAME[j], len(cov[j]), "・".join(map(str, cov[j]))) for j in range(5)))
    L.append("- どの1本が外れても、どの軸も残りで閉じる（最少の軸でも%d本）。%s" % (mincov, "どの2本が外れても、閉じた軸が残る。" if mincov >= 3 else ""))
    L.append("- 設計の条件：入力の真正性（複数の独立ソースで照合）、参加制約（残るほうが得）、炎の比例性（誤検知の被害に上限、回復経路）。この3つが設計に組み込まれているので、閉じた軸は2点で保たれる。")
    L.append("")
    L.append("## 6. 旧システムとの温故知新（上位互換の総括）")
    L.append("")
    L.append("| 出自 | Dが残す（上位互換として取り込む） | Dが捨てる |"); L.append("| :--- | :--- | :--- |")
    L.append("| A 規律（岩）：ハンムラビ法典・近代刑法 | 成文化された明確なルール、予見可能性、罪刑の比例性、同害報復の上限 | 事後対応だけで動くこと、抜け穴、人間の裁量による揺れ |")
    L.append("| B 祈り（草）：仏教・神道・キリスト教 | 回復経路としての赦し、共助（最低保証）、悔い改め（自己申告の減免） | 無条件の赦し、無抵抗、来世や禊による精算 |")
    L.append("| C 結束（虫＋岩）：イスラム教・ヒンドゥー教・儒教 | 結束と秩序維持、上位者の責任、戒律の予見可能性、入口管理、経験の価値（長期の貢献ログ） | ロックイン、身分固定、年功による絶対服従、上位者の裁量 |")
    L.append("| 現代リベラル（理想） | 対話と申告の窓口（意思決定の入力） | 無条件協力の前提、境界線の消去、他責 |")
    L.append("")
    L.append("各プロトコルの、9システム別の残す・捨てるは、各回（109〜120）の 3-c の表。")
    L.append("")
    # ---- script
    S = []; sp = []
    def V(x): S.append(x); sp.append(x)
    def q(t): return t.replace("「", "『").replace("」", "』")
    def narr(t): V("🎙️ 未来の声：「%s」" % q(t))
    S.append("## 7. 動画台本（フル）"); S.append("")
    preface.add(S, V, full=True)
    S.append("### 【第1幕】基幹を振り返る（約30秒）")
    S.append("🎬 設計Dが中央。左に第1部の欠陥12個の札、右に12本のプロトコルの札。線で1対1につながる。")
    narr("第2部、基幹の総集編です。第1部の108回で見つかった欠陥は、12個。それに、12本のプロトコルを、1対1で当てました。")
    narr("旧世界の108回で、9システムの平均は、%.1f点。最高でも、%sの%.1f点でした。" % (oavg, SYS[best][1], ov[best]))
    S.append("📺 旧9システム平均 %.1f点／最高 %s %.1f点／D 参考 10点" % (oavg, SYS[best][1], ov[best]))
    S.append("🖼️ 共通ブロック＋「左に欠陥F01〜F12の札、右にプロトコル109〜120の札。12本の線がつながる。中央に設計D。」")
    S.append("")
    S.append("### 【第2幕】12本を、ひと言ずつ（約90秒）")
    S.append("🎬 12枚のカードが順番にめくられる。")
    for m in ORDER:
        narr("%d、%s。%sを直します。%s。" % (m, P[m]['short'], fid(m), P[m]['oneline']))
        S.append("📺 %d %s｜%s｜閉じる軸 %s" % (m, P[m]['short'], fid(m), axs(P[m]['closes'])))
    S.append("🖼️ 共通ブロック＋「12枚のカードが2列に並ぶ。各カードに番号と短い名前。設計Dがカードを指す。」")
    S.append("")
    S.append("### 【第3幕】積み上げ：5つの軸を閉じる（約50秒）")
    S.append("🎬 5本の柱が立ち、プロトコルのカードが載るたびに、柱の色が青紫に変わる。")
    narr("109から順に載せると、旧9システムの平均は、%.1f点から上がります。5つの軸がすべて閉じるのは、%dまで載せた時点で、%.1f点。" % (oavg, first10, 10.0))
    narr("残りの本数は、冗長性です。各軸は、%s本以上のプロトコルで、重ねて閉じます。どの1本が外れても、軸は閉じたままです。" % mincov + ("どの2本が外れても、閉じた軸が残ります。" if mincov >= 3 else ""))
    S.append("📺 積み上げ：" + "／".join("%d＝%.1f" % (m, t) for m, c, t in cum[:-1]) + "／120＝10.0")
    S.append("📺 軸ごとの本数：" + "／".join("%s %d本" % (AXN[j], len(cov[j])) for j in range(5)))
    S.append("🖼️ 共通ブロック＋「5本の柱（①〜⑤）と、積み上がるカード。柱は下から青紫に染まる。」")
    S.append("")
    S.append("### 【第4幕】3つの層と、3つの動作（約50秒）")
    S.append("🎬 三層の台。上段に目的、中段にAI、下段に全員の監査。中央に、割れた鍋。")
    narr("運営は、3つの層です。人間が目的を決めます。AIが、検知・計算・執行・記録を、裁量なしで行います。全員が、改ざん不能のログを監査します。AI自身も、同じルールの対象です。")
    narr("鍋を割る動作は、3つ。鍋を開ける。共食いを不利にする。勝ち残りに、毒を持たせない。")
    narr("設計に組み込む条件は、3つ。入力の真正性。参加制約。炎の比例性です。")
    S.append("📺 三層：目的＝人間／執行＝AI（裁量ゼロ）／監査＝全員　三つの動作：鍋を開ける・共食いを不利にする・勝ち残りに毒を持たせない")
    S.append("🖼️ 共通ブロック＋「三層の台と、割れた鍋。9人のキャラが輪になって見上げる。」")
    S.append("")
    S.append("### 【第5幕】温故知新：旧システムの上位互換（約40秒）")
    S.append("🎬 9人が一列に並ぶ。設計Dが、部品を受け取り、箱に捨てる部品を入れる。")
    narr("Dは、旧システムの良い部品を残します。規律からは、成文と予見可能性、比例の上限。祈りからは、回復経路としての赦しと、共助。結束からは、秩序と、入口管理、長期の貢献ログ。リベラルからは、対話の窓口です。")
    narr("外すのは、事後だけの対応、抜け穴、裁量、無条件の赦し、身分の固定、他責です。だから、上位互換です。")
    S.append("📺 残す：成文・予見可能性・比例／回復経路・共助／秩序・入口管理・貢献ログ／対話の窓口　外す：事後のみ・抜け穴・裁量・無条件・固定・他責")
    S.append("🖼️ 共通ブロック＋「9人が一列。設計Dが部品を受け取り、捨てる部品は脇の箱へ。」")
    S.append("")
    S.append("### 【第6幕】次は拡張プロトコル（約20秒）")
    narr("基幹の12本で、塞がらない個別の穴は、第121回以降の拡張プロトコルが、1穴1本で引き受けます。被害者を生まない柱と、泣き寝入りさせない柱です。")
    first = psv_first()
    narr("これは気持ちじゃなく、仕組みの結果です。次回は第121回『%s』。" % first)
    S.append("📺 次回予告：次回は第121回『%s』。／採点データはサイトとリポジトリ" % first)
    S.append("🖼️ 共通ブロック＋「設計Dが手を振る。下に次回予告の帯。」")
    ch = spoken_len(sp)
    S.append(""); S.append("想定尺：読み上げ約%d字 ÷ 6字/秒 ＝ 約%d分%02d秒。" % (ch, int(ch/6//60), int(ch/6 % 60)))
    out = "\n".join(L+S) + "\n"
    out = out.replace("__DUR__", "約%d分%02d秒（読み上げ約%d字）" % (int(ch/6//60), int(ch/6 % 60), ch))
    return out, ch
