# -*- coding: utf-8 -*-
"""歴史シリーズ（出題編 H01〜H10、解答編 HR01〜HR10）の台本生成器。
年代・出来事名・主役・穴・核のプロトコル・一句は scripts/data/history_events.psv と history_revisions.psv から読む（1行＝1本）。
psv に無い文章は data_hist/h_data.py（出題編）、data_hist/hr_data.py（解答編）に書く。役（構造の擬人化）は data_hist/roles.py。
出力：episodes/history/hNN.md、hrNN.md（run_history.py が呼ぶ）。点数は hr_data の before と steps から計算する（手で書かない）。
"""
import sys, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'data_hist'))
import gen_part2 as g
import gen_part2x as x
from gen import spoken_len, REPO
from roles import ROLES
import h_data, hr_data
H, HR = h_data.H, hr_data.HR
EVP = os.path.join(REPO, 'scripts', 'data', 'history_events.psv')
REVP = os.path.join(REPO, 'scripts', 'data', 'history_revisions.psv')
PN = {109:"逆算設計",110:"得になる遵守",111:"出ていくより残る方が得",112:"本音申告",113:"損害は本人が払う",114:"更新できるルール",
      115:"抜け穴の先回り封鎖",116:"裁量ゼロの自動執行",117:"入口と兆候の管理",118:"貢献度配分",119:"誤作動に強い設計",120:"鍋割り統合仕様"}
AXN = ["①被害の発生", "②被害後の回復", "③やり得の有無", "④抜け穴と更新", "⑤再現性"]
FNAME = {"F03":"失うものがない相手に、罰も赦しも効かない","F04":"情報を持つ側と持たない側の差","F05":"他責・ただ乗り","F06":"ロックイン・更新不能・身分固定",
         "F07":"法の抜け穴が計算で突かれる","F08":"裁量・温情・手続きの重さで、執行が遅れる","F09":"実害が出るまで動けない事後罰と、結束の侵入",
         "F10":"年功・身分で不透明に配分される","F11":"誤解・誤作動で、連鎖して崩れる","F12":"蠱毒の鍋（悪を悪で相殺する構造）"}
EMO = {'😠','😢','😆','😮','😰','🤔','😎','😳','☺️'}

def pname(n): return PN[n] if n in PN else x.ROWS[n]['title'].split('：', 1)[0]
def load(path, nf):
    R = {}
    for l in open(path, encoding='utf-8'):
        l = l.rstrip('\n')
        if not l.strip() or l.startswith('#'): continue
        f = l.split('|')
        if len(f) < nf: continue
        R[f[0].zfill(2)] = f
    return R
EV = {k: dict(k=k, when=f[1], event=f[2], role=f[3], holes=f[4].split(), proto=[int(p) for p in f[5].split()], frame=f[6]) for k, f in load(EVP, 7).items()}
REV = {k: dict(k=k, src=f[1], when=f[2], event=f[3], proto=[int(p) for p in f[4].split()], frame=f[5]) for k, f in load(REVP, 6).items()}

