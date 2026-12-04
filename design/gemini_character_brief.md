# Gemini委託用　キャラクター画像ブリーフ

シリーズ：『人生攻略バグ図鑑 ～108の詰みルートと次世代プロトコル～』
対象：9システム＋設計（D）の10体、および理想の喜怒哀楽見本
日付：2026-12-04（Asia/Tokyo）
依頼：現状画像を参考に、下記の目標仕様と未解決課題を満たすキャラクター画像を新規に描き直す

正本はリポジトリ `tamamo510/jinsei-bug-zukan` の `design/characters.md` と `assets/colors.md`。本資料はそれを踏まえ、委託時点の修正指示を反映した**目標仕様**である。神道の白袴、キリスト教のくすんだステンドグラス、設計の「回路の竜の目」は正本の古い記述であり、本資料の第3章どおり改める。

添付の `current/` はいまの画像である。スタイル（ちび、セル塗り、クリーム色背景）の参考にする。完成見本ではない。ただし**理想（現代リベラル）のネオンデザインは完成度が最も高いので、柄・配色・風船の形はそのまま残す**（名札位置と表情見本の字・吹き出しだけ直す）。

キャラは制度の**構造**を体現する。信者・信徒の人柄ではない。宗教に悪・闇・光・善のラベルは付けない。「悪」はポケモンのタイプ名（色は黒 `#705848`）としてだけ使う。子どもがそのまま読める画にする。

---

## 1. 設定集（目標仕様）

### 1-1. 禁止事項

- 神像、十字架、鳥居、三日月、光輪などの聖なる記号は付けない。
- 賽銭箱は使わない（金にがめつく見える）。
- 下駄は使わない。靴は全員スニーカー。
- Tシャツにワンポイントの紋は付けない。天秤・鐘・鏡バッジ・ガラス紋・掟／席／年のバッジなど、頭と重複するマークはTに載せない。載せるのはシステムの名札と、カテゴリの色・柄だけ。
- 宗教を悪・闇・光・善と呼ばない。貶めるための汚しや醜化はしない。
- 結束にベストは使わない。掟ボード・席札・年輪・「先輩」の腕章は頭にもTにも付けない。
- 設計の見た目に炎・炎のビーム・赤いベゼルは付けない（ショートして見えるため。炎はタイプ相性の話であり、絵には出さない）。
- 設計の頭に目は付けない（回路で描いた竜の目、文字の横のうっすらした目も含めて禁止）。

### 1-2. 共通ルール

- **身体は人。頭は物。**
- **頭身とサイズは10体とも同じ。** 頭の直径と、胴・腕・脚の比率を揃える。設計（D）だけ頭が大きい／小さい、または全体のスケールが違う、は禁止。
- **面（顔の位置）にはカテゴリの表示名を大きく書く。** 規律／祈り／理想／結束／設計。字は Noto Sans CJK Bold（または同等の太ゴシック）。サイズ・字の太さ・白い丸枠（黒の細枠）は10体とも同じ。丸枠は頭の幾何中心に置く。文字は丸枠の正中央（上下左右のずれ禁止）。
- **Tシャツの名札はシステムの名前だけ。** 白地・黒文字の角丸長方形。位置は胸の中央（みぞおちより少し上）。10体とも同じ高さ、同じ左右中央、同じバッジサイズ。2行になる名前（「ハンムラビ／法典」「現代／リベラル」）も、1行の名前と同じバッジ寸法に収める。名札以外の紋はTに付けない。
- **靴は全員スニーカー。**
- **服装はタイプ色のプリントT。** 識別用の服装ワンポイント（袈裟の肩掛け、狩衣風の肩衣、修道服の襟とケープ、ターバン、サリーの肩掛け、漢服の交領、設計のラグラン差し色）は上半身に付ける。下は全員ショートパンツ＋スニーカーで揃える（神道の白袴はやめる）。
- **表情（喜怒哀楽）は、面の字では出さない。** 面の字は固定。感情は 🗨️風の吹き出しの中の絵文字（☺️😠😢😆 など）だけで出す。吹き出しは全表情で同じサイズ・同じ位置（頭の右上、座標を固定）。変わるのは中の絵文字だけ。
- **祈りの三人はポーズを一人ひとり変える**（個の選択が見える）。**結束の三人は同じポーズ・同じ向き・同じタイミング**（同期）。
- 背景はクリーム色または白。全身、正面〜やや斜め正面。きれいな輪郭のセル塗りちび。子どもが読める。

