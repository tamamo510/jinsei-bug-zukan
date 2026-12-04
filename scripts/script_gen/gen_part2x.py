# -*- coding: utf-8 -*-
"""第2部 拡張（121〜）と、バッチ総集編（144.5〜）の生成器。gen_part2.py の変種で、穴・仕組み・拡張する基幹・タイプ相性・理論名は
scripts/data/part2_expansion.psv から読む（1行＝1本）。psv に無い文章（定義・デモ・サイン・カウンターフレーズなど）は data_p2/x_*.py の X[n]。
出力: episodes/part2/epNNN.md、episodes/summary/ep144_5_summary.md（run_part2x.py が呼ぶ）。
前→後の数字は、デモの数字（基幹だけのとき→拡張を載せたとき）。第1部の点数は使わない。
新しい行を psv に足したら、data_p2/x_*.py に同じ番号の X[n] を足す（無い番号は、生成をスキップして知らせる）。
"""
import sys, re, glob, os
import preface
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import gen_part2 as g
from gen import SYS, NICK, spoken_len, REPO
EPS, P = g.EPS, g.P
PSV = os.path.join(REPO, 'scripts', 'data', 'part2_expansion.psv')
START, BATCH = 121, 24
X = {}
for f in sorted(glob.glob(os.path.join(HERE, 'data_p2', 'x_*.py'))):
    ns = {}; exec(open(f, encoding='utf-8').read(), ns); X.update(ns['X'])
PILLAR = {'P': "柱P：被害者を生まない（予防）", 'R': "柱R：生まれても泣き寝入り・損をさせない（救済）"}
PSHORT = {'P': "柱P。被害者を生みません。", 'R': "柱R。生まれても、泣き寝入りさせません。"}

def load():
    R = {}
    for l in open(PSV, encoding='utf-8'):
        l = l.rstrip('\n')
        if not l.strip() or l.startswith('#'): continue
        f = l.split('|')
        if len(f) < 8: continue
        n = int(f[0])
        R[n] = dict(n=n, pillar=f[1], title=f[2], theory=f[3], hole=f[4], mech=f[5], ext=f[6], types=f[7])
    return R
ROWS = load()

def batch(n): return (n-START)//BATCH
def bspan(b): return START+b*BATCH, START+b*BATCH+BATCH-1
def trans(n): return ROWS[n]['title'].split('：', 1)[-1]
def spoken_title(n): return ROWS[n]['title'].replace('：', '。')
def refs(n):
    out = []
    for part in ROWS[n]['ext'].split('、'):
        m = re.match(r'\s*(\d+)\s+(.*)', part)
        if m: out.append((int(m.group(1)), m.group(2).strip()))
    return out

def rescue(n):
    base = [r for r, _ in refs(n) if 109 <= r <= 120]
    if not base: return []
    s = [set(g.cited(b)) for b in base]
    both = sorted(set.intersection(*s))
    return both if len(both) >= 4 else sorted(s[0])

def end(t): return t if t.endswith("。") else t + "。"
def ttl(e): return EPS[e]['trans'].replace("「", "").replace("」", "")

