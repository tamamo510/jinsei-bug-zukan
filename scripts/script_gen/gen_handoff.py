# -*- coding: utf-8 -*-
"""HANDOFF.md（Gemini・次のエージェント向けの引き継ぎ）を、リポジトリの現状から書き出す。
本数・尺・採点は、episodes/ の実ファイルとデータから数える（手で書かない）。使い方：python3 scripts/script_gen/gen_handoff.py"""
import sys, os, re, glob
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'data_hist'))
from gen import REPO
import gen_history as gh
from roles import ROLES

def spoken(path):
    n = 0
    for l in open(path, encoding='utf-8'):
        l = l.rstrip('\n')
        if (l.startswith('🎙️') or '🗨️' in l) and l.endswith('」'):
            m = re.search(r'「(.*)」\s*$', l)
            if m: n += len(m.group(1))
    return n
def mmss(c): s = round(c / 6); return "%d:%02d" % (s // 60, s % 60)
def stat(files):
    v = [spoken(f) for f in files]
    return len(v), (mmss(min(v)), mmss(max(v))) if v else ("-", "-")
E = lambda *p: sorted(glob.glob(os.path.join(REPO, *p)))
def num(f): return int(re.search(r'ep(\d+)', os.path.basename(f)).group(1))
p1 = [f for f in E('episodes', 'part1', 'ep*.md')]
p2c = [f for f in E('episodes', 'part2', 'ep*.md') if 109 <= num(f) <= 120]
p2x = [f for f in E('episodes', 'part2', 'ep*.md') if num(f) >= 121]
sm = E('episodes', 'summary', 'ep*_summary.md')
hh = E('episodes', 'history', 'h[0-9]*.md'); hrr = E('episodes', 'history', 'hr*.md')
rows = []
def row(name, files, where, gen):
    n, (a, b) = stat(files); rows.append("| %s | %d | `%s` | %s〜%s | %s |" % (name, n, where, a, b, gen))
row("第1部 各回（001〜108）", p1, "episodes/part1/epNNN.md", "`run.py`（データ `data/ep_*.py`）")
row("総集編 .5（018.5〜108.5、120.5、144.5）", sm, "episodes/summary/epNNN_5_summary.md", "`summarize.py`、`summarize_part1.py`、`run_part2.py`、`run_part2x.py summary`")
row("第2部 基幹（109〜120）", p2c, "episodes/part2/ep109〜120.md", "`run_part2.py`（`data_p2/p_*.py`）")
row("第2部 拡張（121〜144）", p2x, "episodes/part2/ep121〜144.md", "`run_part2x.py`（`data_p2/x_*.py` と `part2_expansion.psv`）")
row("歴史 出題編（H01〜H10）", hh, "episodes/history/h01〜h10.md", "`run_history.py`（`data_hist/h_data.py` と `history_events.psv`）")
row("歴史 解答編（HR01〜HR10）", hrr, "episodes/history/hr01〜hr10.md", "`run_history.py`（`data_hist/hr_data.py` と `history_revisions.psv`）")

hist = []
for k in sorted(gh.REV):
    b, a = gh.scores(gh.HR[k]); ev = gh.EV[k]
    hist.append("| H%s / HR%s | %s | %s | %s | %d → %d |" % (k, k, ev['when'], ev['event'], " ".join(str(p) for p in gh.REV[k]['proto'] + [x for x in gh.HR[k]['added']]), sum(b), sum(a)))
used = {}
for k, d in gh.H.items():
    for rk, _, _ in d['roles']: used.setdefault(rk, []).append("H" + k)
rl = []
for rk, r in ROLES.items():
    rl.append("| %s %s | %s | %s | %s | %s |" % (r[0], rk, r[2], r[3], r[4], "、".join(used.get(rk, [])) or "解答編の進行"))

T = """# 引き継ぎ（HANDOFF）：Gemini・次のエージェント向け

『人生攻略バグ図鑑 ～108の詰みルートと次世代プロトコル～』のリポジトリは、このリポジトリだけで、台本・採点・設計・画像の仕様・生成手順がそろう。動画化は、ここの台本と `design/` の仕様から作れる。このファイルは、`scripts/script_gen/gen_handoff.py` が、実ファイルの本数と尺を数えて書き出す（手で直さず、生成器を直して再実行する）。

## 1. 何がどこにあるか

| 範囲 | 本数 | 場所 | 読み上げの尺（最短〜最長） | 再生成 |
| :--- | :-: | :--- | :-: | :--- |
%s

- 尺は、各台本の🎙️と🗨️の「」の中だけを数え、6字/秒で割った値。基準は1本3〜5分。第1部の章の総集編は2〜3分、第2部の総集編は3〜4分。どの回も約5:00以内（最長は第001回と第109回）。
- 設計の正本：`design/master_blueprint.md`（9システム、タイプ相性、採点、拡張構造、歴史派生）。第2部の仕組み：同書 3-6 と `design/history_part2_d_journey.md`。
- 台本の記法・色・画像プロンプトの共通ブロック：`design/script_common.md`。キャラの見た目：`design/characters.md`、`design/gemini_character_brief.md`、`assets/characters/`。
- 進捗と履歴：`board/20261204-カヌレ-台本進捗.md`。全体の入口：`README.md`。

## 2. 動画を作る人が読む順番
1. `design/script_common.md`（動画の仕様、色、記法、共通ブロック、6幕）。
2. `design/characters.md` と `assets/characters/`（10体の見た目）。
3. 作りたい回のファイル（例：`episodes/part2/ep121.md`、`episodes/history/hr05.md`）の「0. 動画メタ」と「動画台本（フル）」。
4. 採点・タイプ相性が必要なら `design/master_blueprint.md` 第3章・第5章。

台本の行の読み方：🎙️ 未来の声のナレーション（読み上げるのは「」の中だけ）／役名＋🗨️絵文字＋「」はキャラのセリフ（絵文字は頭の右上の吹き出しに出す表情）／📺 画面の文字（色はそのキャラの色）／🎬 画面の動き／🖼️ 画像プロンプト（共通ブロックを前に付ける）。画面は16:9（1920×1080）、背景はクリーム色か白、タイプ色の帯で区分けする。HP（赤）とコイン（金）は補助UI。

## 3. 再生成の手順（リポジトリのルートで）
```
bash scripts/generate.sh                         # 骨組み・設計書・付録・一覧を作る（既存の本文は上書きしない）
python3 scripts/script_gen/run.py                # 第1部 各回
python3 scripts/script_gen/summarize.py          # 章の総集編（018.5〜090.5）
python3 scripts/script_gen/summarize_part1.py    # 108.5
python3 scripts/script_gen/run_part2.py          # 109〜120 と 120.5
python3 scripts/script_gen/run_part2x.py         # 121〜144 と 144.5
python3 scripts/script_gen/run_history.py        # H01〜H10、HR01〜HR10
python3 scripts/script_gen/gen_handoff.py        # このファイル
```
- 点数や文章を直すときは、生成された `.md` ではなく、データ（`scripts/script_gen/data*/`、`scripts/data/*.psv`）を直して再実行する。`.md` を直接直すと、次の再生成で消える。
- `scripts/` だけのまっさらな場所で上の順に実行すると、`episodes/` と、生成される設計書・付録が、いまのリポジトリと同じになる（確認済み）。手で書いた文書（`design/characters.md`、`script_common.md`、`type_chart.md`、`gemini_character_brief.md`、`history_part2_d_journey.md`、`episodes/history/_template_revision.md`、`assets/`、`board/`、`README.md`、`HANDOFF.md`、`episodes/history/_template_revision.md`）は、`scripts/` からは作られない。
- `generate.sh` は既存ファイルを上書きしない。ひな形から作り直すときは `FORCE=1 FORCE_CONFIRM=yes [FORCE_ONLY=正規表現] bash scripts/generate.sh`。上書きされるファイルは `BACKUP_DIR`（既定は `/tmp/jinsei_generate_backup_日時`）に退避される。`FORCE_ONLY` で対象を絞る。
- 新しい本を足す：拡張は `part2_expansion.psv` に1行＋`data_p2/x_*.py` に `X[n]`。歴史は `history_events.psv` と `history_revisions.psv` に1行ずつ＋`data_hist/h_data.py` と `hr_data.py` に同じ番号の項目。手順は `scripts/script_gen/README.md`。
- 採点の規則：5軸（①発生 ②回復 ③やり得 ④穴・更新 ⑤再現性）各0〜2、合計10点。タイプ上限は天井で、下駄は履かせない。解答編の改変後の点は、改変前の点から、手が閉じた軸だけを2にして計算する（`hr_data.py` が、手の閉じられる軸を検証する）。拡張の前→後は、デモの数字で示す。

## 4. 歴史シリーズ（出題編と解答編：内部ラベル）
「出題編」「解答編」は制作側の呼び名で、動画には出さない（第7節）。出題編は、出来事を9システムとDの盤面にかけて、穴と被害者を確定する。解答編は、同じ出来事に最適が戻り、一手ずつ時間線を書き換え、改変前後を5軸で並べる。史実は、日付・場所・数字・出典のある事実だけ。改変後の時間線は、プロトコルの仕組みから導かれる帰結だけ。

| ID | 年代・場所 | 出来事 | 使う手（初期手札＋足した手） | 採点（前 → 後） |
| :-: | :--- | :--- | :--- | :-: |
%s

出典の確認：H05（世界恐慌）は FDIC の統計と年表、H08（薬害エイズ）は厚生労働省の年表と救済医療室の資料、H06・H07・H10 などは `hNN.md` の「出典」に書いた資料に当たって、数字と日付を書いた。

### 場面役（構造の擬人化）一覧
身体は人、頭は物、タイプ色のプリントT、面に表示名（規律／祈り／結束／最適）。人物は出さない。画像の仕様と禁止事項は `design/gemini_character_brief.md`（聖なる記号、賽銭箱、下駄、Tのワンポイント、最適の目と炎の見た目は付けない）。

| 役 | 面 | 頭の物 | 色 | 出る回 |
| :--- | :-: | :--- | :--- | :--- |
%s

## 5. 残っていること
1. **画像：** 10体（9システム＋最適）は `assets/characters/` に現状版がある。`design/gemini_character_brief.md` の目標仕様（全員同じ頭身、面の表示名、名札、禁止事項）で描き直す。そのあと、上の場面役（`即決`・`手続`・`設計` 以外の10役）の画像を、同じスタイルで作る。画像は `assets/characters/` に、`NN_役名.png` で置く。
2. **動画の制作：** 台本の🎙️をナレーションに、🗨️を役のセリフに、📺を字幕に、🖼️を画像にして、16:9で組む。声は、未来の声（中立）と、役ごとの声。尺の基準は台本の想定尺。公開は独自サイトと X。
3. **次のバッチ：** 拡張は 145〜168（第9章）。新しい穴が見つかるたびに、起票ルール（`master_blueprint.md` 6-3）で1本ずつ足す。歴史は、選定基準（同 7-2）を満たす出来事を、H11・HR11 から足す。
4. **公開前の確認：** 歴史の史実と数字は、各 `hNN.md` の「出典」の原資料で再確認してから公開する。

## 6. 守る規則
- 小学生〜中学生が読める言葉。専門用語は「正式名称＝つまり〜」。誇張・造語・煽りは使わない。
- 免責や逃げの言い回しを書かない。入力の真正性、参加制約、炎の比例性は、設計に組み込まれた条件として書く。
- 宗教は制度の構造として描く。信徒の人柄は描かない。善・悪・光・闇のラベルを付けない。責任は人物ではなく、制度・手続き・ルールの設計に置く。
- 第1部と歴史H01〜H10の進行は未来の声（声とシルエットのみ）。最適の名前と本体は、第2部（109〜）とHR01〜HR10で出す（第7節）。
- GitHub への反映は、1コミット4ファイル以内、順番に1つずつ（並列にしない）。反映のたびに `board/20261204-カヌレ-台本進捗.md` を更新する。

## 7. ネタバレ規律・内部ラベル・表示名（必ず読む）
- **ひぐらしの無印の作り：** 第1部（001〜108、総集編018.5〜108.5）と歴史H01〜H10は、詰みが繰り返される形だけを見せる。動画に見える文章（台本、動画メタ、題字、サムネ案、画面の表）に、最適の名前・点数・行・列、「参考行」、「出題編」「解答編」、「あとで答えが出る」「盤を組み直す」を書かない。種明かしは第109回とHR01〜HR10。HRも、題字・メタに「解答編」と書かず、「H01の改変の旅」のように呼ぶ（シリーズ名は「最適の改変の旅」）。正本は `design/master_blueprint.md` 第0章。
- **内部ラベルは、動画に出さない：** 「出題編」「解答編」、A/B/C/D/L の記号は、制作側の呼び名と分類記号である。この `HANDOFF.md`、`README.md`、`design/`、`episodes/history/_index.md`、`board/` の中だけで使う。動画に出す文章では、表示名（規律・祈り・結束・理想・最適）で呼ぶ。出力の最後に `scripts/script_gen/letters.py` が記号を表示名に直す。「パターンA／B」はカウンターフレーズの2パターンで、別のもの。
- **前置き：** 全話の台本の冒頭に、固定の一言（`scripts/script_gen/preface.py`）。第001回と総集編（x.5）は3行の長い版。尺は、前置きを含めて5:00以内。
- **最適の位置づけ：** 最適は、理想（リベラル）の対であり、上位互換の存在である。旧システムは、ナッシュ均衡にとらわれている（囚人のジレンマで、全員が自白に止まる詰み）。最適は、そこから、パレート最適（これ以上、誰も損せずに改善できない状態）へ導く。パレート最適は、平等ではなく、効率の限界であり、弱肉強食の基本ルールと両立する（`design/master_blueprint.md` 3-2）。この位置づけは、第109回とHRで明かす。第1部とH01〜H10の動画には出さない。
- **表示名「最適」（旧名：設計）：** 変えるときは `scripts/script_gen/letters.py` の `DNAME` を直し、全ジェネレーターを再実行する。生成物のうち、記号Dを表示名にする部分はこれで変わる。ジェネレーターのデータや手書きの文書に直接書いた「最適」は、検索して直す：`rg -n "最適" scripts design assets README.md HANDOFF.md episodes/history/_*.md`（「最適解」「最適反応」「パレート最適」「局所最適」はゲーム理論の用語なので、そのまま）。型の名前としての使い方は、「最適D」「最適係」「面「最適」」「最適（鋼）」「最適の本体」「最適が／を／は＋動詞」「NICK['最適']」「who=["最適", …]」。主な場所：`design/characters.md`、`design/gemini_character_brief.md`、`design/type_chart.md`、`design/master_blueprint.md`（と `generate.sh` の同名ヒアドキュメント）、`design/script_common.md`、`design/history_part2_d_journey.md`、`scripts/script_gen/data_hist/roles.py`（面の表示名）、`scripts/script_gen/data_hist/*.py`、`scripts/script_gen/data_p2/*.py`、`gen_part2.py`、`gen_part2x.py`、`gen_history.py`、`assets/characters/` の画像（面の文字と名札。画像ファイル名 `10_D次世代設計.png` は、そのまま使う）。
"""
out = T % ("\n".join(rows), "\n".join(hist), "\n".join(rl))
open(os.path.join(REPO, 'HANDOFF.md'), 'w', encoding='utf-8').write(out)
print("HANDOFF.md", len(out))