### 1-3. カテゴリと色

| 区分 | 表示名（面の字） | タイプ | 色 | カラーコード |
| :--- | :--- | :--- | :--- | :--- |
| A 規律コンビ | 規律 | 岩 | 茶（黄土） | `#B8A038` |
| B 祈りチーム | 祈り | 草 | 緑 | `#78C850` |
| 現代リベラル | 理想 | 草＋エスパー＋悪 | 緑＋ピンク＋黒（混ぜるな危険） | `#78C850` `#F85888` `#705848` |
| C 結束三人衆 | 結束 | 虫＋岩 | 黄緑＋茶 | `#A8B820` `#B8A038` |
| D 設計係 | 設計 | 鋼＋ドラゴン | 鋼灰＋青紫（ラグランの差し色は赤と青） | `#B8B8D0` `#7038F8` |

技タイプの色（参考。設計の絵に炎は描かない）：炎 `#F08030`、悪 `#705848`、エスパー `#F85888`。

### 1-4. キャラ別

ロール名は学校のクラスで動かすためのarchetype。見た目の指定は頭・服・色・ポーズに限る。

#### 01 ハンムラビ法典（即決の学級委員／通称：即決）

- 区分：規律コンビ（A・岩・茶）。ペアの兄（古い側）。
- 頭：楔形文字を刻んだ石板（ステラ）。**下部に古い天秤を刻む。** 面の丸枠「規律」は頭の中央。天秤の梁・皿・支柱が丸枠に隠れず、全部見える配置にする（天秤を枠の下に置く）。天秤は石板だけ。靴とTには入れない。
- 服：茶（`#B8A038`）のプリントT。茶のショートパンツ。茶と白のスニーカー。
- 名札：「ハンムラビ法典」（2行可）。位置・サイズは共通ルール。
- ポーズ：両手を腰に当てて立つ（けじめの姿勢）。

#### 02 近代刑法（手続の学級委員／通称：手続）

- 区分：規律コンビ（A・岩・茶）。ペアの弟（新しい側）。
- 頭：六法全書。表紙に**新しい天秤**（ハンムラビの旧天秤の兄弟。より直線的で現代的）とタイトル罫。**天秤は表紙の下半分に置き、梁・皿・支柱が丸枠に隠れず全部見える**ようにする。面の丸枠「規律」は中央。付箋は上と右の端だけ。綴じ側（左）には付けない。表紙は無地にせず、天秤と罫で「本の表紙」とすぐわかるようにする。
- 服：茶のプリントT。茶のショートパンツ。茶と白のスニーカー。
- 名札：「近代刑法」。位置・サイズは共通ルール。
- ポーズ：片手を開いて示す（「証拠は？」の姿勢）。もう片手は下ろす。

#### 03 仏教（先送り係／通称：先送り）

- 区分：祈りチーム（B・草・緑）。
- 頭：**梵鐘**（寺の釣り鐘）。龍頭または吊り手、乳（突起の列）、胴は円筒から裾が広がる釣鐘型を保つ。面の丸枠に合わせて頭全体を球体・円に変形しない。面に「祈り」。
- 服：緑（`#78C850`）のプリントT。その上に袈裟風の肩掛け（上半身のワンポイント）。緑のショートパンツ。スニーカー。
- 名札：「仏教」。位置・サイズは共通ルール。Tに鐘や木魚の紋は付けない。
- ポーズ：両手を体の脇に自然に下ろして立つ（降りている姿勢）。祈り3人の中では一番静かなポーズ。

#### 04 神道（空気係／通称：空気）

- 区分：祈りチーム（B・草・緑）。
- 頭：丸い鏡。上に注連縄と紙垂。面に「祈り」。賽銭箱・鳥居は付けない。
- 服：緑のプリントT。**上半身に白い狩衣風の肩衣（または白い肩掛け）を入れる**（仏教の袈裟、キリスト教の襟とケープと同じ層）。**下は緑のショートパンツで他と揃える。白袴はやめる。** スニーカー（下駄は使わない）。
- 名札：「神道」。位置・サイズは共通ルール。Tに鏡のバッジは付けない。
- ポーズ：片手を上げて振る（場を整える・「流そう」の姿勢）。祈り3人の中では一番開いたポーズ。