def end(t): return t if t.endswith("。") else t + "。"
def q(t): return t.replace("「", "『").replace("」", "』")
def sp(t): return re.sub(r'（[^）]*）', '', t)
def mult(m): return "等倍" if m == "×1" else m[1:] + "倍"
def mtxt(m): return "等倍" if m == "×1" else ("%s倍" % m[1:])
def tm(chars): s = round(chars / 6); return "約%d分%02d秒（読み上げ約%d字）" % (s // 60, s % 60, chars)
def p1refs(protos, k=2):
    eps = []
    for p in protos:
        eps = g.cited(p) if 109 <= p <= 120 else x.rescue(p)
        if eps: break
    return x.pick(eps, k) if eps else []
def p1txt(eps): return "、".join("第%d回『%s』" % (e, x.ttl(e)) for e in eps)
def key(k): r = ROLES[k]; return "%s %s" % (r[0], k)
def ptxt(p): return "%d『%s』" % (p, pname(p))

class Script:
    def __init__(self): self.S = []; self.sp = []
    def add(self, l, spoken=False):
        self.S.append(l)
        if spoken: self.sp.append(l)
    def narr(self, t): self.add("🎙️ 未来の声：「%s」" % q(end(sp(t))), True)
    def dn(self, t): self.add("🔷 設計 🗨️😎「%s」" % q(end(t)), True)
    def say(self, k, emo, t): self.add("%s 🗨️%s「%s」" % (key(k), emo, q(end(t))), True)
    def on(self, t): self.add("📺 " + t)
    def cam(self, t): self.add("🎬 " + t)
    def img(self, t): self.add("🖼️ 共通ブロック＋「%s」" % t)
    def act(self, t): self.add(""); self.add("### " + t)

def meta_roles(d, hr=False):
    out = []
    for k, emo, line in d['roles']:
        r = ROLES[k]; out.append("- %s **%s**：面「%s」／頭＝%s／%s／%s" % (r[0], r[1], r[2], r[3], r[4], r[5]))
    return out

def sign_blocks(S, d):
    pass

# --------------------------------------------------------------------------- 出題編
def build_h(k):
    ev, d = EV[k], H[k]; hr = REV.get(k)
    refs = p1refs(ev['proto'])
    S = Script()
    nxt = ("H%s『%s』" % (("%02d" % (int(k)+1)), EV["%02d" % (int(k)+1)]['event'])) if ("%02d" % (int(k)+1)) in EV else "解答編 HR01『%s』" % REV['01']['event']
    # --- 台本
    S.act("【第1幕】出来事と一句（約30秒）")
    S.cam("暗転。年表の帯が左から伸びて、「%s」で止まる。" % ev['when'])
    S.narr("歴史の出来事を、9つの仕組みと、設計Dの盤面にかけて、どこで詰んだかを確かめます。出題編です。今日は、%s。%s。" % (ev['event'], ev['when']))
    S.on("題字：「%s」／%s" % (ev['event'], ev['when']))
    S.narr(d['facts'][0])
    S.narr("一言でいうと。%s" % ev['frame'])
    S.img("題字カード。年表の帯と、題字『%s』。主役の役『%s』が右に立つ。" % (ev['event'], "』『".join(k2 for k2, _, _ in d['roles'])))
    S.act("【第2幕】史実と、盤面と、相性（約60秒）")
    S.cam("年表に、史実の項目が1つずつ点灯する。数字は大きく出す。")
    S.narr("史実を、順に見ます。")
    for f in d['facts'][1:]: S.narr(f)
    S.on("数字：%s" % d['num'])
    S.narr("盤面です。" + d['board'])
    for rk, emo, line in d['roles']: S.say(rk, emo, line)
    for a, df, m, mean in d['match']:
        S.narr("%sから、%sへは、%s。%s" % (a, df, mtxt(m), mean))
    S.on("相性：" + "／".join("%s→%s %s" % (a, df, m) for a, df, m, _ in d['match']) + "（×2以上=赤、×0.5以下=青、等倍=灰）")
    S.img("盤面の図。主役の役と場面役が、タイプ色の帯の上に並ぶ。相性の倍率が矢印の横に出る。聖なる記号は描かない。")
    S.act("【第3幕】穴と、被害者（約90秒）")
    S.cam("盤面の上に、被害者のシルエットから伸びる2本の道。1本は『被害が出た経路』、1本は『泣き寝入り・損をした経路』。")
    S.narr("被害者が生まれた経路。" + d['victim'])
    S.narr("泣き寝入り、損をした経路。" + d['cry'])
    for fn, ft in d['holes']: S.narr("対応する穴は、%s。%s。" % (fn, ft))
    S.on("穴：" + "／".join("%s %s" % (fn, ft) for fn, ft in d['holes']))
    if refs: S.narr("第1部で、同じ穴が見えた回は、%s。" % p1txt(refs))
    S.narr("責任は、人物ではなく、制度と、手続きと、ルールの設計にあります。")
    S.img("被害者のシルエットから伸びる2本の道。道の先に、穴の札。")
    S.act("【第4幕】再演の入口と、見抜き方のサイン（約40秒）")
    S.cam("設計Dの声と輪郭が、盤面の上に重なる。再演の本体は解答編。")
    S.narr("再演の入口です。Dがあったら、使う手は、%s。" % "、".join(str(p) for p, _, _ in d['replay']))
    for p, act, ch in d['replay']:
        S.narr("プロトコル%s。%s。%s。" % (ptxt(p), act, ch))
    S.on("再演の手：" + "／".join(ptxt(p) for p, _, _ in d['replay']))
    if hr: S.narr("答えの全部は、解答編のHR%s『%s』で、一手ずつ確かめます。" % (k, hr['event']))
    S.narr("見抜き方のサイン。" + d['sign'])
    S.on("合図：「あ、これ今、%sと同じ形だ！」" % ev['event'])
    S.img("盤面の上に、設計Dの輪郭と青紫の回路光。再演の手の札が3〜4枚並ぶ。")
    S.act("【第5幕】現代に残る同型の穴と、2つのカウンターフレーズ（約40秒）")
    S.narr("現代に残る同型の穴。" + d['modern'])
    S.narr("パターンA、実生活編。場面は、%s。言い返す一言は、『%s』です。" % (d['A'][0], d['A'][1]))
    S.on("🟢パターンA【学校・家庭】「%s」" % d['A'][1])
    S.narr("パターンB、ネット・SNS編。場面は、%s。一撃で終わらせる一言は、『%s』です。" % (d['B'][0], d['B'][1]))
    S.on("🔵パターンB【ネット・SNS】「%s」" % d['B'][1])
    S.img("パターンA：子どもと大人の対面。パターンB：掲示板風のコメント欄に1行の返信。文字は大きく読める。")
    S.act("【第6幕】まとめと次回（約20秒）")
    S.narr("復習です。%s。詰みの形は、%s。サインと、AとBの2つのフレーズで、同じ穴は避けられます。" % (ev['event'], "と、".join("%s %s" % (fn, ft) for fn, ft in d['holes'])))
    S.narr("これは気持ちじゃなく、仕組みの結果です。次回は、%s。" % nxt)
    S.on("次回予告：%s" % nxt)
    S.img("設計Dの声のアイコンが手を振る。下に次回予告の帯。")
    chars = spoken_len(S.sp)
    L = []
    L.append("# 【歴史解説 H%s】%s（%s）" % (k, ev['event'], ev['when']))
    L.append("")
    L.append("- **所属：** 歴史シリーズ 出題編（無印）%s" % ("／解答編：HR%s（`hr%s.md`）" % (k, k) if hr else ""))
    L.append("")
    L.append("## 0. 動画メタ")
    L.append("- 想定尺：%s（3〜5分）" % tm(chars))
    L.append("- 一句のフレーミング：%s" % ev['frame'])
    L.append("- 主役のシステムとタイプ：%s" % ev['role'])
    L.append("- 進行：未来の声（設計D。声と輪郭のみ。再演の入口で輪郭を重ねる。本体は解答編）")
    L.append("- 使うキャラ（構造の擬人化。身体は人、頭は物。人物は出さず、責任は制度・手続き・ルールに置く）：")
    L += ["  " + l for l in meta_roles(d)]
    L.append("- 色分け：A 規律＝茶🟫／B 祈り＝緑🟩／C 結束＝黄緑＋茶🟨／D 設計＝鋼灰＋青紫🔷／HP＝赤❤️／コイン＝金🪙（`design/script_common.md` 第2章）")
    L.append("- 共通仕様：`design/script_common.md`（記法・画像プロンプト共通ブロック）、役の画像：`design/gemini_character_brief.md`、場面役の一覧：`HANDOFF.md`")
    L.append("- サムネ案：大きな題字『%s』。左に年表の帯（%s）、右に主役の役。背景はタイプ色の帯。" % (ev['event'], ev['when']))
    L.append("")
    L.append("## 1. 史実（事実のみ：日付・場所・当事者・出来事。出典のある事実だけを書く）")
    L += ["- " + f for f in d['facts']]
    L.append("- 出典：" + d['src'])
    L.append("")
    L.append("## 2. 盤面：当時のシステムと主役のタイプ")
    L.append("- 主役：" + ev['role'])
    L.append("- " + d['board'])
    L.append("")
    L.append("## 3. 相性判定")
    L.append("当事者の関係をタイプ相性表（`design/master_blueprint.md` 3-3）で判定する。本シリーズ独自の補正：草→岩は等倍、岩→虫＋岩は等倍。")
    L.append("")
    L.append("| 攻撃側 | 防御側 | 倍率 | 読み |")
    L.append("| :--- | :--- | :-: | :--- |")
    for a, df, m, mean in d['match']: L.append("| %s | %s | %s | %s |" % (a, df, m, mean))
    L.append("")
    L.append("## 4. 穴と被害者")
    L.append("- 対応する穴：" + "、".join("%s（%s）" % (fn, FNAME.get(fn, ft)) for fn, ft in d['holes']))
    for fn, ft in d['holes']: L.append("  - %s：%s" % (fn, ft))
    L.append("- 被害者が生まれた経路：" + d['victim'])
    L.append("- 泣き寝入り・損をした経路：" + d['cry'])
    if refs: L.append("- 第1部で同じ穴が見えた回（代表）：" + p1txt(refs))
    L.append("")
    L.append("## 5. 再演（シミュレーション）：Dがあったら")
    L.append("ここは入口。介入点・改変後の時間線・採点は、解答編 `hr%s.md` に書く。史実と混ぜない。" % k)
    L.append("- 核になるプロトコル番号：" + " ".join(str(p) for p, _, _ in d['replay']))
    L.append("- 動作と、盤面のどこが変わるか：")
    for p, act, ch in d['replay']: L.append("  - %s：%s。→ %s。" % (ptxt(p), act, ch))
    L.append("")
    L.append("## 6. 現代に残る同型の穴")
    L.append("- 今の事例：" + d['modern'])
    L.append("- 第1部の理論番号：" + (p1txt(refs) if refs else "—"))
    L.append("- 見抜き方のサイン：" + d['sign'])
    L.append("")
    L.append("## 7. 2つのカウンターフレーズ（子ども向け）")
    L.append("- ①実生活編（%s）：「%s」" % (d['A'][0], d['A'][1]))
    L.append("- ②ネット・SNS編（%s）：「%s」" % (d['B'][0], d['B'][1]))
    L.append("")
    L.append("## 8. 動画台本（フル）")
    L += S.S
    L.append("")
    L.append("想定尺：読み上げ約%d字 ÷ 6字/秒 ＝ %s。" % (chars, tm(chars).split("（")[0]))
    return "\n".join(L) + "\n", chars

# --------------------------------------------------------------------------- 解答編
def scores(d):
    b = [s for s, _ in d['before']]; a = list(b)
    for st in d['steps']:
        for ax in st[4]: a[ax-1] = 2
    return b, a
def closers(d, ax): return [st for st in d['steps'] if ax in st[4]]

def build_hr(k):
    rv, d, hh, ev = REV[k], HR[k], H[k], EV[k]
    b, a = scores(d)
    for ax in range(1, 6):
        if a[ax-1] > b[ax-1]: assert ax in d['gone'], (k, ax)
        if a[ax-1] < 2: assert ax in d['left'], (k, ax)
    hand = rv['proto'] + [p for p in d['added'] if p not in rv['proto']]
    used = [st[1] for st in d['steps']]
    assert set(used) == set(hand), (k, used, hand)
    S = Script()
    nxt = ("HR%02d『%s』" % (int(k)+1, REV["%02d" % (int(k)+1)]['event'])) if ("%02d" % (int(k)+1)) in REV else None
    S.act("【第1幕】繰り返す者Dと、改変前の詰み（約30秒）")
    S.cam("暗転。青紫の回路光とともに、設計Dの本体が現れる。背後に、出題編の年表の帯。")
    S.narr("解答編です。歴史シリーズ、HR%s。出題編のH%s『%s』に、設計Dが戻ります。%s。" % (k, k, rv['event'], rv['when']))
    S.narr("Dは、すべての詰みを見て、最適解を知っている、繰り返す者です。でも、気まぐれも、温情も、使いません。人間が目標を決め、AIが検知して執行して記録し、全員が記録を監査する。この3つの層だけで動きます。")
    S.narr("改変前の詰み。" + hh['victim'] + hh['cry'])
    S.img("設計D（鋼の装甲球体の頭、シアン〜青紫の発光回路、目は付けない、面に『設計』）が中央。背後に出題編の年表の帯。")
    S.act("【第2幕】改変前の採点（約60秒）")
    S.cam("5つの軸のメーターが並ぶ。点が入るたびに、コインが1枚ずつ落ちる。")
    S.narr("改変前の点数を、5つの軸で数えます。")
    S.on("タイプ上限：" + d['cap'])
    for i in range(5):
        S.narr("%sは、%d点。%s" % (AXN[i], b[i], d['before'][i][1]))
    S.narr("改変前の合計は、%d点です。" % sum(b))
    S.on("改変前：" + "／".join("%s%d" % (AXN[i][0], b[i]) for i in range(5)) + "／合計%d点" % sum(b))
    S.img("5つのメーターと、改変前の点数の表。点が0のメーターは、赤く光る。")
    S.act("【第3幕】Dの介入点：一手ずつ（約90秒）")
    S.cam("時間線の上に、介入点の札が1枚ずつ立つ。札に、プロトコル番号と、動く層の色の帯。")
    nums = ["一", "二", "三", "四", "五", "六"]
    for i, (when, p, layer, path, cl, how) in enumerate(d['steps']):
        S.narr("%s手目。%s。プロトコル%s。%s。%s" % (nums[i], when, ptxt(p), how, ("動く層は、%s。" % layer) if i == 0 else ""))
        S.on("%d手目：%s／%s／閉じる経路：%s／閉じる軸：%s" % (i+1, when, ptxt(p), path, "".join(AXN[x_-1][0] for x_ in cl)))
        if i == 0: S.dn(d['dline'])
    S.on("設計の条件：入力の真正性（複数の独立ソース）／参加制約（残るほうが得）／炎の比例性（誤検知の被害に上限、回復経路）／運営も同じルール")
    S.narr("設計の条件は、入力の真正性、参加制約、炎の比例性。この3つを、設計に組み込んでいます。")
    S.img("時間線の上に、介入点の札が並ぶ。札の下に、三層（目標／検知・執行・記録／監査）の色の帯。設計Dが札を立てる。")
    S.act("【第4幕】改変後の時間線と採点（約40秒）")
    S.cam("時間線が、史実の線から、枝分かれして、新しい線に変わる。見出しは『改変後（仕組みから導かれる帰結）』。")
    S.narr("改変後の時間線です。仕組みから導かれる帰結だけを話します。")
    for t in d['timeline']: S.narr(t)
    S.narr("改変後の合計は、%d点。改変前の%d点から、%d点上がりました。" % (sum(a), sum(b), sum(a) - sum(b)))
    S.on("改変後：" + "／".join("%s%d" % (AXN[i][0], a[i]) for i in range(5)) + "／合計%d点（前%d点）" % (sum(a), sum(b)))
    S.img("史実の線から枝分かれする新しい時間線。改変前と改変後の点数の表が下に並ぶ。")
    S.act("【第5幕】どの一手で詰みが消えたか、と2つのカウンターフレーズ（約40秒）")
    for ax in range(1, 6):
        if a[ax-1] > b[ax-1]:
            c = closers(d, ax)
            S.narr("%sは、%d点から%d点。%s。%s" % (AXN[ax-1], b[ax-1], a[ax-1], "、".join("%s（%s）" % (ptxt(st[1]), st[0]) for st in c) + "で閉じた", d['gone'][ax]))
    for ax in sorted(d['left']):
        S.narr("%sは、%d点のまま。%s" % (AXN[ax-1], a[ax-1], d['left'][ax]))
    S.narr("パターンA、実生活編。場面は、%s。言い返す一言は、『%s』です。" % (d['A'][0], d['A'][1]))
    S.on("🟢パターンA【学校・家庭】「%s」" % d['A'][1])
    S.narr("パターンB、ネット・SNS編。場面は、%s。一撃で終わらせる一言は、『%s』です。" % (d['B'][0], d['B'][1]))
    S.on("🔵パターンB【ネット・SNS】「%s」" % d['B'][1])
    S.img("パターンA：子どもと大人の対面。パターンB：掲示板風のコメント欄に1行の返信。文字は大きく読める。")
    S.act("【第6幕】まとめと次回（約20秒）")
    S.narr("復習です。HR%s『%s』。%d点が、%d点。点が上がった軸ごとに、消えた経路と、閉じた一手が、1つずつ対応します。" % (k, rv['event'], sum(b), sum(a)))
    S.narr("これは気持ちじゃなく、仕組みの結果です。%s" % ("次回は、%s。" % nxt if nxt else "歴史シリーズは、ここまでです。新しい穴が見つかるたびに、1本ずつ増えます。"))
    S.on("次回予告：%s" % (nxt if nxt else "新しい穴が見つかるたびに、1本ずつ増える"))
    S.img("設計Dが手を振る。下に次回予告の帯。")
    chars = spoken_len(S.sp)
    L = []
    L.append("# 【歴史改変 HR%s】%s（%s）" % (k, rv['event'], rv['when']))
    L.append("")
    L.append("対応する出題編：`h%s.md`（H%s）。設計の正本は `design/history_part2_d_journey.md`。採点は `design/master_blueprint.md` 第5章。" % (k, k))
    L.append("")
    L.append("## 0. 動画メタ")
    L.append("- 想定尺：%s（3〜5分）" % tm(chars))
    L.append("- 一句のフレーミング：%s" % rv['frame'])
    L.append("- 進行：設計D（繰り返す者）の本体。見た目は `design/characters.md` と `design/gemini_character_brief.md` に従う。炎の見た目は付けない。")
    L.append("- 使うキャラ（構造の擬人化。出題編と同じ役）：")
    L += ["  " + l for l in meta_roles(hh)]
    L.append("- 色分け：A 規律＝茶🟫／B 祈り＝緑🟩／C 結束＝黄緑＋茶🟨／D 設計＝鋼灰＋青紫🔷／HP＝赤❤️／コイン＝金🪙")
    L.append("- 共通仕様：`design/script_common.md`、場面役の一覧：`HANDOFF.md`")
    L.append("- サムネ案：大きな題字『%s・改変の旅』。左に設計D、右に出題編の主役の役。中央に、改変前と改変後の点数『%d→%d』。" % (rv['event'], sum(b), sum(a)))
    L.append("")
    L.append("## 1. 対応する出題編")
    L.append("- 出題編：H%s『%s』（ファイル：`h%s.md`）" % (k, rv['event'], k))
    L.append("- 年代・場所：" + rv['when'])
    L.append("- 出題編で特定した穴：" + "、".join("%s（%s）" % (f, FNAME[f]) for f in ev['holes']))
    L.append("- 出題編の再演の核（初期手札）：" + " ".join(str(p) for p in rv['proto']))
    if d['added']: L.append("- 足した手：" + "、".join(ptxt(p) for p in d['added']) + "（点が動いた軸を、仕組みだけで閉じるために足した）")
    L.append("")
    L.append("## 2. 改変前の詰み")
    L.append("- 被害者が生まれた経路（出題編からの再掲）：" + hh['victim'])
    L.append("- 泣き寝入り・損をした経路（出題編からの再掲）：" + hh['cry'])
    L.append("- 当時の主役システムとタイプ：" + ev['role'])
    L.append("")
    L.append("## 3. 改変前の採点（第5章の5軸）")
    L.append("- 盤面の攻撃側タイプと、上限をかける軸：" + d['cap'])
    L.append("- 本シリーズ独自の補正（草→岩は等倍、岩→虫＋岩は等倍）：適用済み。")
    L.append("")
    L.append("| 時点 | ①発生 | ②回復 | ③やり得 | ④穴・更新 | ⑤再現性 | タイプ上限 | 合計 |")
    L.append("| :--- | :-: | :-: | :-: | :-: | :-: | :--- | :-: |")
    L.append("| 改変前（主役のシステム） | %s | %s | %s | %s | %s | %s | %d |" % (*b, d['cap'].split("。")[0], sum(b)))
    L.append("| 改変後（Dのプロトコルを入れた盤面） | %s | %s | %s | %s | %s | Dに抜群を取る攻撃はなく、上限なし | %d |" % (*a, sum(a)))
    L.append("")
    L.append("- 改変前の軸ごとの理由：")
    for i in range(5): L.append("  - %s：%d点。%s" % (AXN[i], b[i], d['before'][i][1]))
    L.append("- 改変前の読み：" + ("、".join(AXN[i] for i in range(5) if b[i] == 0) + "が0点（穴が開いたまま）。" if 0 in b else "0点の軸はない。"))
    L.append("")
    L.append("## 4. Dの介入点（一手ずつ）")
    L.append("各手は、時点・プロトコル番号・動く層・閉じる経路を書く。裁量・温情・気まぐれでは動かさない。設計の条件：入力の真正性（複数の独立ソースで照合）、参加制約（残るほうが得）、炎の比例性（誤検知の被害に上限、回復経路）。運営のAIも、同じルールの下にある。")
    L.append("")
    for i, (when, p, layer, path, cl, how) in enumerate(d['steps']):
        L.append("%d. 時点：%s ／ プロトコル：%s ／ 層：%s ／ 閉じる経路：%s ／ 閉じる軸：%s" % (i+1, when, ptxt(p), layer, path, "".join(AXN[x_-1][0] for x_ in cl)))
        L.append("   - 動作：" + end(how))
    L.append("")
    L.append("## 5. 改変後の時間線")
    L.append("プロトコルの仕組みから導かれる帰結だけを書く。史実と混ぜない。")
    for t in d['timeline']: L.append("- " + t)
    L.append("")
    L.append("## 6. 改変後の採点")
    L.append("第3節の表の「改変後」行を、同じ5軸・同じタイプ上限の手順で埋めた。閉じた軸だけを2点にし、他の軸は動かしていない。")
    L.append("")
    L.append("| 軸 | 改変前 | 改変後 | 動かした手 |")
    L.append("| :--- | :-: | :-: | :--- |")
    for ax in range(1, 6):
        c = closers(d, ax)
        L.append("| %s | %d | %d | %s |" % (AXN[ax-1], b[ax-1], a[ax-1], "、".join(ptxt(st[1]) for st in c) if c else "—"))
    L.append("| 合計 | %d | %d | |" % (sum(b), sum(a)))
    L.append("")
    mv = [AXN[i] for i in range(5) if a[i] > b[i]]; st_ = [AXN[i] for i in range(5) if a[i] == b[i]]
    L.append("- 改変前から点が動いた軸：" + ("、".join(mv) if mv else "なし"))
    L.append("- 点が動かなかった軸：" + ("、".join("%s（%d点）" % (AXN[i], a[i]) for i in range(5) if a[i] == b[i]) if st_ else "なし"))
    L.append("")
    L.append("## 7. どの一手で詰みが消えたか")
    L.append("点が上がった軸ごとに、消えた経路・閉じたプロトコル・介入した時点を一文で対応させる。残った軸は、点数のまま残し、閉じる手を書く。")
    L.append("")
    for ax in range(1, 6):
        if a[ax-1] > b[ax-1]:
            c = closers(d, ax)
            L.append("- %s（%d→%d）：%s ―― %s" % (AXN[ax-1], b[ax-1], a[ax-1], d['gone'][ax], "、".join("%s（%s）" % (ptxt(st[1]), st[0]) for st in c)))
        else:
            L.append("- %s（%d点のまま）：%s" % (AXN[ax-1], a[ax-1], d['left'][ax]) if ax in d['left'] else "- %s（%d点のまま）：もともと閉じていた。" % (AXN[ax-1], a[ax-1]))
    L.append("")
    L.append("## 8. 2つのカウンターフレーズ（子ども向け）")
    L.append("- ①実生活編（%s）：「%s」" % (d['A'][0], d['A'][1]))
    L.append("- ②ネット・SNS編（%s）：「%s」" % (d['B'][0], d['B'][1]))
    L.append("- 見抜き方のサイン：" + d['sign'])
    L.append("")
    L.append("## 9. 動画台本（フル）")
    L += S.S
    L.append("")
    L.append("想定尺：読み上げ約%d字 ÷ 6字/秒 ＝ %s。" % (chars, tm(chars).split("（")[0]))
    return "\n".join(L) + "\n", chars, sum(b), sum(a)

def write_all(only=None, out_dir=None):
    out_dir = out_dir or os.path.join(REPO, 'episodes', 'history')
    res = []
    for k in sorted(EV):
        if only and k not in only: continue
        if k not in H: print("skip H%s: data_hist/h_data.py に H[%r] がありません" % (k, k)); continue
        t, n = build_h(k); open(os.path.join(out_dir, 'h%s.md' % k), 'w', encoding='utf-8').write(t); res.append(('H' + k, n, None))
    for k in sorted(REV):
        if only and k not in only: continue
        if k not in HR: print("skip HR%s: data_hist/hr_data.py に HR[%r] がありません" % (k, k)); continue
        t, n, b_, a_ = build_hr(k); open(os.path.join(out_dir, 'hr%s.md' % k), 'w', encoding='utf-8').write(t); res.append(('HR' + k, n, (b_, a_)))
    return res