def pick(eps, k):
    by = {}
    for e in eps: by.setdefault((e-1)//18+1, []).append(e)
    p = [v[0] for c, v in sorted(by.items())]
    if len(p) > k: p = [p[round(i*(len(p)-1)/(k-1))] for i in range(k)]
    return p

def ntxt(n):
    b = batch(n); s, e = bspan(b)
    if n == e: return "次回は第%d.5回、第%d章の総集編。%d本を、まとめて振り返ります。" % (e, 8+b, BATCH)
    if ROWS[n+1]['pillar'] != ROWS[n]['pillar']: return "次回から柱R。第%d回『%s』。" % (n+1, ROWS[n+1]['title'])
    return "次回は第%d回『%s』。" % (n+1, ROWS[n+1]['title'])

def build(n):
    r = ROWS[n]; x = X[n]; d = x['demo']; N = str(n)
    b = batch(n); s0, e0 = bspan(b)
    eps = rescue(n); k = len(eps); fs = pick(eps, 3)
    rf = refs(n); rtxt = "、".join("%d『%s』" % (a, c) for a, c in rf)
    L = []
    L.append("# 【拡張プロトコル %d】%s" % (n, r['title'])); L.append("")
    L.append("- **所属：** 第%d章（%d〜%d）／%s" % (8+b, s0, e0, PILLAR[r['pillar']]))
    L.append("- **拡張する基幹プロトコル：** " + r['ext']); L.append("")
    L.append("## 0. 動画メタ")
    L.append("- 想定尺：__DUR__（3〜5分）")
    L.append("- 今回のタイプ：鋼＋ドラゴン（%s）" % r['types'])
    L.append("- 使うキャラ：設計Dと、その回で出る旧システムの役。進行は設計D（未来の声）。第2幕の主役：%s" % "と".join(d['who']))
    L.append("- 共通仕様：`design/script_common.md`（色・記法・画像プロンプト共通ブロック）")
    L.append("- サムネ案：大きな題字『%s』。左に設計D、右に旧システムの役。背景に被害者の動線の矢印と、青紫の回路光。" % trans(n))
    L.append("")
    L.append("## 1. 埋める穴（現在の欠陥）")
    L.append("- " + r['hole'])
    if eps: L.append("- この穴が見えた第1部の回（%d回）：%s（基幹の %s を引いた回）" % (k, "、".join("%03d" % e for e in eps), "・".join(str(a) for a, _ in rf if 109 <= a <= 120)))
    L.append("")
    L.append("## 2. 応用する理論")
    L.append("- 理論：" + r['theory'])
    L.append("- 定義（客観的事実）：" + x['defn'])
    L.append("")
    L.append("## 3. 仕組み")
    L.append("- " + r['mech'])
    L.append("- **タイプ相性の根拠：** " + r['types'])
    L.append("- **被害者の動線：** 被害（または芽）→ 検知 → 防止／補償 → 求償・回収 → 記録")
    L.append("- **運営の分担：** 人間が目的を決め、AI（鋼）が検知・計算・執行・記録を行い、全ログ公開と複数AIの相互検証で監査する。")
    L.append("- **旧システムの上位互換（温故知新）：** 残す＝%s。外す＝%s。" % x['keep'])
    L.append("")
    L.append("### 3-a. デモの数字（基幹だけ → 拡張あり）")
    L.append("")
    L.append("| 項目 | 基幹だけ | 拡張あり |"); L.append("| :--- | :-: | :-: |")
    for a, bb, c in x['ba']: L.append("| %s | %s | %s |" % (a, bb, c))
    L.append("")
    if eps:
        L.append("### 3-b. この穴が見えた第1部の回（代表）")
        L.append("")
        L.append("| 回 | 第1部の翻訳タイトル | Dを置いたときの帰結（第1部の参考行） |"); L.append("| :-: | :--- | :--- |")
        for e in pick(eps, 6): L.append("| %03d | %s | %s |" % (e, EPS[e]['trans'], EPS[e]['d'][1]))
        L.append("")
    L.append("## 4. 設計制約")
    L.append("- 入力の真正性：" + x['inp'])
    L.append("- 参加制約：参加し続けるほうが得になる設計（111）の上に置く。この拡張も、残るほうが得になる。")
    L.append("- 炎の比例性：" + x['prop'] + "思想や言い訳を焼くのは建前の部分だけで、人の生活は焼かない。")
    L.append("- 運営も同じルールの対象（誤りは運営が補償する）")
    L.append("")
    L.append("## 5. 見抜き方と2つのカウンターフレーズ")
    L.append("- 見抜き方（日常の例）：" + x['sign'])
    L.append("- カウンターフレーズ①：" + x['cA'][0] + "「" + x['cA'][1] + "」")
    L.append("- カウンターフレーズ②：" + x['cB'][0] + "「" + x['cB'][1] + "」")
    L.append("")
    L.append("## 6. 起票元（この穴を見つけた事例）")
    if eps:
        L.append("- 第1部の " + "、".join("第%d回『%s』" % (e, EPS[e]['trans']) for e in fs) + " ほか、基幹 %s を使うとした%d回。" % ("・".join(str(a) for a, _ in rf if 109 <= a <= 120), k))
    else:
        L.append("- 拡張同士の組み合わせ（%s）から見つかった穴。" % rtxt)
    L.append("- 起票の3条件（設計書 6-3）：(a) 被害者が生まれる、または泣き寝入り・損をする経路がある：「%s」。(b) 既存プロトコルの仕組みだけでは塞がらない：基幹には『%s』の動作がない。(c) 誰が・どこで・どう塞ぐかを書ける：%s" % (r['hole'], x['short'], r['mech']))
    L.append("")
    # ---- script
    S = []; sp = []
    def V(t): S.append(t); sp.append(t)
    def q(t): return t.replace("「", "『").replace("」", "』")
    def say(spk, emo, txt):
        s = NICK[spk]; V("%s %s 🗨️%s「%s」" % (s[5], s[2], emo, q(txt)))
    def narr(t): V("🎙️ 未来の声：「%s」" % q(t))
    S.append("## 7. 動画台本（フル）"); S.append("")
    preface.add(S, V)
    S.append("### 【第1幕】攻略アイテムの獲得（約30秒）")
    S.append("🎬 暗転から、設計Dが青紫の回路光とともに現れる。背景に題字。")
    narr("先人の失敗データから学ぶ人生攻略。第2部の拡張、第%d回。今日の武器は『%s』。意味は『%s』です。" % (n, r['theory'], trans(n)))
    S.append("📺 題字：「第%d回　%s」（正式用語は小さく、翻訳タイトルを大きく）" % (n, trans(n)))
    narr(PSHORT[r['pillar']] + "埋める穴は、" + end(r['hole']))
    narr(x['kid'])
    S.append("🖼️ 共通ブロック＋「題字カード。設計Dが中央、背後に青紫の回路光。下に『%s』の大きな文字。」" % trans(n))
    S.append("")
    S.append("### 【第2幕】仕組みの証明（約60秒）")
    S.append("🎬 " + d['scene'])
    narr("HPとコインの足し算引き算で、仕組みを確かめます。主役は、%sです。" % "と".join(d['who']))
    for st in d['steps']:
        if st[0] == 'L': say(st[1], st[2], st[3])
        else: narr(st[0]); S.append("📺 " + st[1])
    narr(d['conc'])
    roles = [NICK[w][3] if w in NICK and w != '設計' else '設計' for w in d['who']]
    S.append("🖼️ 共通ブロック＋「%s 設計D（鋼の装甲球体の頭、蛍光の回路）と、%s。」" % (d['scene'], "と".join(NICK[w][3] for w in d['who'] if w != '設計') or "旧システムの役"))
    S.append("")
    S.append("### 【第3幕】基幹の拡張と温故知新（約90秒）")
    S.append("🎬 基幹プロトコルの札から、1本の線が伸びて、今日の拡張の札につながる。")
    narr("拡張する基幹は、%s。" % rtxt)
    narr("仕組みは、%s" % end(r['mech']))
    narr("設計の条件です。入力の真正性。%s炎の比例性。%s運営も、同じルールの対象です。" % (x['inp'], x['prop']))
    narr("被害者の動線は、被害の芽、検知、防止か補償、求償か回収、記録の順です。運営は、人間が目的を決め、AIが裁量なしで執行し、全員が改ざん不能のログを監査します。")
    S.append("📺 設計条件：入力の真正性（複数の独立ソース）／参加制約（残るほうが得）／炎の比例性（被害に上限・回復経路）／運営も同じルール")
    S.append("📺 被害者の動線：被害（または芽）→ 検知 → 防止／補償 → 求償・回収 → 記録")
    if eps:
        narr("第1部で、この穴が見えた回は、%d回。たとえば、%s。" % (k, "、".join("第%d回『%s』" % (e, ttl(e)) for e in fs[:3])))
        S.append("📺 この穴が見えた回：" + "・".join("%03d" % e for e in fs) + "ほか%d回" % k)
    narr("温故知新です。残すのは、%s。外すのは、%s。上位互換です。" % x['keep'])
    S.append("📺 残す：%s／外す：%s" % x['keep'])
    S.append("🖼️ 共通ブロック＋「基幹の札から線が伸びて、拡張の札につながる。横に、残す部品の箱と、外す部品の箱。設計Dが部品を仕分ける。」")
    S.append("")
    S.append("### 【第4幕】見抜き方のサイン（約40秒）")
    S.append("🎬 学校の教室とSNSの画面が左右に並ぶ。サインの言葉が点滅する。")
    narr("見抜き方のサイン。" + x['sign'])
    S.append("📺 合図：「あ、これ今、%sが必要だ！」" % x['short'])
    S.append("🖼️ 共通ブロック＋「教室の1コマ（先生と児童）と、スマホの掲示板画面の2分割。サインの言葉が吹き出しに出る。聖なる記号は描かない。」")
    S.append("")
    S.append("### 【第5幕】実践！詰みルートを回避する2つのカウンターフレーズ（約40秒）")
    narr("パターンA、実生活編。場面は、%s言い返す一言は、『%s』" % (x['cA'][0], x['cA'][1]))
    S.append("📺 🟢パターンA【学校・家庭】「%s」" % x['cA'][1])
    narr("パターンB、ネット・SNS編。場面は、%s一撃で終わらせる一言は、『%s』" % (x['cB'][0], x['cB'][1]))
    S.append("📺 🔵パターンB【ネット・SNS】「%s」" % x['cB'][1])
    S.append("🖼️ 共通ブロック＋「パターンA：子どもと大人の対面。パターンB：掲示板風のコメント欄に1行の返信。どちらも文字が大きく読める。」")
    S.append("")
    S.append("### 【第6幕】まとめと次回（約20秒）")
    narr("復習です。今日の武器は『%s』、つまり『%s』。サインと、AとBの2つのフレーズで、詰みルートは避けられます。" % (r['theory'], trans(n)))
    nt = ntxt(n)
    narr("これは気持ちじゃなく、仕組みの結果です。" + nt)
    S.append("📺 次回予告：" + nt + "／採点データはサイトとリポジトリ")
    S.append("🖼️ 共通ブロック＋「設計Dが手を振る。下に次回予告の帯。」")
    ch = spoken_len(sp)
    S.append(""); S.append("想定尺：読み上げ約%d字 ÷ 6字/秒 ＝ 約%d分%02d秒。" % (ch, int(ch/6//60), int(ch/6 % 60)))
    out = "\n".join(L+S) + "\n"
    out = out.replace("__DUR__", "約%d分%02d秒（読み上げ約%d字）" % (int(ch/6//60), int(ch/6 % 60), ch))
    return out, ch, k

def build_summary(b=0):
    s0, e0 = bspan(b); ids = [n for n in range(s0, e0+1) if n in ROWS]
    ch8 = 8+b
    L = ["# 【%d.5】第%d章 総集編（%d〜%d）：拡張プロトコル一覧（柱P：被害者を生まない／柱R：生まれても泣き寝入り・損をさせない）" % (e0, ch8, s0, e0), "",
         "基幹12本（109〜120）を拡張し、個別の穴を1穴1本で塞ぐバッチである。補償は施しではなく、費用が加害者と外部性課金に戻る構造であり、捕食は割に合わなくなる。", "",
         "## 0. 動画メタ", "- 想定尺：__DUR__（3〜4分の総集編）", "- 進行：設計D（未来の声）", "- 共通仕様：`design/script_common.md`", "",
         "## 1. 拡張プロトコル一覧", "",
         "| No. | 柱 | タイトル | 埋める穴（現在の欠陥） | 拡張する基幹プロトコル | タイプ相性の根拠 |", "| :-: | :-: | :--- | :--- | :--- | :--- |"]
    for n in ids:
        r = ROWS[n]; L.append("| %d | %s | %s | %s | %s | %s |" % (n, r['pillar'], r['title'], r['hole'], r['ext'], r['types']))
    pc = {p: sum(1 for n in ids if ROWS[n]['pillar'] == p) for p in 'PR'}
    L += ["", "## 2. 柱ごとの本数", "- 柱P（被害者を生まない）：%d本" % pc['P'], "- 柱R（生まれても泣き寝入り・損をさせない）：%d本" % pc['R'], ""]
    cnt = {}
    for n in ids:
        for a, nm in refs(n): cnt.setdefault(a, [nm, []])[1].append(n)
    L += ["## 3. 拡張が引くプロトコル（基幹109〜120と、先に出た拡張が、何本の拡張に使われたか）", "", "| 引かれる番号 | プロトコル名 | 本数 | 拡張する回 |", "| :-: | :--- | :-: | :--- |"]
    for a in sorted(cnt): L.append("| %d | %s | %d | %s |" % (a, cnt[a][0], len(cnt[a][1]), "・".join(map(str, cnt[a][1]))))
    L += ["", "## 4. デモの数字（基幹だけ → 拡張あり）", "", "| No. | 柱 | 項目 | 基幹だけ | 拡張あり |", "| :-: | :-: | :--- | :-: | :-: |"]
    for n in ids:
        for a, bb, c in X[n]['ba']: L.append("| %d | %s | %s | %s | %s |" % (n, ROWS[n]['pillar'], a, bb, c))
    L += ["", "## 5. 次バッチへの引き継ぎ（新しく見つかった穴：起票ルールの3条件を満たしたものを、scripts/data/part2_expansion.psv に1行ずつ追加する）",
          "- 起票の3条件：(a) 被害者が生まれる、または泣き寝入り・損をする経路がある。(b) 既存プロトコルの仕組みだけでは塞がらない。(c) 誰が・どこで・どう塞ぐかを書ける。",
          "- 手順：柱（P／R）を決める → 拡張する基幹プロトコルを特定する → タイプ相性の根拠を書く → psv に1行を足す → `data_p2/x_*.py` に同じ番号の `X[n]` を足す → `run_part2x.py` を実行する。",
          "- 第%d章のバッチで新しく起票した穴：なし（24本すべてが、基幹の1つ以上を拡張して塞がる）。144の動作（被害の集計）が、次バッチ以降の起票を受け持つ。" % ch8, ""]
    # ---- script
    S = []; sp = []
    def V(t): S.append(t); sp.append(t)
    def q(t): return t.replace("「", "『").replace("」", "』")
    def narr(t): V("🎙️ 未来の声：「%s」" % q(t))
    S.append("## 6. 動画台本（フル）"); S.append("")
    preface.add(S, V, full=True)
    S.append("### 【第1幕】拡張バッチを振り返る（約30秒）")
    S.append("🎬 設計Dが中央。左に柱P、右に柱Rの12枚ずつのカード。上に基幹12本の札。")
    narr("第%d章、拡張プロトコルの総集編です。基幹12本で、旧世界の欠陥は閉じました。残る個別の穴を、1穴1本で塞いだのが、第%dから第%dの、%d本です。" % (ch8, s0, e0, len(ids)))
    narr("柱Pは、被害者を生まない。柱Rは、生まれても、泣き寝入りさせない。それぞれ%d本です。補償は施しではなく、費用は、加害者と外部性課金に戻ります。" % pc['P'])
    S.append("📺 柱P %d本／柱R %d本／補償＝施しではなく、費用は加害者へ" % (pc['P'], pc['R']))
    S.append("🖼️ 共通ブロック＋「左に柱Pの12枚、右に柱Rの12枚のカード。上に基幹12本の札。設計Dが中央に立つ。」")
    S.append("")
    for pl, ttl, sec in (('P', "柱P：被害者を生まない", "第2幕"), ('R', "柱R：生まれても泣き寝入りさせない", "第3幕")):
        S.append("### 【%s】%s（約70秒）" % (sec, ttl))
        S.append("🎬 12枚のカードが、順番にめくられる。")
        for n in ids:
            if ROWS[n]['pillar'] != pl: continue
            a, bb, c = X[n]['ba'][0]
            narr("%d、%s。%sは、%sから、%s。" % (n, X[n]['short'], a, bb, c))
            S.append("📺 %d %s｜%s %s→%s｜基幹 %s" % (n, X[n]['short'], a, bb, c, "・".join(str(x_) for x_, _ in refs(n))))
        S.append("🖼️ 共通ブロック＋「12枚のカードが2列に並ぶ。各カードに番号と短い名前。設計Dがカードを指す。」")
        S.append("")
    top = sorted([a for a in cnt if a <= 120], key=lambda a: -len(cnt[a][1]))[:2]
    S.append("### 【第4幕】基幹との対応（約30秒）")
    S.append("🎬 基幹12本の札から、拡張の札へ、線が伸びる。線が集まる札が光る。")
    narr("どの拡張も、基幹の1つ以上を引きます。いちばん多く引かれたのは、%d『%s』の%d本。次が、%d『%s』の%d本です。" % (top[0], cnt[top[0]][0], len(cnt[top[0]][1]), top[1], cnt[top[1]][0], len(cnt[top[1]][1])))
    narr("柱Pが漏らした被害は、柱Rが拾います。柱Rで集まった被害の記録は、柱Pの新しい封鎖になります。")
    S.append("📺 引かれた本数（基幹）：" + "／".join("%d＝%d本" % (a, len(cnt[a][1])) for a in sorted(cnt) if a <= 120))
    S.append("🖼️ 共通ブロック＋「基幹12本の札と、24本の拡張の札を結ぶ線。線が集まる札が青紫に光る。」")
    S.append("")
    S.append("### 【第5幕】起票ルール（約30秒）")
    S.append("🎬 144の札から、新しい札が1枚ずつ生まれる。")
    narr("新しい穴は、3つの条件で、新しいエピソードになります。被害者が生まれる、または泣き寝入りする経路がある。既存の仕組みでは塞がらない。誰が、どこで、どう塞ぐかを書ける。")
    narr("第144回の、被害の集計と穴の発見が、この起票を受け持ちます。被害の記録から、次のルールが、自動で生まれます。")
    S.append("📺 起票の3条件：(a)被害者が生まれる経路 (b)既存では塞がらない (c)誰が・どこで・どう塞ぐか書ける")
    S.append("🖼️ 共通ブロック＋「144の札から、新しい札が1枚ずつ生まれて並ぶ。設計Dが札を受け取る。」")
    S.append("")
    S.append("### 【第6幕】次のバッチへ（約20秒）")
    narr("次のバッチは、第%d章、第%dから。新しい穴が見つかるたびに、1穴1本で足していきます。これは気持ちじゃなく、仕組みの結果です。" % (ch8+1, e0+1))
    S.append("📺 次回予告：第%d章（%d〜）／1穴1本、上限なし／採点データはサイトとリポジトリ" % (ch8+1, e0+1))
    S.append("🖼️ 共通ブロック＋「設計Dが手を振る。下に次回予告の帯。」")
    ch = spoken_len(sp)
    S.append(""); S.append("想定尺：読み上げ約%d字 ÷ 6字/秒 ＝ 約%d分%02d秒。" % (ch, int(ch/6//60), int(ch/6 % 60)))
    out = "\n".join(L+S) + "\n"
    out = out.replace("__DUR__", "約%d分%02d秒（読み上げ約%d字）" % (int(ch/6//60), int(ch/6 % 60), ch))
    return out, ch