#### 05 キリスト教（保健係／通称：保健）

- 区分：祈りチーム（B・草・緑）。
- 頭：抽象ステンドグラスのアーチ窓。**光が透ける宝石色（ルビー、サファイア、エメラルド、琥珀色など）で、華やかでクリア。鉛のラインが入った、本物のステンドグラスに見えること。** 大きな面を少数に分ける。十字・人物・光輪は付けない。原色が並んだ「ロゴのような」ごちゃごちゃにはしない。くすんだ茶・濁ったオリーブの平板な塗りにもしない。面に「祈り」。
- 服：緑のプリントT。その上に修道服風の襟と肩のケープ（十字架のペンダントは付けない）。緑のショートパンツ。白または緑寄りのスニーカー。
- 名札：「キリスト教」。位置・サイズは共通ルール。Tにガラスの紋は付けない。
- ポーズ：片手を差し出し、もう片手を腰に（誰にでも貼る保健の姿勢）。

#### 06 イスラム教（掟係／通称：掟）

- 区分：結束三人衆（C・虫＋岩・黄緑＋茶）。
- 頭：**外形は正六角形（ハニカムの1セル）。八角形は禁止。** 表面に六角の蜂の巣セルを敷き詰める。面に「結束」。頭の周りにターバン風の巻き（三日月は付けない）。ターバンを巻いても、頭の外形は六角形のまま。
- 服：同じ六角ハニカム迷彩（黄緑 `#A8B820` ＋茶 `#B8A038`）のプリントT。黄緑のショートパンツ。黄緑と白のスニーカー。ベストは着ない。
- 名札：「イスラム教」。位置・サイズは共通ルール。バッジや規則の本の紋は付けない。
- ポーズ：**結束3人で完全に同期。** 推奨は両手を腰に、足の位置も同じ。3人の差はターバン／サリー／交領だけ。

#### 07 ヒンドゥー教（席次係／通称：席次）

- 区分：結束三人衆（C・虫＋岩・黄緑＋茶）。
- 頭：**外形は正六角形。八角形は禁止。** 表面は六角ハニカムセル。面に「結束」。
- 服：同じハニカム迷彩T。サリー風の肩掛け（上半身から斜めにかける）。黄緑のショートパンツ。黄緑と白のスニーカー。
- 名札：「ヒンドゥー教」。位置・サイズは共通ルール（他より高くしない）。席札・階層ストライプは付けない。
- ポーズ：掟係・年功係と完全に同期（両手を腰に、同じ足位置）。サリーがポーズを崩さないこと。

#### 08 儒教（年功係／通称：年功）

- 区分：結束三人衆（C・虫＋岩・黄緑＋茶）。
- 頭：**外形は正六角形。八角形は禁止。** 表面は六角ハニカムセル。面に「結束」。
- 服：同じハニカム迷彩T。漢服風の交領（Tの襟元に重ねる）。黄緑のショートパンツ。黄緑と白のスニーカー。
- 名札：「儒教」。位置・サイズは共通ルール。年輪・「先輩」の腕章は付けない。
- ポーズ：掟係・席次係と完全に同期。

#### 09 現代リベラル（みんな仲良く委員／通称：仲良く／理想）

- 区分：理想（独立枠・草＋エスパー＋悪・緑＋ピンク＋黒）。
- 頭：丸い風船。表面にどぎついネオン（ピンク・緑・紫）のストライプ・ドット・ジグザグがぶつかる、センスのないパターン過多。面に「理想」。**このネオンデザインは完成度が最も高いので、柄・配色・風船の形はそのまま残す。** 泥汚れや、貶めるための醜化はしない。
- 服：同じネオンの衝突柄のプリントTとショートパンツ。ネオンのスニーカー。
- 名札：「現代リベラル」（2行可）。位置・サイズだけ共通ルールに揃える。Tに紋は付けない。
- ポーズ：両腕を大きく開く（「みんな仲良く」の姿勢）。
- 位置づけ：ネオンは同じ丸い頭の系統が**崩れた進化**（デジモンでいえばスカルグレイモン）。デザイン自体は残す。正しい進化は設計（D）の側である。

#### 10 D 次世代設計（設計係／進行名「未来の声」）

