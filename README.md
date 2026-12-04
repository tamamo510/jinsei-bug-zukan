# 人生攻略バグ図鑑 ～108の詰みルートと次世代プロトコル～

先人がつくった法律・宗教・現代思想の「ルールのバグ」を、ゲーム理論で見つけて、詰みルートを避ける**人生の最短攻略ガイド**。小学生〜中学生が読める言葉で、色分けしたキャラと**論破フレーズ（カウンターフレーズ）**で解説する。

- **第1部（001〜108）：** 9つのシステムの欠陥を、ゲーム理論108本で検証する。6章×18理論。各章の末尾に `.5` 総集編。
- **第2部（109〜120：基幹12本）：** 第1部の欠陥（F01〜F12）を、メカニズムデザインで塞ぐ次世代ルール（D）の設計。
- **第2部 拡張（121〜・上限なし）：** 柱P「被害者を生まない」と柱R「生まれても泣き寝入り・損をさせない」。1つの穴が見つかるたびに1本増える。
- **派生：歴史解説シミュレーション：** 出題編 H01〜H10（出来事を9システム＋Dで判定し、穴と被害者を確定）と、解答編 HR01〜HR10（Dの改変の旅。一手ずつ書き換え、改変前後を5軸で採点）。
- **ネタバレ規律（内部）：** 「出題編」「解答編」とA/B/C/D/Lの記号は制作側の内部ラベルで、動画には出さない。第1部とH01〜H10は最適の名前・点数を出さず、種明かしは第109回とHR01〜HR10。表示名の「最適」は仮で、`scripts/script_gen/letters.py` の `DNAME` で変える。詳細は `HANDOFF.md` 第7節と `design/master_blueprint.md` 第0章。

引き継ぎ（何がどこにあるか、再生成の手順、残り）：[`HANDOFF.md`](HANDOFF.md)

## 9システム ＋ D のタイプ早見表

表示名は、タイプと色とセットで使う。Aは「規律」、Bは「祈り」、現代リベラルは「理想」、Cは「結束」、Dは「最適」。

| 区分 | 表示名 | システム | タイプ | 色 |
| :--- | :-: | :--- | :-: | :-: |
| A 法律系 | 規律 | ハンムラビ法典・近代刑法 | 岩 | 茶（黄土） |
| B 宗教系 | 祈り | 仏教・神道・キリスト教 | 草 | 緑 |
| C 結束型 | 結束 | イスラム教・ヒンドゥー教・儒教 | 虫＋岩 | 黄緑＋茶 |
| 現代リベラル | 理想 | 無条件の性善説 | 草＋エスパー＋悪 | 緑＋ピンク＋黒（混ぜるな危険） |
| D 次世代ロジカル | 設計 | 第2部の次世代論理プロトコル | 鋼＋ドラゴン | 鋼灰＋青紫 |

- 世界のルールは弱肉強食。この表（ポケモン第6世代以降の相性表＋本シリーズ独自の補正）が土台になる。
- 虫は草に2倍、リベラルに8倍。鋼は岩・結束に2倍。炎は草・リベラルに2倍。A・B・C・リベラルの攻撃は、どれもDに抜群を取らない。
- 全表は [design/type_chart.md](design/type_chart.md)、色の定義は [assets/colors.md](assets/colors.md)。

## フォルダ構成

| パス | 内容 |
| :--- | :--- |
| `design/master_blueprint.md` | 設計書（正本）。コンセプト、9システム、タイプ相性、カリキュラム、採点、拡張構造、歴史派生 |
| `design/type_chart.md` | タイプ相性表の抜粋（正本は設計書の第3章） |
| `design/characters.md` | キャラ設定（正本）。見た目（人の身体・物の頭・プリントT）、口ぐせ、進行「未来の声」 |
| `design/video_script_master_prompt.md` | 台本生成用のマスタープロンプト |
| `design/appendix_auto.md` | 拡張プロトコルと歴史候補の一覧（自動生成） |
| `episodes/part1/` | 第1部 ep001〜ep108（108本） |
| `episodes/part2/` | 第2部 ep109〜ep120（基幹12本）＋ ep121〜ep144（拡張24本） |
| `HANDOFF.md` | 引き継ぎ（Gemini・次のエージェント向け。現状の本数と尺、再生成の手順、残り） |
| `episodes/summary/` | `.5` 総集編（018.5〜120.5、拡張バッチ 144.5〜） |
| `episodes/history/` | 歴史シリーズ：出題編 h01〜h10、解答編 hr01〜hr10（Dの改変の旅）、ひな形、台本プロンプト、一覧 |
| `scripts/generate.sh` | 一括生成スクリプト |
| `scripts/script_gen/` | 台本ジェネレータ。第1部（001〜108、総集編.5）と第2部基幹（109〜120、120.5）と拡張（121〜144、144.5）。点数・文章の元データ（`data/`、`data_p2/`）から台本を再生成する。使い方は `scripts/script_gen/README.md` |
| `scripts/data/` | `part2_expansion.psv`（拡張プロトコル）、`history_events.psv`（歴史 出題編）、`history_revisions.psv`（解答編） |
| `assets/` | 色定義（`colors.md`、`colors.json`）とキャラ画像（`characters/`） |
| `board/` | 共同作業の連絡板（ルールは [board/README.md](board/README.md)） |

## 再生成とエピソードの追加

```bash
bash scripts/generate.sh              # 足りないファイルだけ作る（既存の本文は上書きしない）
FORCE=1 bash scripts/generate.sh      # ひな形から全部作り直す（執筆済みの本文も消える）
GEN_PART2_EXPANSION=0 bash scripts/generate.sh   # 拡張プロトコル（121〜）を生成しない
GEN_HISTORY=0 bash scripts/generate.sh           # 歴史解説を生成しない
```

- **拡張を1本足す：** `scripts/data/part2_expansion.psv` に1行足して再実行する。形式は `番号|柱(P/R)|タイトル|応用理論|現在の穴|仕組み|拡張する基幹プロトコル|タイプ相性の根拠`。番号は121から連番で、24本ごとに章と `.5` 総集編が増える。起票ルールは設計書の第6章。
- **歴史を1本足す：** `history_events.psv` と `history_revisions.psv` に1行ずつ足し、`scripts/script_gen/data_hist/h_data.py` と `hr_data.py` に同じ番号の項目を書いて、`python3 scripts/script_gen/run_history.py` を実行する。
- 自動生成の一覧（`design/appendix_auto.md`、`episodes/summary/ep144_5_summary.md` 以降、`episodes/history/_index.md`）は毎回更新される。手で書き足すなら `board/` か各エピソードに書く。
- `EXPANSION_FILE=パス`、`HISTORY_FILE=パス` で別のデータファイルを使える。

生成数：基本129ファイル（設計書1＋プロンプト1＋第1部108＋基幹12＋総集編7）＋ 拡張24本 ＋ 拡張総集編1 ＋ 歴史13 ＝ 設計書・エピソード計169ファイル。手書きの `design/characters.md` を含め、`design/` は5、`episodes/` は165。

## 共同作業

連絡・依頼・完了報告は [board/](board/README.md) に1件1ファイルで書く。`design/` が正本で、内容を変えるときは先に設計書を更新する。
