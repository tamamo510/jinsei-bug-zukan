# -*- coding: utf-8 -*-
import sys, re, importlib, glob, os
HERE=os.path.dirname(os.path.abspath(__file__))
REPO=os.path.abspath(os.path.join(HERE,'..','..'))  # リポジトリのルート
SYS=[ # no, system, nick, role, typeinfo, mark, face, colorword
 (1,"ハンムラビ法典","即決","即決の学級委員","規律（岩）／A・茶","🟫","規律","茶",'A'),
 (2,"近代刑法","手続","手続の学級委員","規律（岩）／A・茶","🟫","規律","茶",'A'),
 (3,"仏教","先送り","先送り係","祈り（草）／B・緑","🟩","祈り","緑",'B'),
 (4,"神道","空気","空気係","祈り（草）／B・緑","🟩","祈り","緑",'B'),
 (5,"キリスト教","保健","保健係","祈り（草）／B・緑","🟩","祈り","緑",'B'),
 (6,"イスラム教","掟","掟係","結束（虫＋岩）／C・黄緑＋茶","🟨","結束","黄緑＋茶",'C'),
 (7,"ヒンドゥー教","席次","席次係","結束（虫＋岩）／C・黄緑＋茶","🟨","結束","黄緑＋茶",'C'),
 (8,"儒教","年功","年功係","結束（虫＋岩）／C・黄緑＋茶","🟨","結束","黄緑＋茶",'C'),
 (9,"現代リベラル","仲良く","みんな仲良く委員","理想（草＋エスパー＋悪）／独立枠・緑＋ピンク＋黒","🩷","理想","緑＋ピンク＋黒",'L'),
]
NICK={s[2]:s for s in SYS}; BYNAME={s[1]:s for s in SYS}
NICK['声']=(0,"未来の声","声","未来の声","設計D","🎙️","","",'N')
MULT={"虫":{"A":1,"B":2,"L":8,"C":1,"D":.5},"鋼":{"A":2,"B":1,"L":1,"C":2,"D":.5},"炎":{"A":.5,"B":2,"L":2,"C":1,"D":1}}
AXES={"虫":[1,5],"鋼":[4],"炎":[3]}
AXN="①②③④⑤"
def cap(m): return 0 if m>=4 else (1 if m>=2 else 2)
def fm(m): return ("%g"%m)
def caps_for(cat,atk):
    c=[2]*5
    for a in atk:
        for ax in AXES[a]: c[ax-1]=min(c[ax-1],cap(MULT[a][cat]))
    return c
def captext(cat,atk):
    parts=[]
    for a in atk:
        m=MULT[a][cat]; ax="".join(AXN[x-1] for x in AXES[a])
        if m>=2: parts.append("%s%s倍。%sは最大%d"%(a,fm(m),ax,cap(m)))
        elif m==1: parts.append("%sは等倍。上限なし"%a)
        else: parts.append("%s%s倍。上限なし"%(a,fm(m)))
    t="；".join(parts)
    if cat=='L' and '虫' in atk: t+="。加えて、天敵（虫8倍）の結束を擁護して防御を外す"
    return t
def spoken_len(lines):
    t=0
    for l in lines:
        m=re.search(r'「(.*)」\s*$',l)
        t+=len(m.group(1)) if m else 0
    return t