- 区分：設計（鋼＋ドラゴン・鋼灰＋青紫）。第2部の主役。109で本体を現す。
- **系譜：** 理想のネオン柄の風船は、崩れた進化（スカルグレイモン）。Dは同じ系統の**正しい進化（メタルグレイモン）**。丸い頭の身体計画を引き継ぎ、どぎついネオンを捨てて、清潔なサイバー／装甲の鋼に精錬する。差し色はドラゴンの赤と青。**蛍光に光る回路と継ぎ目を入れ、理想のネオンより強く、進化後に見えるようにする。** ネオンの衝突柄は使わない。
- 頭：大きな鋼の装甲球体（理想の風船が清潔な金属へ進化した姿）。プレートの継ぎ目と、**シアン〜青紫の蛍光に発光する回路**。面の中央に「設計」。**目は一切付けない**（回路の竜の目、文字の右のうっすらした目も消す）。炎・赤いベゼルは付けない。頭の大きさは他の9体と同じ。
- 服：サイバーなラグランT。胴は鋼灰 `#B8B8D0`。袖とラインに竜の差し色（赤と青）を入れ、これも蛍光に光らせる。鋼＋ドラゴンと一目でわかるようにする。灰色のショートパンツ。鋼灰〜青寄りのスニーカー。
- 名札：「D 次世代設計」。位置・サイズは共通ルール。炎や紋は付けない。
- ポーズ：両手を体の脇に下ろし、まっすぐ立つ（静かな手順）。頭身・全体のスケールは他の9体と完全に同じ。

### 1-5. 設計（D）の進化の意図

理想のネオンは「悪い方向への進化」である。デジモンでいえばスカルグレイモン。本当の進化はメタルグレイモンであり、それが設計（D）である。

だからDは、理想より地味・弱い・後回しに見えてはならない。清潔な鋼の装甲、蛍光の回路光、ラグランの赤と青の発光で、ネオンの衝突より一段上の完成形に見せる。頭身を揃えたうえで、質感と光で差を出す。

---

## 2. 現状（いまの画像）

ファイルは本フォルダの `current/` にある。画風はちびのセル塗りで揃っている。以下は、いま写っている内容である。

### `00_lineup.png`（2745×1950）

2段×5体の全身並び。上段が規律2人と祈り3人、下段が結束3人と理想と設計。タイトルは「人生攻略バグ図鑑 9システム＋設計」。カテゴリ名のラベルが各体の上にある。頭身はおおむね揃ってきたが、名札の位置と大きさはばらつき、結束3人の頭は六角形ではなく八角形、設計は理想のネオンより鈍く見える。

### `01_ハンムラビ法典.png`（864×1152）

石板の頭に楔形文字。中央の丸枠「規律」が古い天秤の梁の中央を覆い、皿と支柱は見えるが天秤全体としては隠れている。茶のT、茶のショートパンツ、茶と白のスニーカー。両手を腰に。名札「ハンムラビ法典」は2行。

### `02_近代刑法.png`（864×1152）

六法全書の頭。付箋は上と右のみ（左の綴じ側には付いていない）。表紙の新しい天秤は丸枠「規律」の下にほぼ完全に隠れ、輪郭がわずかに見えるだけ。茶のT、片手を開いて示すポーズ。名札「近代刑法」は1行。

### `03_仏教.png`（864×1152）

緑青の鐘の頭、面に「祈り」。吊り手と乳はあるが、胴が丸枠に引きずられて球体に近く、梵鐘の裾の広がる形が崩れている。緑のTに橙色の袈裟の肩掛け、緑のショートパンツ、スニーカー。両手は脇。名札「仏教」。

### `04_神道.png`（864×1152）

丸い鏡に注連縄と紙垂、面に「祈り」。緑のTに名札「神道」。下が白い袴で、他の9体のショートパンツと揃っていない。上半身に服のワンポイントがない（肩衣も襟もない）。片手を上げて振る。スニーカー（下駄ではない）。名札が他より大きく見える。

### `05_キリスト教.png`（864×1152）

アーチ型のステンドグラスの頭、面に「祈り」。色がくすんだ茶・濁った緑・暗い赤の平板な塗りで、光が透けるステンドグラスに見えない。十字・人物はない。緑のTに茶色の襟と肩のケープ、緑のショートパンツ、白いスニーカー。片手を差し出し、もう片手を腰に。名札「キリスト教」。

### `06_イスラム教.png`（864×1152）

ハニカム柄の頭にターバン、面に「結束」。表面のセルは六角だが、**頭の外形は八角形**。ハニカム迷彩T、黄緑のショートパンツ、黄緑と白のスニーカー。片手を腰に、もう片手は下ろしている（07・08と完全には同期していない）。名札「イスラム教」。

### `07_ヒンドゥー教.png`（864×1152）

ハニカム柄の頭、面に「結束」。**外形ははっきりした八角形。** 橙と赤のサリーを斜めに掛けている。名札「ヒンドゥー教」が他より高い位置にある。片手を腰に。

### `08_儒教.png`（864×1152）

ハニカム柄の頭、面に「結束」。**外形は八角形。** 漢服風の交領（白と紺）がTの襟元にある。名札「儒教」。片手を腰に。

### `09_現代リベラル.png`（864×1152）

ネオン柄の丸い風船、面に「理想」。ピンク・緑・紫のストライプ・ドット・ジグザグがぶつかる衝突柄。同じ柄のTとショートパンツ、ネオンのスニーカー。両腕を大きく開く。名札「現代リベラル」は2行。**この体のデザイン（柄・配色・風船・ポーズ）は完成度が最も高いので、そのまま残す。**

### `10_D次世代設計.png`（864×1152）

鋼の球体の頭、面に「設計」。青紫の回路はあるが発光が弱く、理想のネオンより鈍く弱い。**「設計」の文字の右側に、小さくうっすらした目がある。** 鋼灰のラグランTに青の袖と細い赤のライン、灰色のショートパンツ、灰色のスニーカー。両手は脇。頭身は他に近づいたが、サイバー感と「正しい進化」の強さは足りない。

### `11_理想_表情サンプル.png`（1070×1476）

理想の4枚（喜・怒・哀・楽）。面の字「理想」は固定、吹き出しの中の絵文字で感情を出している、という方針は正しい。ただし**字が丸枠の正中央からずれて見える**。吹き出しは頭の右にあるが、**4枚でサイズと位置が揃っていない**（特に哀は位置が下がり、枠の大きさも他と違う）。

---

## 3. 未解決の課題（必ず直す）

委託の本丸。現状画像のまま残してはならない点。

1. **規律2人（ハンムラビ・近代刑法）：顔の文字で天秤が隠れている。** 天秤（梁・皿・支柱）が見える配置にする。丸枠「規律」は頭の中央のまま、天秤は枠の下（石板／表紙の下半分）に置く。
2. **Tシャツの名札（ロゴ）の位置が全員バラバラ。** 胸の中央、同じ高さ、同じ左右、同じバッジサイズに統一する。ヒンドゥー教だけ高い、神道だけ大きい、2行と1行でバッジの大きさが違う、は禁止。
3. **仏教：鐘の顔部分が丸枠に引きずられていびつ。** 梵鐘の形を保つ（吊り手、乳、裾の広がる釣鐘型）。球体に変形しない。
4. **神道：上半分に服モチーフを入れ、下はズボンで統一する。** 今の白袴はやめる。仏教の袈裟、キリスト教の襟とケープと同じ層で、白い狩衣風の肩衣（または白い肩掛け）をTの上に足す。下は緑のショートパンツ。下駄は使わない。
5. **キリスト教：ステンドグラスがくすみすぎて、ステンドグラスだとわからない。** 光が透ける宝石色で、華やかでクリアにする。十字・人物は付けない。ロゴのような原色のごちゃごちゃにも戻さない。
6. **結束3人衆：頭が八角形のまま。** 外形を正六角形のハニカム（1セル）にする。表面のセルも六角。ターバンを巻いても外形は六角を保つ。
7. **設計（D）：**
   - 顔の文字の右側にある、小さくうっすらした目が変なので消す。目は一切付けない。
   - サイバー感が弱い。蛍光に光る回路・継ぎ目・ラグランの差し色を入れる。
   - 理想のネオンより弱そうに見えないようにする（ネオンは崩れた進化、Dは正しい進化）。
8. **喜怒哀楽サンプル：**
   - 顔の文字「理想」が中央からずれている → 丸枠の正中央に置く。
   - 吹き出しのサイズと位置が不自然 → 全表情で同じサイズ・同じ位置（頭の右上に固定）。中の絵文字だけ変える。

あわせて、頭身と全体のスケールは10体とも同じにする（とくにD）。結束3人のポーズは完全に同期する。理想のネオン柄そのものは変えない。