def gen(E, nxt):
    n=E['n']; N="%03d"%n
    atk=E['atk']; rows=E['rows']
    # validate
    for i,(st,out,dg,ln,em) in enumerate(rows):
        s=SYS[i]; cs=caps_for(s[8],atk)
        assert len(dg)==5,(n,i)
        for k in range(5):
            assert int(dg[k])<=cs[k],"cap violation ep%d row%d axis%d"%(n,i+1,k+1)
    dg_d=E['d'][2]
    L=[]
    title=E['title']
    L.append("# 【第%sの煩悩 / 108】%s"%(N,title)); L.append("")
    L.append("## 0. 動画メタ"); 
    L.append("- 想定尺：__DUR__（3〜5分）")
    L.append("- 今回の盤面の攻撃タイプ：%s（%s）"%("＋".join(atk),E['atk_why']))
    L.append("- 使うキャラ：9ロール全員（順番に登場）、進行は未来の声（設計Dの声とシルエットのみ）。第2幕の主役：%s"%"と".join(E['act2']['who']))
    L.append("- 共通仕様：`design/script_common.md`（色・記法・画像プロンプト共通ブロック）")
    L.append("- サムネ案：大きな題字『%s』。左右に第2幕の2体、背景に利得表の2×2マス。区分帯は茶・緑・黄緑＋茶・緑＋ピンク＋黒の4色。"%E['trans'])
    L.append("")
    L.append("## 1. 今回の課題（問題提起）"); L.append("- テーマ："+E['theme']); L.append("- 子ども向けの一言："+E['kid']); L.append("")
    L.append("## 2. ゲーム理論の武器（客観的事実・定義）")
    L.append("- 学習項目："+E['term']); L.append("- わかりやすい翻訳タイトル："+E['trans']); L.append("- 定理・モデルの厳密な定義："+E['defn']); L.append("")
    L.append("## 3. 9システム比較シミュレーション（数理分析）")
    L.append("- 採点は規範の気持ちではなく、仕組みとして回したときの結果である（設計書 第5章）。")
    axs=sorted({x for a in atk for x in AXES[a]})
    L.append("- 盤面：%s"%E['board'])
    L.append("- 盤面の攻撃側タイプ：%s"%"＋".join(atk))
    L.append("- 関連する軸（タイプ上限の対象）："+"、".join("%s%s"%(a,"".join(AXN[x-1] for x in AXES[a])) for a in atk))
    L.append("")
    L.append("| No. | システム（ロール・タイプ／カテゴリ・色） | 盤面での選択（戦略） | シミュレーション結果（均衡・帰結） | ①発生 | ②回復 | ③やり得 | ④穴・更新 | ⑤再現性 | タイプ上限 | 合計 (/10) |")
    L.append("| :-: | :--- | :--- | :--- | :-: | :-: | :-: | :-: | :-: | :--- | :-: |")
    tot=[]
    for i,(st,out,dg,ln,em) in enumerate(rows):
        s=SYS[i]; t=sum(int(c) for c in dg); tot.append(t)
        L.append("| %d | %s（%s【%s】） | %s | %s | %s | %s | %s | %s | %s | %s | %d |"%(s[0],s[1],s[3],s[4],st,out,dg[0],dg[1],dg[2],dg[3],dg[4],captext(s[8],atk),t))
    dt=sum(int(c) for c in dg_d)
    dcap="；".join("%s%s倍。上限なし"%(a,fm(MULT[a]['D'])) for a in atk)
    L.append("| 参考 | D 設計（鋼＋ドラゴン／鋼灰＋青紫） | %s | %s | %s | %s | %s | %s | %s | %s | %d |"%(E['d'][0],E['d'][1],dg_d[0],dg_d[1],dg_d[2],dg_d[3],dg_d[4],dcap,dt))
    L.append(""); L.append("（Dの行は参考。同じ盤面に置いた場合の点数。第1部の9システムの順位には混ぜない。使うプロトコル：%s）"%E['d'][3]); L.append("")
    L.append("## 4. 分析のまとめ（構造的欠陥の特定）")
    L.append("- どの前提条件が崩れたときに機能不全が起きるか："+E['brk'])
    ta="今回の攻撃タイプ%s。"%"＋".join(atk)+"".join({"虫":"虫は草（祈り）に2倍、理想に8倍、規律と結束には等倍。","鋼":"鋼は岩（規律）と結束に2倍。祈りと理想には等倍。","炎":"炎は草（祈り）と理想に2倍、規律に0.5倍、結束に等倍。"}[a] for a in atk)
    L.append("- タイプ相性（虫→草・リベラル8倍、鋼→岩・結束、炎→草・リベラル）の観点での特記事項："+ta+E['tnote'])
    L.append("- 点数の読み方："+E['read']); L.append("")
    L.append("## 5. 実生活での見抜き方と2つのカウンターフレーズ")
    L.append("- **見抜き方のサイン（「今この理論だ！」の合図）：**"+E['sign'])
    L.append("- **パターンA【実生活（学校・家庭）】：**"+E['cA'][0]+"「"+E['cA'][1]+"」")
    L.append("- **パターンB【ネット・SNS（掲示板レスバ）】：**"+E['cB'][0]+"「"+E['cB'][1]+"」"); L.append("")
    # ---- script
    S=[]; sp=[]
    def V(x): S.append(x); sp.append(x)
    def q(t): return t.replace("「","『").replace("」","』")
    def say(spk,emo,txt):
        s=NICK[spk]; V("%s %s 🗨️%s「%s」"%(s[5],s[2],emo,q(txt)))
    def narr(t): V("🎙️ 未来の声：「%s」"%q(t))
    S.append("## 6. 動画台本（フル）"); S.append("")
    S.append("### 【第1幕】攻略アイテムの獲得（約30秒）")
    S.append("🎬 暗転から、鋼灰の輪郭（未来の声）が青紫の回路光とともに現れる。背景に題字。")
    narr("先人の失敗データから学ぶ人生攻略。今日の武器は『%s』。意味は『%s』です。"%(E['term'],E['trans']))
    S.append("📺 題字：「第%s回　%s」（正式用語は小さく、翻訳タイトルを大きく）"%(N,E['trans']))
    narr(E['kid'])
    narr("今日の盤面の攻撃タイプは%s。%s"%("＋".join(atk),"".join({"虫":"虫は祈りに2倍、理想に8倍です。","鋼":"鋼は規律と結束に2倍です。","炎":"炎は祈りと理想に2倍です。"}[a] for a in atk)))
    S.append("🖼️ 共通ブロック＋「題字カード。未来の声の鋼灰のシルエットが中央、背後に青紫の回路光。下に『%s』の大きな文字。」"%E['trans'])
    S.append("")
    A2=E['act2']
    S.append("### 【第2幕】仕様（バグ）の証明（約60秒）")
    S.append("🎬 %s"%A2['scene'])
    narr("HPとコインの足し算引き算で、仕組みを確かめます。主役は、%sと%sです。"%tuple(A2['who']))
    for st in A2['steps']:
        if isinstance(st,tuple) and st[0]=='L': say(st[1],st[2],st[3])
        else:
            narr(st[0]); S.append("📺 "+st[1])
    narr(A2['conc'])
    S.append("🖼️ 共通ブロック＋「%s」"%A2['img'])
    S.append("")
    S.append("### 【第3幕】温故知新：9ロールのルート分岐（約2分）")
    S.append("🎬 9人が横一列に並び、点数ボードが各自の頭上に出る。1番から順に1人ずつ前に出る。")
    narr("同じ盤面に、9人を並べます。点数は5つの軸、各0〜2点、合計10点。盤面は、%s"%E['board'])
    for i,(st,out,dg,ln,em) in enumerate(rows):
        s=SYS[i]; t=tot[i]
        narr("%d番、%s。%s。%s。%d点。"%(s[0],s[1],st,out,t))
        S.append("📺 %s %s（%s）：%s・%s"%(s[5],s[6],s[4].split('／')[0].split('（')[1].rstrip('）') if '（' in s[4].split('／')[0] else '',s[7],s[1]))
        say(s[2],em,ln)
        S.append("📺 %s %s／①%s ②%s ③%s ④%s ⑤%s＝%d点／%s"%(s[5],s[1],dg[0],dg[1],dg[2],dg[3],dg[4],t,captext(s[8],atk).split('。加えて')[0]))
        S.append("🖼️ 共通ブロック＋キャラ画像ブロック（%s）＋「%s」"%(s[1],("%s。%sが実行する場面。吹き出しは%s。"%(st,s[1],em))))
    narr("参考として、設計を同じ盤面に置きます。%s。%s。%d点。順位には入れません。"%(E['d'][0],E['d'][1],dt))
    S.append("📺 🔷 参考行：設計（シルエット）①%s ②%s ③%s ④%s ⑤%s＝%d点（順位に入れない／使うプロトコル：%s）"%(dg_d[0],dg_d[1],dg_d[2],dg_d[3],dg_d[4],dt,E['d'][3]))
    S.append("🖼️ 共通ブロック＋「9人が並ぶ盤面の俯瞰。右端に鋼灰のシルエットだけの参考枠。9人の頭上に点数ボード（合計点）。」")
    best=max(range(9),key=lambda i:tot[i]); worst=min(range(9),key=lambda i:tot[i])
    narr("今日の最高は%s（%d点）、最低は%s（%d点）。"%(SYS[best][1],tot[best],SYS[worst][1],tot[worst])+E['mid'])
    S.append("")
    S.append("### 【第4幕】見抜き方のサイン（約40秒）")
    S.append("🎬 学校の教室とSNSの画面が左右に並ぶ。サインの言葉が点滅する。")
    narr("崩れる前提は、これです。"+E['brk'])
    narr("見抜き方のサイン。"+E['sign'])
    S.append("📺 合図：「あ、これ今、%s理論だ！」"%E['short'])
    S.append("🖼️ 共通ブロック＋「教室の1コマ（先生と児童）と、スマホの掲示板画面の2分割。サインの言葉が吹き出しに出る。聖なる記号は描かない。」")
    S.append("")
    S.append("### 【第5幕】実践！詰みルートを回避する2つのカウンターフレーズ（約40秒）")
    narr("パターンA、実生活編。場面は、%s。言い返す一言は、"%E['cA'][0].rstrip("。")+"「%s」"%E['cA'][1]); S.append("📺 🟢パターンA【学校・家庭】「%s」"%E['cA'][1])
    narr("パターンB、ネット・SNS編。場面は、%s。一撃で終わらせる一言は、"%E['cB'][0].rstrip("。")+"「%s」"%E['cB'][1]); S.append("📺 🔵パターンB【ネット・SNS】「%s」"%E['cB'][1])
    S.append("🖼️ 共通ブロック＋「パターンA：子どもと大人の対面。パターンB：掲示板風のコメント欄に1行の返信。どちらも文字が大きく読める。」")
    S.append("")
    S.append("### 【第6幕】まとめと次回（約20秒）")
    narr("復習です。今日の武器は『%s』、つまり『%s』。見抜き方のサインと、AとBの2つのフレーズで、詰みルートは避けられます。全採点データと図解は、サイトとリポジトリにまとまっています。"%(E['term'].split('（')[0],E['trans']))
    narr("これは気持ちじゃなく、仕組みの結果です。"+nxt)
    S.append("📺 次回予告：%s／採点データはサイトとリポジトリ"%nxt)
    S.append("🖼️ 共通ブロック＋「9人の集合カット。未来の声のシルエットが手を振る。下に次回予告の帯。」")
    S.append("")
    ch=spoken_len(sp)
    dur=ch/6.0
    S.append("想定尺：読み上げ約%d字 ÷ 6字/秒 ＝ 約%d分%02d秒。"%(ch,int(dur//60),int(dur%60)))
    out="\n".join(L+S)+"\n"
    out=out.replace("__DUR__","約%d分%02d秒（読み上げ約%d字）"%(int(dur//60),int(dur%60),ch))
    return out,tot,dt,ch