---

## 4. Geminiに貼るプロンプト

先に共通ブロックを貼り、そのあとキャラ別の行を1体ずつ足して生成する。並び絵と表情見本は、10体が揃ってから共通ブロック＋該当行で生成する。参考画像として `current/` の該当ファイルを一緒に渡してよい。ただし課題は現状のまま残さない。理想（09）だけはネオンデザインを維持する。

### 4-1. 共通ブロック

```
Children's book character design, full-body chibi, clean cel-shaded outlines, cream or off-white background, front or slight three-quarter view.

Series: 人生攻略バグ図鑑. Ten characters personify institutional SYSTEMS, not believers. Never label any religion as evil, darkness, light, or good. Kid-readable. No sacred symbols (cross, torii, crescent, halo, religious statues). No offering box. No geta. No one-point motifs on the T-shirt (no scales, bells, mirrors, glass badges, rulebook badges). The T-shirt carries ONLY a system-name tag.

BODY is human. HEAD is an object. All ten characters share the SAME head-to-body proportion and the SAME overall scale. Do not make 設計 (D) larger, smaller, or shorter than the others.

FACE: a white circle with a thin black outline, the same size on all ten, centered on the head. Inside it, a category word in bold Japanese gothic (Noto Sans CJK Bold or equivalent), the SAME font and size for everyone, perfectly centered in the circle (no vertical or horizontal drift): 規律 / 祈り / 理想 / 結束 / 設計.

NAME TAG: a white rounded rectangle with black Japanese text, the system name only. Place it at the same spot on every chest (horizontal center, same height, just above the solar plexus). Use the SAME badge size for all ten, including two-line names.

FOOTWEAR: sneakers on everyone. BOTTOMS: shorts on everyone (no hakama, no skirts as the main bottom).

Clothing is a type-colored print T-shirt, plus an upper-body attire accent where specified (kesa sash, kariginu-like shoulder robe, clerical collar and cape, turban, sari, hanfu collar, cyber raglan accents).

Emotions are NEVER shown by changing the face text. Face text stays fixed. Emotion is only an emoji inside a 🗨️-style speech bubble. When drawing expressions, the bubble must be the SAME size and the SAME position (upper right of the head) in every panel; only the emoji changes.

Color codes:
- 規律 (Rock): ochre brown #B8A038
- 祈り (Grass): green #78C850
- 理想 (Grass+Psychic+Dark): neon clash of green #78C850, pink #F85888, black #705848
- 結束 (Bug+Rock): yellow-green #A8B820 + brown #B8A038
- 設計 (Steel+Dragon): steel gray #B8B8D0 + blue-purple #7038F8, with red and blue raglan accents

Do not paint fire, flame beams, or red bezels on 設計. Do not draw any eyes on 設計's head.
```

### 4-2. キャラ別（共通ブロックの直後に足す）

**01 ハンムラビ法典**（出力：`01_ハンムラビ法典.png`、864×1152。参考：`current/01_ハンムラビ法典.png`）

```
Character 01 ハンムラビ法典, role: immediate-retaliation class representative. Head: a clay stele carved with cuneiform. Place an OLD balance scale in the LOWER half of the stele so the beam, pans, and stand are fully visible and NOT covered by the central white circle. The circle stays centered and reads 規律. Ochre-brown T-shirt #B8A038, brown shorts, brown-and-white sneakers. Name tag: ハンムラビ法典 (two lines allowed, same badge size as everyone). Pose: both hands on hips. No scale on the shirt or shoes.
```

**02 近代刑法**（出力：`02_近代刑法.png`、864×1152。参考：`current/02_近代刑法.png`）

```
Character 02 近代刑法, role: procedure class representative, the "younger sibling" of ハンムラビ. Head: a thick law-book (六法全書). Sticky notes on the TOP and RIGHT edges only, never on the left spine. On the LOWER half of the cover, a NEW, cleaner, more geometric balance scale (sibling of the old scale) plus title rules, fully visible, NOT hidden by the central circle. The circle stays centered and reads 規律. The cover must clearly read as a book, not a blank slab. Same ochre-brown T-shirt, brown shorts, brown-and-white sneakers. Name tag: 近代刑法. Pose: one hand open in a presenting gesture, the other arm down. No scale icon on the shirt.
```

**03 仏教**（出力：`03_仏教.png`、864×1152。参考：`current/03_仏教.png`）

```
Character 03 仏教, role: deferral. Head: a real Japanese temple bell (梵鐘 / bonsho). Keep the true bell silhouette: hanging loop at the top, rows of bosses (乳), a cylindrical body that flares at the rim. Do NOT squash the bell into a sphere to fit the face circle. The centered circle reads 祈り. Green T-shirt #78C850 with a kesa-like sash over one shoulder, green shorts, sneakers. Name tag: 仏教. Pose: both arms relaxed at the sides (the quietest of the 祈り trio). No bell or wooden-fish icon on the shirt.
```

**04 神道**（出力：`04_神道.png`、864×1152。参考：`current/04_神道.png`）

```
Character 04 神道, role: atmosphere / reset. Head: a round mirror with shimenawa rope and shide paper streamers on the upper rim. Centered circle reads 祈り. No offering box, no torii. Green T-shirt #78C850 with an UPPER-BODY attire accent: a white kariginu-like shoulder robe or white sash over the T (same layer as the Buddhist kesa and the Christian cape). BOTTOMS are green shorts, matching the others. Do NOT use white hakama. Sneakers, not geta. Name tag: 神道, same size and position as everyone. Pose: one hand raised in a wave (the most open pose of the 祈り trio).
```

**05 キリスト教**（出力：`05_キリスト教.png`、864×1152。参考：`current/05_キリスト教.png`）

```
Character 05 キリスト教, role: unconditional healer. Head: an arched stained-glass window. Make it clearly readable as stained glass: luminous, jewel-like, gorgeous and clear, with light shining through gem colors (ruby, sapphire, emerald, amber) and dark lead cames. A few large panes, abstract only. No cross, no human figures, no halo. Do not use muddy brown or dull olive flat paint. Do not make a chaotic primary-color logo. Centered circle reads 祈り. Green T-shirt #78C850 with a clerical collar and a short shoulder cape, green shorts, white or green-tinted sneakers. Name tag: キリスト教. Pose: one hand offered forward, the other on the hip. No glass motif on the shirt.
```

**06 イスラム教**（出力：`06_イスラム教.png`、864×1152。参考：`current/06_イスラム教.png`）

```
Character 06 イスラム教, role: rule-keeper of the 結束 trio. Head outer silhouette MUST be a REGULAR HEXAGON (one honeycomb cell), NOT an octagon. The surface is tiled with hexagonal honeycomb cells in yellow-green #A8B820 and brown #B8A038. A turban is wrapped around the hex head; the outer shape remains hexagonal. No crescent. Centered circle reads 結束. Matching honeycomb-camo T-shirt, yellow-green shorts, yellow-green and white sneakers. No vest. Name tag: イスラム教, same position as everyone. Pose: BOTH hands on hips, feet planted the same way as 07 and 08 (the trio is perfectly synchronized; only the turban distinguishes this one).
```

**07 ヒンドゥー教**（出力：`07_ヒンドゥー教.png`、864×1152。参考：`current/07_ヒンドゥー教.png`）

```
Character 07 ヒンドゥー教, role: seat-order keeper of the 結束 trio. Head outer silhouette MUST be a REGULAR HEXAGON, not an octagon, tiled with the same honeycomb cells. Centered circle reads 結束. Same honeycomb-camo T-shirt, with a sari drape over one shoulder (orange and red). Yellow-green shorts, yellow-green and white sneakers. Name tag: ヒンドゥー教, SAME height and size as the other nine (do not place it higher). Pose: perfectly synchronized with 06 and 08, both hands on hips, same stance. The sari must not break the shared pose. No seat-ticket or rank stripe icons.
```

**08 儒教**（出力：`08_儒教.png`、864×1152。参考：`current/08_儒教.png`）

```
Character 08 儒教, role: seniority keeper of the 結束 trio. Head outer silhouette MUST be a REGULAR HEXAGON, not an octagon, tiled with the same honeycomb cells. Centered circle reads 結束. Same honeycomb-camo T-shirt with a hanfu-style crossed collar at the neckline. Yellow-green shorts, yellow-green and white sneakers. Name tag: 儒教, same position and size. Pose: perfectly synchronized with 06 and 07, both hands on hips, same stance. No tree-ring or "senpai" armband.
```

**09 現代リベラル**（出力：`09_現代リベラル.png`、864×1152。参考：`current/09_現代リベラル.png`）

```
Character 09 現代リベラル, role: "everyone get along" committee. KEEP the current neon design: a round balloon head covered in clashing, loud, tasteless neon patterns (hot pink, lime, purple stripes, dots, zigzags). This is the most complete design in the set; do not redesign the patterns, colors, or balloon shape. Do not add dirt or ugly distortion. Centered circle reads 理想, text perfectly centered. Same neon-clash T-shirt and shorts, neon sneakers. Name tag: 現代リベラル (two lines allowed), moved only if needed so it matches the UNIFIED tag position and size. Pose: both arms wide open. This neon look is the CORRUPTED evolution of the round-head line (like SkullGreymon). Leave it as is. The true evolution is character 10.
```

**10 D 次世代設計**（出力：`10_D次世代設計.png`、864×1152。参考：`current/10_D次世代設計.png`）

```
Character 10 D 次世代設計, role: designer / "voice of the future". This is the TRUE evolution of the same round-head line as 09 (like MetalGreymon). 09's neon is the corrupted evolution (like SkullGreymon). D must look STRONGER and more complete than the neon, not weaker or plainer.

Head: a steel-armored sphere, same size as the other heads (same head-to-body ratio as all nine others). Clean metal plates and seams. Fluorescent glowing circuits in cyan to blue-purple, light-emitting, cyber, clearly lit (electroluminescent). Centered circle reads 設計, text perfectly centered. Do NOT draw any eyes, not even a faint circuit eye beside the text. No flames, no fire beams, no red bezels.

Body: a cyber raglan T-shirt, steel-gray torso #B8B8D0, sleeves and trim in glowing dragon-accent red and blue so Steel+Dragon is obvious. Gray shorts, steel-gray or blue-tinted sneakers. Name tag: D 次世代設計, unified position and size. Pose: arms at the sides, standing straight. Same overall scale as the other nine. No neon clash patterns on D; the glow is clean metal light, not loud neon.
```

**00 並び絵**（出力：`00_lineup.png`、2745×1950。参考：`current/00_lineup.png`）

```
A lineup of all ten characters in two rows of five, same head-to-body proportion and same scale, cream background. Title: 人生攻略バグ図鑑 9システム＋設計. Top row, left to right: ハンムラビ法典, 近代刑法, 仏教, 神道, キリスト教. Bottom row, left to right: イスラム教, ヒンドゥー教, 儒教, 現代リベラル, D 次世代設計. Category labels above each: 規律, 規律, 祈り, 祈り, 祈り / 結束, 結束, 結束, 理想, 設計. Use the revised designs from the individual prompts above (visible scales, hexagonal 結束 heads, Shinto shorts plus upper robe, clear stained glass, no eyes on D, fluorescent cyber D that looks stronger than neon, unified name-tag positions). The 祈り trio have individual poses. The 結束 trio share one synchronized pose.
```

**11 理想の表情サンプル**（出力：`11_理想_表情サンプル.png`。参考：`current/11_理想_表情サンプル.png`）

```
A 2x2 expression sheet of character 09 現代リベラル only, keeping the existing neon balloon-and-outfit design unchanged. Title: 理想の表情（喜怒哀楽）— 面の字は固定、吹き出しの絵文字で出す. Four panels: 喜, 怒, 哀, 楽. In EVERY panel the face text 理想 is perfectly centered in the white circle (no offset). A 🗨️-style speech bubble sits at the SAME size and the SAME position in all four panels (upper right of the head). Only the emoji inside changes: ☺️ for 喜, 😠 for 怒, 😢 for 哀, 😆 for 楽. Arms stay wide open. Name tag 現代リベラル stays at the unified chest position. Do not change the face text to show emotion.
```

### 4-3. 納品物

| ファイル | 内容 | サイズの目安 |
| :--- | :--- | :--- |
| `01_ハンムラビ法典.png` 〜 `10_D次世代設計.png` | 各体の全身（背景クリームまたは白） | 864×1152 |
| `00_lineup.png` | 10体の並び（2段×5） | 2745×1950 |
| `11_理想_表情サンプル.png` | 理想の喜怒哀楽（2×2） | 現行に近い縦位置（約1070×1476でも可） |

10体の頭身・名札位置・丸枠・字体が揃っていること、第3章の課題がすべて閉じていることを納品の条件とする。
