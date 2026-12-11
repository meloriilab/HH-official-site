import re
# -*- coding: utf-8 -*-
"""トップページを組み立てる道具。

使い方:  python3 tools/build_top.py
書き出すもの:  public/index.html / public/css/style.css / public/js/main.js

中身（曲・ユニット・メンバー・お知らせ・リンク）は、このファイルの「中身」の欄だけを書きかえて、
もう一度実行する。public/ の3つのファイルは直接書きかえない（次の実行で上書きされる）。
"""
import os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "public")

# ───────── 中身 ─────────
YT_CH = "https://www.youtube.com/channel/UCV7MPR0MRoOkYt-dht88Gww"
YT_MV = "https://youtu.be/IlpEetoUMso"
XURL = "https://x.com/humminghearts_x"
def rb(b, r): return f"<ruby>{b}<rt>{r}</rt></ruby>" if r else b

CHARS = [("TRT01","trt01","川瀬","帝翔","かわせ","みこと","#23989E"),("TRT02","trt02","目代","煎之介","めじろ","せんのすけ","#8E9334"),("TRT03","trt03","燕谷","航","つばめや","わたる","#C9432E"),
         ("NCT01","nct01","月嶺","隼瞳","つきみね","はやと","#9C8E5E"),("NCT02","nct02","月嶺","有智","つきみね","あると","#835E41"),
         ("PRS01","prs01","三条","羽響","さんじょう","うきょう","#0D86C8"),("PRS02","prs02","若本","セイン","わかもと","","#EEF27E"),
         ("BLC01","blc01","烏丸","蓮司","からすま","れんじ","#473548"),("BLC02","blc02","笠木","涼佑","かさぎ","りょうすけ","#2B83AA"),("BLC03","blc03","筧","傑","かけい","すぐる","#1E9BD0"),
         ("ORB01","orb01","紅","ましろ","くれない","","#E3426A"),("ORB02","orb02","菊井","律","きくい","ただし","#C9CBB0"),("ORB04","orb04","日滝","ジョウ","ひたき","","#E28126"),("ORB03","orb03","日滝","ルイ","ひたき","","#2A79C3")]   # ジョウが兄なので、ジョウ→ルイの順（Kさん 2026-11-15）
UNITS = [("01","trt","TRT","トリアティーク","","日本の身近な野鳥 × 和ロック","#23989E",3),
         ("02","nct","NCT","NocturnalFizz","ノクターナルフィズ","猛禽兄弟 × ジャズ","#B08A3E",2),
         ("03","prs","PRS","Prisméa","プリズメア","シティポップ・デュオ","#0D86C8",2),
         ("04","blc","BLC","Blackveil Harmonic","ブラックヴェイル・ハーモニック","カラスたちの宴 × ロック","#5B4560",3),
         ("05","orb","ORB","ORYBIA","オリビア","14歳、地元アイドル四人組","#E3426A",4),
         ("06","wgo","WGO","Winged Oath","ウィングド・オウス","誓いの五人組","#3C5A7A",5)]
# 曲の一覧（新しいものを上に）: (番号, ユニット, 曲名, ふりがな, ユニット名)
# ジャケットの絵は images/jacket/<ユニット番号>-<そのユニットの何曲目か>.webp（題名なし版は _notitle 付き）
JK = {"005":"03-02","004":"03-01","003":"04-01","002":"02-01","001":"01-01"}   # 題名入りの正式なジャケット（題名なし版は _notitle。月日の奏の題名なし版は未着）
RELS = [("004","prs","月日の奏","つきひのかなで","Prisméa"),("003","blc","Rule the Darkness","","Blackveil Harmonic"),("005","prs","Midnight Mirage","","Prisméa"),("002","nct","宵の翼","よいのつばさ","NocturnalFizz"),("001","trt","薄紅梅","うすこうばい","トリアティーク")]   # 並び順＝YouTubeでMVを公開した日の新しい順（Kさんの回答 2026-11-14。日付は CRED）

# お知らせ（新しいものを上に）: (日付, 札, 本文)。札は MV / MUSIC / INFO のどれか
NEWS = [("2026.12.12","INFO","公式サイトOpen")]
NEWS_X = "最新情報は公式Xでお知らせしています"   # 2026-12-11 スマホ点検：サイトの更新は続けにくいので、最新情報はXへ（Kさんの方針）。お知らせの下からXへ行けるように   # Kさんの回答（2026-11-14）：今のところこの1件だけ。日付は公開日（2026-11-28 Kさん：公開を 12/12 に変更）
# ピックアップ曲（RELS の先頭の番号で選ぶ）と、その公開日。扉の紋章・ユニット名は、選んだ曲のユニットに自動で変わる
# (ユニット, 曲名, ふりがな, 公開日, MVのアドレス)。わからない欄は空（空なら画面に出さない）
PICK = ("prs", "月日の奏", "つきひのかなで", "", YT_MV)
# 曲ごとのMVのアドレス。わかっているものだけ（無い曲は YouTube のチャンネルへ送る。ボタンの名前はどれも MV）
MV = {"004": YT_MV, "003": "https://youtu.be/2K_apMZ29IU", "002": "https://youtu.be/Juhtev74lgU", "001": "https://youtu.be/gt1lyf8tnD0", "005": "https://youtu.be/Qr1X9lWdtyc"}
# 気分の言葉（Kさんが決めた10個。2026-11-15「曲のムードタグ案を出す」スレッド）と、曲ごとの気分（同スレッドの案B。1曲に複数可）
MOODS = ["朝イチ","気合い注入","踊りたい","お祭り","移動中","ほっと一息","夜ふかし","眠る前","泣きたい夜","君を想う"]
# ジャケットにカーソルを乗せたときに出す内容: 番号 -> (リリース日, 作詞, 作曲)。わからない欄は空（空の行は画面に出さない）
# 作詞・作曲・日付はスタッフ用ツールの書き出し（2026-11-13）から。リリース日は「ショートMV公開」の日を仮に使用（どの日を出すかは未確定）
CRED = {"001":("2026.08.12","川瀬帝翔","燕谷航"),"002":("2026.08.22","月嶺隼瞳","月嶺隼瞳"),"003":("2026.09.25","烏丸蓮司","筧傑"),"004":("2026.10.16","三条羽響","三条羽響"),"005":("2026.09.11","若本セイン","三条羽響")}
def jo(n):
    # 見出しは英字の斜体（Release / Lyrics / Music）、日付は英字、名前は明朝。作詞と作曲が同じ人なら1つにまとめる
    d, ly, mu = CRED.get(n, ("", "", ""))
    who = [("Lyrics &amp; Music", ly)] if ly and ly == mu else [(l, v) for l, v in (("Lyrics", ly), ("Music", mu)) if v]
    rows = (f'<span class="jo-d"><i>Release</i>{d}</span>' if d else "") + (f'<span class="jo-n">{"".join(f"<span><i>{l}</i>{v}</span>" for l, v in who)}</span>' if who else "")
    # 再生ボタンは、クレジットの帯を除いた残りの高さの真ん中に置く（.jo が縦に並べ、.jo-a が残りを全部使う）
    return f'<span class="jo"><span class="jo-a"><i class="jo-p" aria-hidden="true"></i></span>' + (f'<span class="jo-c">{rows}</span>' if rows else "") + '</span>'
MOOD = {"001":["君を想う"],"002":["夜ふかし"],"003":["気合い注入"],"004":["朝イチ","眠る前"],"005":["踊りたい","夜ふかし"]}
def used_moods(): return [m for m in MOODS if any(m in v for v in MOOD.values())]   # 曲が1つも無い気分は出さない
TRY = "Listen"   # プレイヤーを開くボタンの名前（ログイン中はフルで流れるので「試聴」とは書かない）
def tid(n): return SPT[n].rsplit("/",1)[1] if n in SPT else ""   # Spotify の曲番号（試聴のプレイヤー用）
def moods_nav(pre=""):
    return '<p class="moods">'+f'<a class="md" href="{pre}songs.html">すべて</a>'+"".join(f'<a class="md" href="{pre}songs.html?m={m}">{m}</a>' for m in used_moods())+'</p>'
# Spotify のアドレス。未確定のあいだは空にしておく（空ならボタンを出さない）
SPOT = "https://open.spotify.com/intl-ja/artist/5zFSrMpca51dx28SN4MqA7"   # アーティストのページ（TOP用）
# 曲ごとの Spotify のアドレス
SPT = {"004":"https://open.spotify.com/intl-ja/track/09G3RQDDX4gFqODCdNUIdB","003":"https://open.spotify.com/intl-ja/track/5mHORhSCXO1Ee7glWClH6o",
       "002":"https://open.spotify.com/intl-ja/track/12PFLQPl0zbGCJhKa4KWj0","001":"https://open.spotify.com/intl-ja/track/5pJiXLZd6goH98a9wZuSsP",
       "005":"https://open.spotify.com/intl-ja/track/6smsE3EpklyXBSPFZBL2hq"}
# ピックアップ曲の絵（YouTube のサムネイル。読めないときは手元の絵を出す）
YT_THUMB = "https://i.ytimg.com/vi/IlpEetoUMso/hq720.jpg"   # 横長（16:9）で、上下の黒い帯が無い絵
YT_THUMB2 = "https://i.ytimg.com/vi/IlpEetoUMso/mqdefault.jpg"   # 上が読めないときの小さい絵
# 旗に大きな絵を出すユニット（絵がそろっているものだけ。ほかは紋章を出す）
KV = {"trt","nct","blc","prs"}
FONT = "https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,500;1,500&family=Shippori+Mincho+B1:wght@500&family=Zen+Kaku+Gothic+New:wght@400;500&display=swap"
DESC = "鳥のアイドル事務所 Humming Hearts の公式サイト。楽曲とユニット、メンバーを紹介しています。"

# ───────── ここから下は組み立て ─────────
# 画像のファイル名とページ内の行き先には、制作用の記号（TRT など）を使わない
NO = {u: no for no, u, *_ in UNITS}
SLUG = {u: n.lower().replace(" ", "-").replace("é", "e") for no, u, code, n, *_ in UNITS}
SLUG["trt"] = "triattique"   # 表記はカタカナ（公式表記）。アドレスは半角のまま変えない（2026-11-13）
def members_of(u): return [c for c in CHARS if c[1].startswith(u)]
def kn(n):
    # ユニット名がカタカナのとき（公式表記がカタカナのユニット）は、欧文の書体が当たらないので、明朝に切り替える印を付ける
    return f'<span class="kn">{n}</span>' if re.search("[ァ-ヶ]", n) else n
def name(c): return rb(c[2], c[4]) + rb(c[3], c[5])
def fid(c): return f"{NO[c[1][:3]]}-{int(c[1][3:])}"
# 立ち絵のファイル番号は素材フォルダの並び順で、ORYBIA だけ顔アイコンの番号と違う（素材フォルダの対応表どおり）
ART = {"orb01":"05-3","orb02":"05-4","orb03":"05-2","orb04":"05-1"}
def aid(c): return ART.get(c[1], fid(c))
# 個別ページがあるユニットと、メンバーのページの名前（ローマ字。制作用の記号は使わない）
PAGES = {"trt","nct","blc","prs","orb"}
MSLUG = {"trt01":"mikoto-kawase","trt02":"sennosuke-mejiro","trt03":"wataru-tsubameya","nct01":"hayato-tsukimine","nct02":"aruto-tsukimine",
         "blc01":"renji-karasuma","blc02":"ryosuke-kasagi","blc03":"suguru-kakei",
         "prs01":"ukyo-sanjo","prs02":"thane-wakamoto","orb01":"masiro-kurenai","orb02":"tadashi-kikui","orb03":"rui-hitaki","orb04":"jo-hitaki"}
# 公開の範囲（2026-11-18 Kさんの回答 q7：公開は曲のある4ユニットだけ。ORYBIA は公開のときに外し、曲ができたら戻す）
# ここに入れたユニットは、ユニット・メンバーのページを書き出さず、TOP・Birds などの一覧からも外す。元のデータと絵は消さない
LAUNCH_HIDE = {"orb"}
PAGES -= LAUNCH_HIDE
for _k in [k for k in MSLUG if k[:3] in LAUNCH_HIDE]: del MSLUG[_k]
def shown(c): return c[1][:3] not in LAUNCH_HIDE
def uhref(u, pre=""): return f"{pre}units/{SLUG[u]}.html" if u in PAGES else f"{pre or './'}#{SLUG[u]}"
def mhref(c, pre=""): return f"{pre}members/{MSLUG[c[1]]}.html" if c[1] in MSLUG else ""
# ───────── エピソード（曲ごとのメンバーのチャット。文と写真は旧サイトのものをそのまま使う） ─────────
# 中身は tools/episodes.json。ここに番号を足した曲だけ、曲の下に入口「Episode」が出る
import json as _json, os as _os
_PD = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "pages_data.json"), encoding="utf-8"))
BIRDNAME = {c["id"].lower(): c["motif"] for c in _PD["chars"]}
# メンバーの色（名前の札・Episode・★など）は pages_data.json の "pill"。tools/sync_staff.py がスタッフツールの色から決める（決め方はそちらの pill_color）。
# 2026-11-17 Kさんの回答（Q9）：今の札の色のままでよい。メインカラーが黒・灰色に近い人は、サブかアクセントのうち色みのある方を使う
_PILL = {c["id"].lower(): c["pill"] for c in _PD["chars"] if c.get("pill")}
CHARS[:] = [c[:6] + (_PILL.get(c[1], c[6]),) for c in CHARS]
REAL_BIRD = ("01-1", "01-2", "01-3", "02-1", "02-2", "03-1", "03-2", "04-1", "04-2", "04-3", "05-1", "05-2", "05-3", "05-4")   # 本物の絵がある鳥（仮の絵は TOP に出さない）
EP = _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "episodes.json"), encoding="utf-8"))
EP_ON = ["001", "002", "003"]
# スマホの帯で顔が真ん中に来る位置（挿絵ごと。上から何％のところを見せるか）
EP_FY = {"001": 33, "002": 37, "003": 20}   # 003 は 24→20（Kさん 2026-11-18「額から上が切れてるのが気になる」）
# 挿絵に重ねる絵（左・上・幅は、挿絵に対する％。Kさん 2026-11-15：ミコトの吹き出しを煎之介の顔の下あたりに）
EP_OV = {"001": ("talk/01-01-mikoto.webp", 40, 52, 60)}
ESLUG = {"001": "usukoubai", "002": "yoi-no-tsubasa", "003": "rule-the-darkness"}   # アドレス用の名前（制作用の記号は使わない）
def _ch(cid): return next(c for c in CHARS if c[1] == cid)
def _lum(h): return (0.299 * int(h[1:3], 16) + 0.587 * int(h[3:5], 16) + 0.114 * int(h[5:7], 16)) / 255
def ep_btn(n, pre=""):
    """曲の下に出す入口：トークの最初のセリフを、ユニット色の吹き出しで見せる（Kさん 2026-11-16 案A-3）。
    話した人の丸い顔・小さな「Episode」・最初のセリフ（2行まで）・右下の「›」。下線は付けない"""
    if n not in EP_ON: return ""
    first = next(l for l in EP[n]["lines"] if l.get("t"))
    c = _ch(first["w"])
    _, uu, t, k, un = next(r for r in RELS if r[0] == n)
    uc = next(x[6] for x in UNITS if x[1] == uu)
    ut = "#141414" if _lum(uc) > .6 else "#fff"
    line = first["t"].replace("\n", " ")
    return (f'<p class="ep-in" style="--uc:{uc};--ut:{ut}"><button type="button" data-ep="{ESLUG[n]}" aria-label="{t} のエピソードを開く">'
            f'<img src="{pre}images/face/{fid(c)}.webp" alt=""><span class="ep-l">Episode</span><span class="ep-t">{line}</span><span class="ep-a" aria-hidden="true">›</span></button></p>')
def ep_wrap(t):
    """台詞の改行はKさんの改行どおり。1行が吹き出しに収まらないときは、文節の切れ目（「、」の後、助詞の後）でだけ折る（2026-11-15）"""
    def ph(line):
        out, cur = [], ""
        for i, ch in enumerate(line):
            cur += ch
            nx = line[i + 1] if i + 1 < len(line) else ""
            joshi = ch in "をにとがのはへでも" or (ch == "ら" and i and line[i - 1] == "か")
            if joshi and line[max(0, i - 1):i + 2] in ("道の駅", "中の人"):
                joshi = False   # ひとつの言葉の中の「の」（2026-11-18）
            if joshi and i and line[i - 1:i + 1] in ("ひと", "ふた"):
                joshi = False
            if joshi and i and "\u3041" <= line[i - 1] <= "\u309f" and not (i >= 2 and "\u3041" <= line[i - 2] <= "\u309f"):
                joshi = False   # 「ひと回り」の「と」のように、ひらがな1字の後の助詞らしき字では切らない（2026-11-18）   # 「から」の後でも折れる（2026-11-17）
            if ch in "、。！？　 ：" or (joshi and nx and not ("\u3041" <= nx <= "\u309f") and nx not in "、。！？…ー～"):
                out.append(cur); cur = ""
        if cur: out.append(cur)
        # 長いまとまり（10字以上）は、ひらがなの後に漢字・カタカナが始まる所と「…」の後でも折れるようにする（狭い画面ではみ出さないため。2026-11-18）
        def fine(p):
            # 2026-11-18 チェック役の指摘（「見た／目」「お／前」「…／！」）を受けて、切る所を言葉の外側に限った
            if len(p) < 10: return [p]
            hira = lambda c: "\u3041" <= c <= "\u309f"
            kata = lambda c: "\u30a1" <= c <= "\u30fa" or c == "ー"
            kk = lambda c: kata(c) or ("\u4e00" <= c <= "\u9fff")
            def run(j):   # j の直前まで続くひらがなの数
                n = 0
                while j - 1 - n >= 0 and hira(p[j - 1 - n]): n += 1
                return n
            cuts = []
            for j in range(2, len(p)):
                a, b, c0 = p[j - 1], p[j], p[j - 2]
                if b in "…！？!?」』）、。ー～ッ": continue
                if ((a in "をにがはでへや" and kk(c0) and kk(b))
                        or (a in "をは" and kk(c0) and hira(b))
                        or (a == "が" and kata(c0) and hira(b))
                        or (b in "おご" and j + 1 < len(p) and kk(p[j + 1]) and a in "をにがはでへやのと")   # 「にはお返事」「のご質問」
                        or (a in "をにはで" and kk(b) and 2 <= run(j) <= 3 and j - 1 - run(j) >= 0 and kk(p[j - 1 - run(j)]))
                        or (p[j - 2:j] in ("けど", "のは") and run(j) >= 3)
                        or p[max(0, j - 3):j] == "ほうが"
                        or (p[j - 2:j] in ("から", "たら", "なら", "ので") and run(j) >= 2 and not hira(b))
                        or (run(j) >= 3 and a not in "おご" and p[j - 2:j] not in ("ひと", "ふた") and kk(b))
                        or (run(j) >= 2 and kata(b) and b != "ッ")
                        or a == "…"):
                    cuts.append(j)
            res, last = [], 0
            for j in cuts:
                if j - last >= 2 and len(p) - j >= 2: res.append(p[last:j]); last = j
            res.append(p[last:])
            return res
        out = [q for p in out for q in fine(p)]
        if len(out) > 1 and len(out[-1].strip("。、！？!? 　…")) <= 2:   # 最後が「配布」のような2字以下なら前とつなげ、それだけが次の行に落ちないようにする（2026-11-18。「ねぇ…」の「…」も数えない 2026-11-28）
            out[-2:] = [out[-2] + out[-1]]
        return "<wbr>".join(f'<span class="nw">{p}</span>' for p in out)
    return "\n".join(ph(x) for x in t.split("\n"))
def ep_dialogs(inner, pre=""):
    """そのページにある入口のぶんだけ、重ねて開く画面を用意する"""
    out = ""
    for n in EP_ON:
        if f'data-ep="{ESLUG[n]}"' not in inner: continue
        _, u, t, k, un = next(r for r in RELS if r[0] == n)
        uc = next(x[6] for x in UNITS if x[1] == u)
        rows = ""
        for l in EP[n]["lines"]:
            c = _ch(l["w"])
            av = f'<img class="ep-av" src="{pre}images/face/{fid(c)}.webp" alt="">'
            nm = f'<small>{l["n"]}</small>' if l.get("n") else ""
            if l.get("k") == "mv":
                bub = f'<a class="ep-mv" href="{MV.get(n, YT_CH)}"><img src="{pre}images/jacket/{JK[n]}.webp" alt=""><span><i>MV</i>{t}</span></a>'
            elif l.get("k") == "img":
                cap = f'<small>{l["cap"]}</small>' if l.get("cap") else ""
                bub = f'<button class="ep-ph{" pol" if l.get("pol") else ""}" type="button" aria-label="写真を大きく見る"><img src="{pre}images/episode/{l["img"]}" alt="{l.get("cap", "")}">{cap}</button>'
            elif l.get("k") == "lc":   # 作中のお店のカード（実在のリンクではないので、押しても移動しない）
                bub = f'<span class="ep-mv"><img src="{pre}images/episode/{l["img"]}" alt=""><span>{l["t"]}<i>{l["url"]}</i></span></span>'
            else:
                bub = f'<p>{ep_wrap(l["t"])}</p>'
            rows += f'<div class="ep-r{" me" if l["me"] else ""}">{av}<div>{nm}{bub}</div></div>'
        # 話している人の挿絵（旧サイトの Talk の絵。Kさんの指示 2026-11-15）。無い曲は、題名なしのジャケットで代える
        art = f"talk/{JK[n]}.webp" if _os.path.exists(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "..", "public", "images", "talk", f"{JK[n]}.webp")) else f"jacket/{JK[n]}_notitle.webp"
        out += (f'<dialog class="ep" id="ep-{ESLUG[n]}" aria-label="{t} のエピソード" style="--uc:{uc};--ut:{"#141414" if _lum(uc) > .6 else "#fff"}">'
                f'<div class="ep-art" style="--fy:{EP_FY.get(n, 30)}%"><img src="{pre}images/{art}" alt="">'
                + (f'<img class="ep-ov" src="{pre}images/{EP_OV[n][0]}" alt="" style="left:{EP_OV[n][1]}%;top:{EP_OV[n][2]}%;width:{EP_OV[n][3]}%">' if n in EP_OV else "") + '</div>'
                f'<div class="ep-h"><img src="{pre}images/emblem/{NO[u]}.webp" alt=""><div><b>{EP[n]["room"]}</b><small>{t}</small></div>'
                f'<button class="ep-sk" type="button">Skip</button><button class="ep-x" type="button" aria-label="閉じる"></button></div>'
                f'<div class="ep-log" tabindex="0" autofocus>{rows}<p class="ep-end">End</p></div></dialog>')
    return out
def chan(): return f'<p class="row"><a class="btn" href="{YT_CH}">YouTube</a>{spot("btn")}<a class="btn" href="{XURL}">X</a></p>'
def header(pre="", top=True):
    """上の帯とメニュー。pre はトップページへ戻る道（個別ページでは "../"）"""
    # 2026-11-17 直し：Songs・Birds のようにトップと同じ階層のページでは pre が空なので、"#units" がそのページの中を指していた（TOP へ戻れない）。必ず "./" を付ける
    root = pre or "./"
    home = "#" if top else root
    sec = lambda k: f"#{k}" if top else f"{root}#{k}"
    # 丸いボタン：押すとユニットのページへ。カーソルを載せると、そのユニットのメンバー名が下に出る
    def pill(u, n):
        ms = members_of(u)
        rows = "".join(
            f'<a href="{mhref(c,pre)}">{c[2]} {c[3]}</a>' if mhref(c) else f'<span>{c[2]} {c[3]}</span>' for c in ms)
        drop = f'<span class="up-m">{rows}</span>' if ms else ""
        return f'<span class="up"><a class="up-a" href="{uhref(u,pre)}" data-u="{SLUG[u]}">{kn(n)}</a>{drop}</span>'
    upills="".join(pill(u,n) for no,u,code,n,*_ in UNITS if u in PAGES)   # ページがあるユニットだけ（Kさんの回答 2026-11-14）
    return f'''
<div class="prog" aria-hidden="true"><i></i></div>
<header class="hd"><a class="logo" href="{home}"><img src="{pre}images/logo/logo-charcoal.webp" alt="Humming Hearts" width="1502" height="939"></a><nav class="upills" id="upills" aria-label="ユニット">{upills}</nav><button class="uf" type="button" aria-expanded="false" aria-controls="upills">Units</button><nav class="gnav"><a href="{pre}songs.html">Songs</a><a href="{sec("units")}">Units</a><a href="{sec("members")}">Members</a><a href="{pre}birds.html">Birds</a><a href="{sec("news")}">News</a></nav><a class="yt" href="{YT_CH}" aria-label="YouTube"><img class="yt-i" src="{pre}images/youtube-icon.png" alt="" width="34" height="24"></a><button class="sh" type="button" aria-haspopup="true" aria-label="Share" title="Share"><svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true"><path d="M8.3 10.7 15.7 6.3M8.3 13.3l7.4 4.4"/><circle cx="18" cy="5" r="2.6"/><circle cx="6" cy="12" r="2.6"/><circle cx="18" cy="19" r="2.6"/></svg></button><button class="burger" type="button" aria-label="メニュー" aria-expanded="false" aria-controls="menu"><i></i><i></i></button></header>
<div class="menu" id="menu" hidden><nav class="m-nav"><a href="{pre}songs.html">Songs<small>楽曲一覧</small></a><a href="{sec("units")}">Units<small>ユニット</small></a><a href="{sec("members")}">Members<small>メンバー</small></a><a href="{pre}birds.html">Birds<small>野鳥</small></a><a href="{sec("news")}">News<small>お知らせ</small></a></nav>{chan()}</div>'''
def footer(pre=""):
    return f'''<footer class="ft"><p class="logo"><img src="{pre}images/logo/logo-charcoal.webp" alt="Humming Hearts" width="1502" height="939" loading="lazy"></p>{chan()}<p class="ft-l"><a href="{pre}birds.html">Birds</a><a href="{pre}guideline.html">Guideline</a></p><p class="note">キャラクター・楽曲・映像の制作に生成AIを活用しています。</p><p class="note">© Melorii Lab</p></footer>'''
# 見た目と動きのファイルには、作り直すたびに変わる番号を付ける（ブラウザが古いファイルを使い続けて「反映されない」のを防ぐ）
import hashlib as _hl, glob as _gl
VER = _hl.md5(b"".join(open(f, "rb").read() for f in sorted(_gl.glob(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "*.*"))) if f.endswith((".py", ".json")))).hexdigest()[:8]
SITE = "https://humming-hearts.com"   # 共有したときの画像は、完全なアドレスで書く決まり。ドメインをつなぐまでは、確認用のページでは画像が出ない
def page(title, desc, pre, inner, css=(), attrs="", share=None):
    # share … 共有ボタンで送る一言（ページごとに変えられる。決まっていないページは、ページの題名をそのまま送る）
    links="".join(f'<link rel="stylesheet" href="{pre}css/{c}?v={VER}">' for c in ("style.css",)+tuple(css))
    return f'''<!doctype html>
<html lang="ja"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="share" content="{share or title}">
<meta property="og:site_name" content="Humming Hearts"><meta property="og:type" content="website"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="{SITE}/images/og.png"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{pre}favicon.png"><link rel="apple-touch-icon" href="{pre}apple-touch-icon.png">
<meta name="theme-color" content="#FAFAF8">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONT}">
{links}</head><body{attrs}>{inner}{ep_dialogs(inner, pre)}<script src="{pre}js/main.js?v={VER}"></script></body></html>
'''
def lk(n):
    """曲のカードの下のボタン。どのページでも MV・Spotify・Listen の3つ（Kさんの回答 2026-11-14）"""
    t = f'<button type="button" data-try="{tid(n)}" aria-pressed="false">{TRY}</button>' if tid(n) else ""
    return f'<p class="lk"><a href="{MV.get(n,YT_CH)}">MV</a>{spot("",SPT.get(n,""))}{t}</p>'
def spot(cls, url=None):
    url = SPOT if url is None else url
    return f'<a class="{cls}" href="{url}">Spotify</a>' if url else ""

BN_CUT = {"ワカケホンセイインコ": "ワカケ<wbr>ホンセイ<wbr>インコ", "サンコウチョウ": "サンコウ<wbr>チョウ", "ハシボソガラス": "ハシボソ<wbr>ガラス", "ジョウビタキ": "ジョウ<wbr>ビタキ", "キクイタダキ": "キクイ<wbr>タダキ"}   # 鳥の名前が狭い所で折れるときの切れ目（2026-11-18）
def bn_wrap(n): return BN_CUT.get(n, n)
BIRD_COPY = "メンバーのモチーフになった野鳥たち"   # Kさんが決定（2026-11-18）
def body():
    # Mood：ジャケットを5曲ならべ、気分の言葉で選び直せる（Kさんの指示 2026-11-14「リリースとmoodが合体した感じ」）。5曲の選び方と並び順は、開くたびに画面側で変える
    mcards="".join(f'''
      <article class="rel" data-m="{"|".join(MOOD.get(n,[]))}"><a class="ph" href="{MV.get(n,YT_CH)}"><img src="images/jacket/{JK[n]}.webp" alt="{t} のジャケット">{jo(n)}</a>
        <h3>{rb(t,k)}</h3><p class="by">{kn(un)}</p>{lk(n)}{ep_btn(n)}</article>''' for n,u,t,k,un in RELS)
    mpills='<button class="md on" type="button" data-v="" aria-pressed="true">すべて</button>'+"".join(f'<button class="md" type="button" data-v="{m}" aria-pressed="false">{m}</button>' for m in used_moods())
    INK={"nct":"#1B1712"}
    def unit(i,no,u,n,kana,tg,c):
        art=f'<img class="f-art" src="images/unit/{NO[u]}.webp" alt="" data-speed=".12">' if u in KV else f'<img class="f-em" src="images/emblem/{NO[u]}.webp" alt="" data-speed=".12">'
        names="".join(f'<li>{name(m)}</li>' for m in members_of(u)) 
        tag,end,go=(f'a href="{uhref(u)}"',"a",'<span class="f-go">View More</span>') if u in PAGES else ("div","div","")
        return f'''
      <{tag} class="flag{" dark" if u in INK else ""}" id="{SLUG[u]}" data-u="{SLUG[u]}" style="--c:{c};--tx:{INK.get(u,"#fff")}">
        <span class="f-txt"><span class="f-hd"><img class="f-mark" src="images/emblem/{NO[u]}.webp" alt=""><span class="f-name">{kn(n)}</span></span>{f'<span class="f-kana">{kana}</span>' if kana else ""}<span class="f-tag">{tg}</span><ul class="f-mem">{names}</ul>{go}</span>
        <span class="f-pic">{art}</span></{end}>'''
    units="".join(unit(i,no,u,n,kana,tg,c) for i,(no,u,code,n,kana,tg,c,cnt) in enumerate(UNITS) if u in PAGES)   # ページができるまで TOP に載せない（Kさんの回答 2026-11-14）
    def face(c):
        tag,end=(f'a href="{mhref(c)}"',"a") if mhref(c) else ("div","div")
        return f'<{tag} class="mem"><span class="ph"><img src="images/face/{fid(c)}.webp" alt=""></span><span>{name(c)}</span></{end}>'
    mem="".join(face(c) for c in CHARS if shown(c))
    # Birds の帯：絵がある鳥から、開くたびに4羽を選ぶ（画面側で並べ替える。Mood のジャケットと同じ考え方。2026-11-16）
    birds="".join(f'<a class="bd-i" href="{mhref(c)}#bird"><span class="bd-p"><img src="images/bird/face/{aid(c)}.webp" alt="" loading="lazy"></span><span class="bd-n">{bn_wrap(BIRDNAME[c[1]])}</span></a>' for c in CHARS if aid(c) in REAL_BIRD and mhref(c))
    news="".join(f'<li><time>{d}</time><span class="tag">{t}</span><span class="n-t">{x}</span></li>' for d,t,x in NEWS)
    order={"01":CHARS[0:3],"02":CHARS[3:5],"03":CHARS[5:7],"04":CHARS[7:10],"05":CHARS[10:14]}
    def alt(k):
        return next((c[2]+c[3] for c in CHARS if c[1][:3] in NO and aid(c)==k), "")
    # (file, x%, size, bottom as a share of H, layer, scroll speed)
    # 2026-11-19 Kさん：最初の画面は案A（公開する4ユニット・10人の集合絵）。後ろの列＝Prisméa・Blackveil、左の中ほど＝NocturnalFizz（2026-11-19 Kさん：ユニットは分けない）、前＝トリアティーク
    # 大きさ＝列の奥行き×身長（管理ツールの身長。2026-11-23 Kさん：身長表の順に）。同じ列は足もとの高さをそろえる
    # 身長：01-1 172／01-2 162／01-3 175／02-1 178／02-2 182／03-1 171／03-2 173／04-1 177／04-2 180／04-3 168（奥行き：後ろ.80、中.98、前1.38。--s＝奥行き×身長÷175。NocturnalFizz の2枚は膝下までの絵＝全身の約8割なので、さらに×0.8。切れ目は画面の下端より下に置く）
    FIG=[("03-1",36,0.782,0.46,1,".2"),("03-2",48,0.791,0.46,1,".2"),("04-2",63,0.823,0.46,1,".2"),("04-1",74,0.809,0.46,1,".2"),("04-3",86,0.768,0.46,1,".2"),
         ("02-1",18,0.797,-0.04,2,".12"),("02-2",31,0.815,-0.04,2,".12"),
         ("01-2",43,1.277,-0.56,3,".04"),("01-3",75,1.38,-0.56,3,".04"),("01-1",59,1.356,-0.56,4,".04")]
    lineup="".join(f'<img style="left:{x}%;--s:{sz};--y:{y};z-index:{z}" src="images/chara/{k}.webp" alt="{alt(k)}" data-speed="{sp}">' for k,x,sz,y,z,sp in FIG)
    pu_u,PT,PK,PD,PMV=PICK; PN=NO[pu_u]; PUN=next(n for no,u,code,n,*_ in UNITS if u==pu_u)   # ピックアップ曲。扉の紋章はこの曲のユニットのもの
    return f'''{header()}
<main>
<section class="fv">
  <div class="trio">{lineup}</div>
  <h1 class="hx"><small>野鳥擬人化×AI楽曲</small><b>ハミングハーツ</b></h1>
  <p class="catch"><span>本能のまま、</span><span>歌う。</span></p>
  <p class="hint" aria-hidden="true">Scroll</p>
  <div class="fv-now"><p class="fv-nt"><span class="fv-l">New Release</span><b>{rb(PT,PK)}</b><small>{PUN}</small></p><p class="row fv-b"><a class="btn on" href="{PMV}">MV</a><button class="btn" type="button" data-try="{tid("004")}">{TRY}</button></p></div>
</section>
<section class="sec pu" id="pickup"><h2><span>Pick Up</span><small>ピックアップ曲</small></h2>
<div class="pu-g">
  <a class="pu-fr" href="{PMV}"><span class="pu-w"><span class="pu-c ph"><img src="{YT_THUMB}" onerror="this.onerror=null;this.src='{YT_THUMB2}'" alt="{PT} のミュージックビデオ"></span><i class="dr dl" aria-hidden="true"><b class="d-a">Pick Up</b><img src="images/emblem/{PN}.webp" alt=""><b class="d-b">{PUN}</b></i><i class="dr drr" aria-hidden="true"><b class="d-a">MV</b><img src="images/emblem/{PN}.webp" alt=""><b class="d-b">{PD}</b></i></span><span class="pu-t">{rb(PT,PK)}<small>{PUN}</small></span></a>
  <div class="pu-s"><p class="lbl">New Release</p><p class="row"><a class="btn on" href="{PMV}">MV</a><button class="btn" type="button" data-try="{tid("004")}">{TRY}</button></p></div>
</div></section>
<section class="sec mood-s" id="mood"><h2><span>Mood</span><small>気分で選ぶ</small></h2><div class="moods" role="group" aria-label="気分で選ぶ">{mpills}</div><div class="rels mds">{mcards}</div><p class="row more"><a class="btn" href="songs.html">All Songs</a></p></section>
<section class="sec" id="units"><h2><span>Units</span><small>ユニット</small></h2></section>
<div class="flags">{units}</div>
<section class="sec" id="members"><h2><span>Members</span><small>メンバー</small></h2><div class="mems">{mem}</div></section>
<section class="sec ab" id="about"><h2><span>About</span><small>ハミングハーツって？</small></h2>
<p class="ab-c">もし、<wbr>野鳥がアイドルに<wbr>なったら…</p>
<p class="ab-t">中の人の<wbr>森での<wbr>雑談から<wbr>生まれた<wbr>『擬人化された<wbr>野鳥＝ソナヴィアン』<wbr>たちが<wbr>活動を始めました。<br>歌も、<wbr>彼ら自身も、<wbr>元になった<wbr>野鳥も<wbr>まるごと<wbr>楽しんでくれると<wbr>うれしいです！</p>
<div class="ab-s bd-s" id="birds"><h3><span>Birds</span><small>野鳥</small></h3><p class="bd-c">{BIRD_COPY}</p><div class="bd-g">{birds}</div><p class="row more"><a class="btn" href="birds.html">View More</a></p></div>
<div class="ab-s" id="tips"><h3><span>Tips</span></h3>
<details class="ab-d"><summary>ソナヴィアン</summary><p>{ep_wrap("野鳥の魂を宿した存在です。人には言えない想いを、歌にのせて届けます。")}</p></details>
<details class="ab-d"><summary><ruby>奏樹市<rt>そうじゅし</rt></ruby></summary><p>{ep_wrap("ソナヴィアンの歌や文化を研究するために発展した学園都市です。中高大一貫の奏樹学園を中心に、研究施設やライブハウス、録音スタジオが集まっています。")}</p></details>
<details class="ab-d"><summary>制作について</summary><p>{ep_wrap("「ハミングハーツ」は、Melorii\u00a0Lab\u00a0が制作する同人創作企画です。キャラクター・楽曲・映像・物語など、多くの工程で生成AIを活用しながら、少人数で育てています。")}</p></details>
</div></section>
<section class="sec" id="news"><h2><span>News</span><small>お知らせ</small></h2><ul class="news">{news}</ul><p class="nx-c">{NEWS_X}</p><p class="row nx"><a class="btn" href="{XURL}">X</a></p></section>
</main>
{footer()}'''
CSS="""
:root{--bg:#FAFAF8;--ink:#141414;--sub:#6E6E6E;--faint:#E9E9E6;--line:#CFCFCB;
--en:"Cormorant Garamond","Cormorant",Georgia,serif;--min:"Shippori Mincho B1","Yu Mincho",serif;--jp:"Zen Kaku Gothic New","Hiragino Sans",sans-serif}
*{box-sizing:border-box}html,body{overflow-x:clip}
body{margin:0;background:var(--bg);color:var(--ink);font:400 14px/2 var(--jp)}
img{display:block;max-width:100%}a{color:inherit;text-decoration:none}
ruby rt{font:400 .4em/1 var(--jp);letter-spacing:.1em}
/* pictures are grey until they reach the middle of the screen */
.ph img,.trio img{filter:grayscale(1) contrast(1.05);transition:filter .8s ease}
.lit .ph img,.ph.lit img,.fv.lit .trio img,a:hover .ph img{filter:none}
.sec{isolation:isolate}
.hd,.sec,.nr,.ft{padding-inline:var(--gx)}
/* 左右の余白（ページ共通）：スマホ24px／タブレット画面幅の6%／PCは本文1080pxを中央に。2026-11-15 */
:root{--gx:24px}@media(min-width:700px){:root{--gx:6vw}}@media(min-width:900px){:root{--gx:max(6vw,calc(50vw - 540px))}}
.hd{position:absolute;inset:0 0 auto;z-index:10;display:flex;justify-content:space-between;align-items:center;padding-block:20px}
.logo{margin:0;font:500 22px/1 var(--en);letter-spacing:.02em}
/* ロゴは画像（仮置き。Kさんの指示 2026-11-15）。上の帯では高さ44px、いちばん下では大きめに出す */
.logo img{display:block;height:44px;width:auto}.ft .logo img{height:96px}
.hd .gnav{display:none}
.hd{flex-wrap:wrap;gap:14px}
/* unit pills: jump straight to a unit from anywhere at the top; the one on screen is filled */
.upills{order:3;flex:1 0 100%;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:5px;margin-inline:-8px}
.up{position:relative;display:block;min-width:0}
/* スマホのメンバーのページ：ユニットのピルはたたんでおき、上の帯の「Units」で開く（Kさんの指示 2026-11-15：1画面に立ち絵と名前まで入れるため） */
.uf{display:none;appearance:none;margin:0 0 0 auto;min-height:28px;padding:0 24px 0 12px;border:1px solid var(--ink);border-radius:999px;color:var(--ink);font:500 12px/1 var(--en);letter-spacing:.04em;cursor:pointer;background-color:transparent;background-image:linear-gradient(45deg,transparent 50%,var(--ink) 50%),linear-gradient(135deg,var(--ink) 50%,transparent 50%);background-repeat:no-repeat;background-size:5px 5px,5px 5px;background-position:right 14px center,right 9px center}
.uf[aria-expanded=true]{background-color:var(--ink);color:var(--bg);background-image:linear-gradient(45deg,transparent 50%,var(--bg) 50%),linear-gradient(135deg,var(--bg) 50%,transparent 50%)}
@media(max-width:699px){body[data-u] .uf{display:block}body[data-u] .uf~.yt{margin-left:0}body[data-u] .upills{display:none}body[data-u].uo .upills{display:grid}.menu-open .uf{visibility:hidden}}
@media(max-width:359px){body[data-u] .hd{gap:6px}}
.up-a{min-height:24px;padding-inline:9px;display:flex;align-items:center;justify-content:center;text-align:center;border:1px solid var(--ink);border-radius:999px;font:500 11px/1 var(--en);letter-spacing:.02em;white-space:nowrap;background:rgba(250,250,248,.8);transition:background .25s,color .25s}
.up-a .kn{font-family:var(--jp);font-size:.92em;letter-spacing:.04em}
.up-a:hover,.up-a.on,.up:hover .up-a{background:var(--ink);color:var(--bg)}
.row{display:flex;gap:0;margin:0;border:1px solid var(--ink)}
.btn{flex:1 1 0;min-height:46px;display:inline-flex;align-items:center;justify-content:center;font:500 18px/1 var(--en);letter-spacing:.04em;transition:background .25s,color .25s}
.btn+.btn{border-left:1px solid var(--ink)}
button.btn,button.md,.lk button{appearance:none;background:none;border:0;border-radius:0;color:inherit;cursor:pointer;padding:0;margin:0}
.lk button{font:inherit;letter-spacing:inherit}   /* 2026-11-15: Listen は MV・Spotify と同じ書体（以前はトップだけ端末の標準の書体になっていた） */
button.btn{font:500 18px/1 var(--en);letter-spacing:.04em}
/* mood words: round pills that wrap onto more lines (never a sideways scroll) = pick songs by feeling */
.moods{margin:0;display:flex;flex-wrap:wrap;gap:8px}
.md,button.md{min-height:36px;padding:0 16px;display:inline-flex;align-items:center;border:1px solid var(--ink);border-radius:999px;font:500 13px/1 var(--jp);letter-spacing:.06em;white-space:nowrap;transition:background .25s,color .25s}
.md:hover,.md.on{background:var(--ink);color:var(--bg)}
/* Mood … Pick Up の次の、独立した段（気分から曲を選ぶ入口。TOP の Release は外した。Kさんの回答 2026-11-14） */
.mood-s{padding-bottom:0}.mood-s .moods{margin-bottom:36px}.mds{padding-bottom:0!important}.mds .rel[hidden]{display:none}
/* 2026-11-16 Kさん：ムードのジャケットは、Episodeの吹き出しがあっても無くても全部同じ大きさ。ずらし（段差）も付けない */
.rels.mds{grid-template-columns:repeat(2,minmax(0,1fr));align-items:start}.mds .rel{margin-top:0!important}
.mood-s .more{margin:40px auto 0;width:fit-content}.mood-s .more .btn{min-width:180px}
/* 2026-11-15 Kさんの指示：タグは開くたびに混ぜて、2行に収まる分だけ出す（「すべて」は先頭に固定）。幅は5文字の言葉に合わせてそろえる。スマホは3列 */
.mood-s .md{min-height:44px;padding:0 10px;justify-content:center;font-size:13px}.mood-s .moods{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}.mood-s .md[hidden]{display:none}
@media(min-width:700px){.mood-s .moods{display:flex}.mood-s .md{min-width:8.6em;padding:0 16px;font-size:14px}}
@media(min-width:900px){.mood-s .moods{margin-bottom:56px}.rels.mds{grid-template-columns:repeat(3,minmax(0,1fr));row-gap:56px}.mood-s .more{margin-top:72px}.mood-s .md{min-height:52px;min-width:9em;padding:0 20px;font-size:16px}.mood-s .moods{gap:14px}}
/* listening bar: appears at the bottom only after 試聴 is pressed, so the page stays light and you can keep browsing while it plays */
.dock{position:fixed;left:0;right:0;bottom:0;z-index:25;background:var(--ink);padding:10px 12px;display:flex;gap:10px;align-items:center;justify-content:center}
.dock-p{flex:1 1 auto;max-width:640px;min-width:0;height:80px;border-radius:12px;background:#222;overflow:hidden}.dock iframe{display:block;width:100%;height:80px;border:0}
.dock button{appearance:none;background:none;border:1px solid var(--bg);color:var(--bg);font:500 12px/1 var(--jp);letter-spacing:.1em;min-height:44px;padding:0 12px;cursor:pointer;white-space:nowrap}
.has-dock body{padding-bottom:100px}
.btn:hover,.btn.on{background:var(--ink);color:var(--bg)}
/* YouTube へのリンク：小さい公式アイコンだけ（Kさんの決定 2026-11-15。文字も、外へ出る印も付けない）。余白はアイコンの中の三角の幅＝高さの約1/3 以上を空ける */
.yt-i{display:block;height:24px;width:auto;flex:none}
.yt{color:#E00000;margin-left:auto;font:500 17px/1 var(--en);letter-spacing:.04em;min-height:44px;display:flex;align-items:center;border-bottom:0}
.sh{appearance:none;background:none;border:0;border-radius:0;padding:0;margin:0 -10px;color:inherit;cursor:pointer;width:44px;height:44px;display:grid;place-items:center}.sh svg{fill:none;stroke:currentColor;stroke-width:1.1;stroke-linecap:square}
.sh-p{position:absolute;z-index:45;width:216px;display:flex;border:1px solid var(--ink);background:var(--bg)}.sh-p .btn{min-height:44px;font-size:16px}.sh-p .btn+.btn{border-left:1px solid var(--ink)}
@media(max-width:419px){.hd{gap:10px}.hd .logo{font-size:19px}.yt{font-size:15px}}
.burger{position:relative;z-index:31;width:44px;height:44px;margin-right:-10px;padding:0;border:0;background:none;color:inherit;cursor:pointer}
.burger i{position:absolute;left:10px;right:10px;height:1px;background:currentColor;transition:transform .3s,top .3s}
.burger i:first-child{top:18px}.burger i:last-child{top:26px}
.burger[aria-expanded=true]{position:fixed;top:20px;right:24px}
.burger[aria-expanded=true] i{top:22px}.burger[aria-expanded=true] i:first-child{transform:rotate(45deg)}.burger[aria-expanded=true] i:last-child{transform:rotate(-45deg)}
.menu{position:fixed;inset:0;z-index:30;background:var(--bg);padding:96px 24px 32px;display:flex;flex-direction:column;justify-content:space-between;overflow:auto;animation:menuIn .3s ease}
.menu[hidden]{display:none}
/* member names under a unit pill: only where a cursor can rest on it (no touch screens) */
.up-m{display:none;position:absolute;z-index:20;left:0;top:100%;min-width:100%;padding-top:5px}
.up-m a,.up-m span{display:block;padding:9px 14px;background:var(--bg);border:1px solid var(--ink);border-top:0;font:500 13px/1.4 var(--min);letter-spacing:.06em;white-space:nowrap;transition:background .2s,color .2s}
.up-m>:first-child{border-top:1px solid var(--ink);border-radius:12px 12px 0 0}.up-m>:last-child{border-radius:0 0 12px 12px}.up-m>:only-child{border-radius:12px}
.up-m a:hover{background:var(--ink);color:var(--bg)}.up-m span{color:var(--sub)}
@media(hover:hover){.up:hover .up-m,.up:focus-within .up-m{display:block}}
/* 指で使う画面：1回目のタップでメンバーの一覧を開き、同じピルをもう一度押すとユニットのページへ行く（カーソルが無いので、載せて出すことができないため） */
.up.open .up-m{display:block}.up.open .up-a{background:var(--ink);color:var(--bg)}
/* unit pills: on the top page they stay out of the way and drop in as a bar at the top only while the Units part is on screen
   (unit and member pages keep them in the header; pages outside Units do not show them) */
.js body:not([data-u]) .upills{position:fixed;z-index:12;top:0;left:0;right:0;margin:0;padding:9px 16px;background:rgba(250,250,248,.94);border-bottom:1px solid var(--line);opacity:0;visibility:hidden;transform:translateY(-100%);transition:transform .35s ease,opacity .35s ease,visibility 0s .35s}
.js.in-units body:not([data-u]) .upills{opacity:1;visibility:visible;transform:none;transition:transform .35s ease,opacity .35s ease}
.menu-open .hd{z-index:40}.menu-open .upills,.menu-open .yt,.menu-open .sh{visibility:hidden}
@keyframes menuIn{from{opacity:0}to{opacity:1}}
.m-nav{display:grid}
.m-nav a{display:flex;align-items:baseline;gap:14px;padding:16px 0;border-bottom:1px solid var(--line);font:italic 500 38px/1.1 var(--en)}
.m-nav small{font:500 12px/1 var(--jp);color:var(--sub);letter-spacing:.06em}
.menu .row{margin:32px 0 0}
.fv{position:relative;height:700px;overflow:hidden}
.trio{position:absolute;inset:auto 0 0;height:600px}
.trio img{position:absolute;bottom:0;max-width:none}
.trio{--H:335px}.trio img{transform:translateX(-50%);width:auto;height:calc(var(--H)*var(--s));bottom:calc(var(--H)*var(--y))!important}
.catch{position:absolute;z-index:3;right:22px;top:118px;margin:0;writing-mode:vertical-rl;font:500 22px/1.6 var(--min);letter-spacing:.3em}
.catch span{display:block;white-space:nowrap}.catch span+span{padding-top:4em}
/* 名前と説明（案A）。いちばん先に読む場所＝左上の空いたところに横組みで置き、右の縦組みのキャッチと左右で釣り合わせる */
.hx{position:absolute;z-index:3;left:var(--gx);top:96px;margin:0}
.hx small{display:block;font:500 12px/1.6 var(--jp);letter-spacing:.06em;color:var(--sub)}
.hx b{display:block;margin-top:4px;font:500 30px/1.4 var(--min);letter-spacing:.12em;white-space:nowrap}
/* 2026-11-19 案Aの調整：幅320前後では、名前とキャッチが触れないよう少し小さく・キャッチを下げる。タブレットは絵を真ん中に大きく */
@media(max-width:359px){.hx b{font-size:25px}.catch{top:170px;font-size:20px}.trio{--H:300px}}
@media(min-width:700px) and (max-width:899px){.fv{height:880px}.trio{left:50%;right:auto;width:720px;margin-left:-360px;height:760px;--H:480px}.hx b{font-size:36px}.catch{font-size:26px}}
.pu{padding-top:72px}
h2 span,h2 small{white-space:nowrap}.pu h2{gap:10px}.pu h2 small{letter-spacing:.06em}
.pu-g{display:grid;gap:28px}
/* pick up: the picture stays whole. two ink doors stand in front of it and slide apart as the frame
   comes to the middle of the screen, like a stage curtain; they close again as it leaves.
   job: the opening marks "this is the song to watch now". --o is how far open (0 shut, 1 open) */
/* the frame keeps the video's own 16:9 shape at every width, so nothing in the picture is cut off */
.pu-fr{position:relative;display:block;margin-inline:-24px}
.pu-w{position:relative;display:block;aspect-ratio:16/9;overflow:hidden}
.pu-c{position:absolute;inset:0;display:block}
.pu-c img{width:100%;height:100%;object-fit:cover;transition:filter .8s ease}
.dr{position:absolute;top:0;bottom:0;width:50%;background:var(--ink);color:var(--bg);overflow:hidden;will-change:transform;--e:104px;--in:9px}
.dl{left:0;transform:translateX(calc(var(--o,1)*-101%))}
.drr{right:0;transform:translateX(calc(var(--o,1)*101%))}
/* on the doors, each with a job:
   thin frame line, open on the seam side = the two halves read as one pair of doors
   the unit's emblem in one colour (the doors are black), half on each door = whose song is behind the doors; it parts when they open
   four small words in the corners = what this is (Pick Up / MV), who (unit) and when (release date) */
.dr::before{content:"";position:absolute;inset:var(--in);border:1px solid rgba(250,250,248,.55)}
.dl::before{right:0;border-right:0}.drr::before{left:0;border-left:0}
.dr img{position:absolute;top:50%;width:var(--e);height:var(--e);max-width:none;margin-top:calc(var(--e)/-2);filter:grayscale(1) contrast(1.1)}
.dl img{right:calc(var(--e)/-2)}.drr img{left:calc(var(--e)/-2)}
.dr b{position:absolute;font:italic 500 14px/1 var(--en);letter-spacing:.04em;white-space:nowrap}
.d-a{top:calc(var(--in) + 9px)}.d-b{bottom:calc(var(--in) + 9px)}
.dl b{left:calc(var(--in) + 10px)}.drr b{right:calc(var(--in) + 10px)}
.pu-t{margin:14px 24px 0;font:500 30px/1.3 var(--min);letter-spacing:.08em;display:flex;align-items:baseline;gap:12px;flex-wrap:wrap}
.pu-t small{font:italic 500 16px var(--en);letter-spacing:.02em;color:var(--sub)}
.pu-s{display:grid;gap:14px}
.lbl{margin:0;font:italic 500 17px/1 var(--en);color:var(--sub)}
.nr-t{margin:0 0 6px;font:500 32px/1.3 var(--min);letter-spacing:.08em;display:flex;align-items:baseline;gap:14px}.nr-t small{font:italic 500 17px var(--en);color:var(--sub)}
.sec{position:relative;padding-top:88px;overflow:clip}   /* 2026-11-15 ユニット・キャラのページに合わせて、区切りの空きと見出しを小さく */
h2{margin:0 0 24px;display:flex;align-items:baseline;gap:14px;font-weight:500;border-bottom:1px solid var(--ink);padding-bottom:14px}
h2 span{font:500 44px/1 var(--en);letter-spacing:-.01em}h2 small{font:500 12px var(--min);letter-spacing:.06em;color:var(--sub)}
.rels{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:40px 18px;padding-bottom:96px}   /* room below: the cards drift on scroll and the section clips */
.rel:nth-child(even){margin-top:64px}
/* top page: the newest song is shown large, the other four small = what is new reads first */
.rels.lead{padding-bottom:72px}.rels.lead .rel:first-child{grid-column:1/-1;margin-bottom:16px}.rels.lead .rel:nth-child(even){margin-top:0}.rels.lead .rel:nth-child(2n+3){margin-top:64px}.rels.lead .rel:first-child h3{font-size:24px}
.rel .ph img{width:100%;aspect-ratio:1;object-fit:cover}
.rel h3{margin:12px 0 0;font:500 17px/1.4 var(--min);letter-spacing:.04em}.by{margin:0;font:italic 500 15px var(--en);color:var(--sub)}
/* song links: a small joined row of boxes, same language as the big buttons; the first one (MV) is filled = the thing to press first */
/* episode: entry under a song (round faces of the members who talk + label) */
.ep-in{margin:10px 0 0;min-width:0}   /* 1行のせりふの長さで、曲の欄が広がらないように（2026-11-17 A-1） */
.ep-in button{appearance:none;position:relative;display:block;box-sizing:border-box;width:100%;max-width:340px;margin:0;padding:9px 14px 10px;border:1px solid var(--uc);border-radius:16px 16px 16px 4px;background:var(--uc);color:var(--ut);cursor:pointer;text-align:left;font:400 13px/1.6 var(--jp);letter-spacing:.02em;transition:background .25s}
.ep-in img{position:absolute;left:12px;top:9px;width:22px;height:22px;border-radius:50%;object-fit:cover}
.ep-l{display:block;margin-bottom:3px;padding:0 20px 0 30px;font:italic 500 14px/22px var(--en);letter-spacing:.06em;opacity:.82}
.ep-t{display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}   /* 2026-11-17 Kさん（A-3）：入口のせりふは折り返さず、収まらない分は「…」にする。せりふに幅を残すため、顔・Episode・「›」を1段目にまとめ、せりふは2段目に幅いっぱい */
.ep-a{position:absolute;right:13px;top:12px;font:400 17px/1 var(--jp);transition:transform .25s cubic-bezier(.16,1,.3,1)}
.ep-in button:hover,.ep-in button:active{background:color-mix(in srgb,var(--uc) 82%,#000)}.ep-in button:hover .ep-a,.ep-in button:active .ep-a{transform:translateX(4px)}
.ep-in button:focus-visible{outline:2px solid var(--ink);outline-offset:3px}
@media(prefers-reduced-motion:reduce){.ep-in button,.ep-a{transition:none}}
/* episode: the chat opens over the page. phone = whole screen, wider = a tall sheet in the middle */
html.ep-on{overflow:hidden}
.ep{border:0;padding:0;margin:0;inset:0;width:100%;height:100%;max-width:none;max-height:none;background:var(--bg);color:var(--ink);flex-direction:column;overflow:hidden}
.ep[open]{display:flex;animation:epIn .45s cubic-bezier(.16,1,.3,1)}
.ep::backdrop{background:rgba(20,20,20,.7)}
@keyframes epIn{from{opacity:0;translate:0 28px}}
.ep-h{flex:none;display:flex;align-items:center;gap:12px;padding:12px 8px 12px 16px;border-bottom:1px solid var(--ink)}
.ep-h>img{width:36px;height:36px;object-fit:contain}
.ep-h>div{min-width:0;margin-right:auto}.ep-h b{display:block;font:500 17px/1.3 var(--en);letter-spacing:.02em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.ep-h small{display:block;font:500 12px/1.5 var(--min);color:var(--sub);letter-spacing:.06em}
.ep-h button{appearance:none;background:none;border:0;border-radius:0;padding:0;margin:0;color:inherit;cursor:pointer;min-height:44px}
.ep-sk{padding-inline:10px!important;font:italic 500 16px/1 var(--en)}
.ep-x{position:relative;width:44px}.ep-x::before,.ep-x::after{content:"";position:absolute;left:11px;top:50%;width:22px;height:1px;background:currentColor;rotate:45deg}.ep-x::after{rotate:-45deg}
.ep-log{flex:1;min-height:0;overflow-y:auto;overscroll-behavior:contain;padding:22px 16px 34px;display:flex;flex-direction:column;gap:14px;outline:0}
.ep-r{display:flex;align-items:flex-start;gap:9px;max-width:92%}.ep-r.me{align-self:flex-end;flex-direction:row-reverse}
.ep-av{flex:none;width:36px;height:36px;border-radius:50%;object-fit:cover}
.ep-r>div{min-width:0;display:flex;flex-direction:column;align-items:flex-start}.ep-r.me>div{align-items:flex-end}
.ep-r small{margin:0 6px 3px;font:400 12px/1.4 var(--jp);color:var(--sub);letter-spacing:.06em}
.ep-r p{margin:0;padding:9px 13px;border:1px solid var(--ink);border-radius:20px;font:400 15px/1.7 var(--jp);letter-spacing:.03em;white-space:pre-line}
.ep-r.me p{background:var(--uc);border-color:var(--uc);color:var(--ut)}
.ep-mv{display:flex;align-items:center;gap:12px;padding:8px 18px 8px 8px;border:1px solid var(--ink);border-radius:20px;font:500 15px/1.4 var(--min)}
.ep-mv img{width:64px;height:64px;border-radius:13px;object-fit:cover}.ep-mv i{display:block;font:italic 500 14px/1.3 var(--en);color:var(--sub)}
.ep-ph{appearance:none;background:none;border:0;padding:0;margin:0;color:inherit;cursor:zoom-in;text-align:left}.ep-ph img{display:block;width:min(240px,62vw);border-radius:20px;transition:width .45s cubic-bezier(.16,1,.3,1)}
.ep-ph.big{cursor:zoom-out}.ep-ph.big img{width:min(100%,560px)}.ep-ph small{margin:6px 6px 0!important;font-family:var(--min)!important}
.ep-r:has(.ep-ph.big){max-width:100%}
@media(max-width:699px){.ep-log{padding-inline:12px}.ep-r{max-width:97%}.ep-r p{letter-spacing:.02em}}@media(max-width:374px){.ep-r p{font-size:14px}}   /* スマホでも、台詞の行が途中で折れにくいように（Kさんの改行どおりに見せる。2026-11-15。2026-11-17 Kさん「改行しすぎ」で、吹き出しを広げた：PCの会話の欄 460→560px、吹き出しの左右の内側 15→13px、スマホの左右の余白 16→12px） */
/* ポラロイド写真（作中で「ポラロイド写真」と呼ばれる1枚。Kさん 2026-11-15）：白い縁、下だけ広い余白に手書きの添え書き、絵は正方形に切る */
.ep-ph.pol{box-sizing:border-box;width:calc(min(200px,52vw) + 20px);padding:10px 10px 0;background:#fff;border-radius:2px;box-shadow:0 1px 4px rgba(0,0,0,.18);rotate:-2deg;transition:rotate .45s cubic-bezier(.16,1,.3,1),width .45s cubic-bezier(.16,1,.3,1)}
.ep-ph.pol img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:0;transition:none}   /* 縁ごと拡大縮小する（絵だけ動いて縁が先に広がっていた。Kさん 2026-11-15） */
.ep-ph.pol small{display:block;margin:0!important;padding:10px 4px 14px;color:#2b2b2b;font-size:13px!important;text-align:center}
.ep-ph.pol.big{rotate:0deg;width:min(100%,440px)}.ep-ph.pol.big img{width:100%}
.ep .ep-log:focus-visible{outline:0}
/* 話している人の挿絵：スマホはヘッダーの下に帯で、PCはチャットの左に縦いっぱいに（2026-11-15） */
.ep-art{order:1;flex:none;position:relative;width:100%;height:24svh;overflow:hidden;pointer-events:none}.ep-art>img:first-child{display:block;width:100%;height:100%;object-fit:cover;object-position:50% var(--fy,30%)}.ep-ov{position:absolute;height:auto}@media(max-width:699px),(max-width:999px) and (orientation:portrait){.ep-ov{display:none}}   /* スマホの帯には出さない（Kさん 2026-11-15） */.ep-h{order:0}.ep-log{order:2}   /* スマホ：顔が見えるよう、ヘッダーの下に帯で（Kさん 2026-11-15「顔が見えないのが気になる」） */
.ep-h{position:relative;z-index:1;background:var(--bg)}.ep-log{position:relative;z-index:1}
@media(min-width:700px) and (max-width:999px) and (orientation:portrait){.ep-art{height:min(40svh,52vw)}}   /* 2026-11-17 タブレットの縦向きの帯：スマホと同じ切り取り方（幅の52%の高さ）にして、顔が目だけにならないように */
@media(min-width:700px) and (orientation:landscape),(min-width:1000px){dialog.ep{--eh:min(92vh,780px);width:min(calc(560px + var(--eh) * .4558),calc(100vw - 48px));padding-left:calc(var(--eh) * .4558)}.ep-art{position:absolute;left:0;top:0;width:calc(var(--eh) * .4558);height:100%}.ep-art>img:first-child{object-position:50% 50%}.ep-h{border-left:1px solid var(--ink)}.ep-log{border-left:1px solid var(--ink)}}   /* 2026-11-17 タブレットの縦向きは、会話の欄が狭くなり台詞が折れすぎたので、スマホと同じ形（上に帯の絵、会話は全幅）にする */
.ep-ty p{display:flex;align-items:center;gap:6px;padding:17px 17px}.ep-ty i{width:6px;height:6px;border-radius:50%;background:currentColor;opacity:.25;animation:epDot 1s ease-in-out infinite}.ep-ty i:nth-child(2){animation-delay:.16s}.ep-ty i:nth-child(3){animation-delay:.32s}
@keyframes epDot{30%{opacity:1;translate:0 -3px}60%{opacity:.25;translate:0}}
.ep-end{align-self:center;margin:10px 0 0;font:italic 500 15px/1 var(--en);color:var(--sub);letter-spacing:.08em}
.js .ep-log>:not(.in){display:none}.js .ep-log>.in{animation:epRow .5s cubic-bezier(.16,1,.3,1)}
@keyframes epRow{from{opacity:0;translate:0 12px}}
@media(min-width:700px) and (orientation:landscape),(min-width:1000px){.ep{inset:0;margin:auto;width:560px;height:min(92vh,780px)}.ep-log{padding:26px 22px 38px}}
@media(prefers-reduced-motion:reduce){.ep[open]{animation:none}.js .ep-log>.in{animation:none}.ep-ph img{transition:none}}
.lk{margin:12px 0 0;display:flex;max-width:252px;border:1px solid var(--ink);font:500 15px/1 var(--en);letter-spacing:.03em}
.lk>*{flex:1 1 0;min-width:0;min-height:44px;display:flex;align-items:center;justify-content:center;transition:background .25s,color .25s}
.lk>*+*,.lk>button{border-left:1px solid var(--ink)}
@media(max-width:599px){.lk{font-size:14px;letter-spacing:0}}   /* 2026-11-15: スマホの2列では Spotify が枠の線に触れていた */
@media(max-width:359px){.lk{font-size:13px;letter-spacing:0}}
.lk>:first-child,.lk>:hover,.lk>.on{background:var(--ink);color:var(--bg)}
/* restrained decoration, each with a job (2026-11-15, frontend-design pass: the showcase is "art turns to colour in the middle of the screen";
   the faint big word behind each heading, the 01/05 numbers, the self-drawing heading rule and the drifting face rows were removed):
   h2 rule    1px line under the heading = marks the start of a section
   .prog  1px line that fills with scroll = how far down the page you are
   .hint  small word + still line at the bottom of the first screen = there is more below
   .f-mark the unit's own emblem beside its name = repeats each unit's mark so the flag reads as theirs */
h2{position:relative;border-bottom:0!important}
h2::after{content:"";position:absolute;left:0;right:0;bottom:0;height:1px;background:var(--ink);transform-origin:left}
.prog{position:fixed;z-index:40;left:0;top:0;width:100%;height:2px;pointer-events:none}
.prog i{display:block;height:100%;background:var(--ink);transform-origin:left;transform:scaleX(var(--p,0))}
.hint{display:none;position:absolute;z-index:3;left:var(--gx);bottom:0;margin:0;padding-bottom:54px;font:italic 500 14px/1 var(--en);letter-spacing:.08em;writing-mode:vertical-rl}
.hint::after{content:"";position:absolute;left:50%;bottom:0;width:1px;height:44px;background:var(--ink);transform-origin:top}
/* 2026-11-15 Kさん：Scroll の線を動かす（上から伸びて下へ抜ける＝下に続きがある）。動きを減らす設定の人には動かさない */
.hint::after{animation:fall 2.4s cubic-bezier(.65,0,.35,1) infinite}
@media(prefers-reduced-motion:reduce){.hint::after{animation:none}}
@keyframes fall{0%{transform:scaleY(0);transform-origin:top}50%{transform:scaleY(1);transform-origin:top}51%{transform-origin:bottom}100%{transform:scaleY(0);transform-origin:bottom}}
.f-go{display:flex;width:fit-content;align-items:center;justify-content:center;min-width:140px;min-height:44px;margin:22px auto 0;border:1px solid currentColor;font:500 13px/1 var(--min);letter-spacing:.08em;transition:background .25s,color .25s}
/* 2026-11-17 Kさん：View More は文字の欄の中で真ん中に（PCは左の欄の真ん中、スマホは画面の真ん中） */
a.flag:hover .f-go{background:var(--tx);color:var(--c)}
/* 2026-11-15 Kさん：紋章は白一色にして、ユニット名の左横に置く（試し） */
.f-hd{display:flex;align-items:center;gap:14px}
.f-mark{flex:none;width:48px;height:48px;filter:brightness(0) invert(1)}
.flag.dark .f-mark{filter:brightness(0)}   /* 文字が黒の旗（NocturnalFizz）は、紋章も黒にそろえる。白い文字は旗の色との差が足りない（約3.2:1） */
/* jackets are shown whole (no zoom, no inner drift): the pictures have faces and titles right up to the edge */
.rel .ph{position:relative;display:block;overflow:hidden;aspect-ratio:1}
/* jacket hover (devices with a cursor only): play mark = "this opens the MV"; credits slide up from the bottom edge */
.jo{display:none}
@media(hover:hover){
 .rel .ph::after{content:"";position:absolute;inset:0;background:rgba(20,20,20,.22);opacity:0;transition:opacity .3s}
 .jo{display:flex;flex-direction:column;position:absolute;z-index:1;inset:0}
 .jo-a{flex:1;min-height:0;display:grid;place-items:center}
 /* play mark: a hairline ring (same 1px line language as the page) with a small triangle; one thin ring spreads out once on hover, like sound */
 .jo-p{position:relative;width:72px;height:72px;border:1px solid rgba(255,255,255,.92);border-radius:50%;background:rgba(20,20,20,.14);opacity:0;scale:.84;transition:opacity .3s,scale .55s cubic-bezier(.16,1,.3,1)}
 .jo-p::before{content:"";position:absolute;left:50%;top:50%;translate:-36% -50%;border-left:17px solid #fff;border-block:10px solid transparent}
 .jo-p::after{content:"";position:absolute;inset:-1px;border:1px solid #fff;border-radius:50%;opacity:0}
 .rel .ph:hover .jo-p::after,.rel .ph:focus-visible .jo-p::after{animation:joR 1s cubic-bezier(.2,.6,.3,1) .12s 1}
 @keyframes joR{from{opacity:.75;scale:1}to{opacity:0;scale:1.6}}
 .jo-c{display:block;padding:14px 18px 15px;background:rgba(20,20,20,.78);color:#f4f4f0;translate:0 101%;transition:translate .45s cubic-bezier(.16,1,.3,1)}
 .jo-c i{font:italic 500 14px/1 var(--en);letter-spacing:.04em;opacity:.7}
 .jo-d{display:flex;align-items:baseline;gap:10px;font:500 21px/1.2 var(--en);letter-spacing:.06em}
 .jo-n{display:flex;flex-wrap:wrap;gap:4px 22px;font:500 15px/1.6 var(--min);letter-spacing:.08em}
 .jo-d+.jo-n{margin-top:9px;padding-top:9px;border-top:1px solid rgba(244,244,240,.28)}
 .jo-n span{display:inline-flex;align-items:baseline;gap:9px;white-space:nowrap}
 .rel .ph:hover::after,.rel .ph:focus-visible::after,.rel .ph:hover .jo-p,.rel .ph:focus-visible .jo-p{opacity:1}
 .rel .ph:hover .jo-p,.rel .ph:focus-visible .jo-p{scale:1}
 .rel .ph:hover .jo-c,.rel .ph:focus-visible .jo-c{translate:0}
 @media(prefers-reduced-motion:reduce){.jo-p,.jo-c,.rel .ph::after{transition:none}.rel .ph .jo-p::after{animation:none!important}}
}
/* unit flags: full-width, stack over the previous one; grey until they take the screen */
.flags{margin-top:8px}
.flag{position:sticky;top:0;display:grid;min-height:100svh;background:var(--c);color:var(--tx);grid-template-rows:auto 1fr;overflow:hidden;filter:grayscale(1);transition:filter .9s ease}
.flag.lit{filter:none}
.f-txt{display:block;padding:72px var(--gx) 24px}
.f-name{display:block;min-width:0;font:500 44px/1 var(--en);letter-spacing:-.01em}   /* 2026-11-15 Kさん：もう少し小さく（58px→44px） */
.kn{font-family:var(--min);font-style:normal;font-size:.7em;letter-spacing:.08em}
.f-kana{display:block;margin-top:10px;font-size:12px;letter-spacing:.06em;opacity:.85}
.f-tag{display:block;margin-top:14px;font:500 18px/1.6 var(--min)}
.f-mem{list-style:none;margin:18px 0 0;padding:14px 0 0;border-top:1px solid currentColor;display:grid;grid-template-columns:1fr 1fr;gap:6px 12px;font:500 15px/1.7 var(--min)}
.f-mem .tbd{font:400 12px var(--jp);grid-column:1/-1}
.f-pic{position:relative;display:block;min-height:260px;overflow:hidden}
.f-art{position:absolute;left:0;top:-15%;width:100%;height:130%;object-fit:cover;object-position:50% 20%}
.f-em{position:absolute;height:80%;left:50%;top:10%;margin-left:-40%;width:80%;object-fit:contain}
/* 2026-11-15 Kさん決定（案C）: スマホでは旗を画面の約6割の高さにして、ユニットの区切りを短くする。旗は上のユニットのボタン（高さ72px）の下で止まり、紋章が隠れない */
@media(max-width:899px){.flag{top:72px;min-height:60svh}.f-txt{padding:40px 24px 20px}.f-mark{width:40px;height:40px}}
@media(max-width:359px){.f-name{font-size:38px}}   /* 2026-11-17 幅320pxでは「NocturnalFizz」が1語で画面からはみ出していた */
.mems{display:grid;grid-template-columns:repeat(4,1fr);gap:20px 8px}   /* 2026-11-18 公開は4ユニット・10人。札は2×2（TOPのUnitsの帯だけPCは4列）、PCのメンバーは5人×2行 */
/* TOP の Birds：鳥の絵を4羽。押すとそのメンバーの Motif の小窓へ */
.bd-c{margin:0 0 20px;font-size:14px;line-height:1.9}
.bd-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}
@media(max-width:359px){.bd-g{grid-template-columns:repeat(3,minmax(0,1fr))}.bd-i:nth-child(n+4){display:none}}   /* 2026-11-18 4羽だと丸がメンバーの顔(64px)より小さくなるので、狭い画面は3羽 */
.bd-i:nth-child(n+5){display:none}
.bd-i{display:flex;flex-direction:column;align-items:center;text-align:center;transition:opacity .25s}.bd-i:hover{opacity:.7}
.bd-p{display:block;width:min(76px,100%);aspect-ratio:1;height:auto;margin:0 auto;border-radius:50%;overflow:hidden;background:#ECECE8}.bd-p img{display:block;width:100%;height:100%;object-fit:cover}   /* 2026-11-18 Kさん：鳥の顔を丸く切り抜く（tools/make_bird_faces.py）。メンバーの顔より少し大きく */
.bd-n{margin-top:6px;font:500 11px/1.4 var(--min);letter-spacing:.02em;word-break:keep-all}   /* 2026-11-18 名前の途中で折らない。長い名前は bn_wrap の切れ目でだけ折る */
.ft-l a+a{margin-left:28px}
.bd-s .more{margin:28px auto 0;width:fit-content}.bd-s .more .btn{min-width:180px}   /* 2026-11-18 Kさん「同じTOPなのに幅が違う」：All Songs と同じ幅・真ん中に */
.mem{display:flex;flex-direction:column;align-items:center;text-align:center;font:500 12px/1.5 var(--min);letter-spacing:.04em}
.mem .ph{display:block;width:64px;height:64px;border-radius:50%;overflow:hidden;margin-bottom:10px}
.news{list-style:none;margin:0 0 28px;padding:0}
.news li{display:grid;grid-template-columns:auto 1fr;gap:2px 14px;align-items:center;padding:18px 0;border-bottom:1px solid var(--line)}
/* 2026-11-18 Kさん：About に Birds と Tips をまとめる。最初の1行は大きく。Tips（用語・制作について）は全部たたむ */
.ab-c{margin:8px 0 0;font:500 clamp(24px,6.2vw,40px)/1.5 var(--min);letter-spacing:.04em;word-break:keep-all}
.ab-t{margin:20px 0 0;max-width:40em;font-size:15px;line-height:2;word-break:keep-all}
.ab-s{margin-top:64px}
.ab-s h3{margin:0 0 20px;display:flex;align-items:baseline;gap:12px;font-weight:500;padding-bottom:10px;border-bottom:1px solid var(--line)}
.ab-s h3 span{font:500 30px/1 var(--en);letter-spacing:-.01em}.ab-s h3 small{font:500 12px var(--min);letter-spacing:.06em;color:var(--sub)}
.ab-d{border-bottom:1px solid var(--line)}
.ab-d summary{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:56px;cursor:pointer;list-style:none;font:500 15px/1.6 var(--min);letter-spacing:.04em}
.ab-d summary::-webkit-details-marker{display:none}
.ab-d summary::after{content:"";flex:none;width:8px;height:8px;margin-right:6px;border-right:1px solid currentColor;border-bottom:1px solid currentColor;rotate:45deg;translate:0 -3px;transition:rotate .25s,translate .25s}
.ab-d[open] summary::after{rotate:-135deg;translate:0 2px}
.ab-d rt{font:500 9px var(--jp);letter-spacing:.1em;color:var(--sub)}
.ab-d p{margin:0 0 20px;font-size:13px;line-height:1.9;color:var(--sub)}
@media(prefers-reduced-motion:reduce){.ab-d summary::after{transition:none}}
.nw{white-space:nowrap}
.news time{font:500 19px var(--en)}.tag{justify-self:start;width:64px;text-align:center;border:1px solid var(--ink);font:500 10px/20px var(--jp);letter-spacing:.06em}
.news .n-t{grid-column:1/-1}
.one{width:140px}
.ft{margin-top:88px;padding-block:48px 36px;border-top:1px solid var(--ink);display:grid;gap:20px}.ft .logo{font-size:34px}.note{margin:0;font-size:12px;color:var(--sub)}
.ft-l{margin:0;grid-column:1/-1}.ft-l a{display:inline-flex;align-items:center;min-height:44px;font:italic 500 18px/1 var(--en);letter-spacing:.02em;text-decoration:underline;text-underline-offset:5px;text-decoration-thickness:1px}
:focus-visible{outline:2px solid var(--ink);outline-offset:3px}
[data-speed]{will-change:translate}
@media(min-width:900px){
 .hd,.sec,.nr,.ft{padding-inline:var(--gx)}
 .hd .gnav{display:flex;gap:30px;font:500 19px var(--en);margin-left:auto}.yt{margin-left:0;font-size:19px}.burger{display:none}
 .hd{flex-wrap:nowrap;gap:28px;justify-content:flex-start}
 .upills{order:0;flex:0 0 auto;display:inline-grid;grid-template-columns:repeat(2,1fr);margin-inline:0}
 .js body:not([data-u]) .upills{display:grid;grid-template-columns:repeat(4,minmax(0,180px));justify-content:center;gap:8px;padding:12px 32px}.up-a{min-height:24px;font-size:13px;padding-inline:14px}
 .fv{height:900px}
 .trio{height:780px;width:860px;left:50%;right:auto;margin-left:-430px;--H:470px}
 .catch{right:var(--gx);top:116px;font-size:30px}
 .catch span{display:inline}.catch span+span{padding-top:0}   /* 2026-11-23 Kさん：広いPCではキャッチを1行に（右の縦の空きを1本の線で使う）。1139px以下は2列のまま */
 .hx{left:var(--gx);top:116px}.hx small{font-size:13px}.hx b{font-size:42px}
 .pu{padding-top:120px}.pu-g{grid-template-columns:1fr 720px;align-items:end;column-gap:80px}.pu-fr{order:2;margin:0}.dr{--e:230px;--in:18px}.dr b{font-size:24px}.pu-t{position:absolute;z-index:2;left:0;bottom:0;margin:0;max-width:71.6%;background:var(--bg);font-size:44px;padding:16px 26px 0 0}
 .sec{padding-top:120px}h2 span{font-size:64px}h2{margin-bottom:32px}.ab-t{font-size:16px;max-width:none}.ab-s{margin-top:96px}.ab-s h3 span{font-size:40px}.ab-d summary{font-size:17px;min-height:64px}.ab-d p{font-size:14px;max-width:40em}
 .rels{grid-template-columns:repeat(4,minmax(0,1fr));gap:32px;padding-bottom:120px}.rels.lead{padding-bottom:96px}.rel:nth-child(even){margin-top:120px}.rel h3{font-size:21px}.rels.lead{align-items:start}.rels.lead .rel:first-child{grid-column:span 2;grid-row:span 2;margin-bottom:0}.rels.lead .rel:nth-child(even){margin-top:0}.rels.lead .rel:nth-child(2n+3){margin-top:96px}.rels.lead .rel:first-child h3{font-size:34px}

 .f-mark{width:60px;height:60px}.f-hd{gap:20px}
 .hint{display:block;left:auto;right:var(--gx)}
 .prog{width:2px;height:100%;left:auto;right:0}.prog i{width:100%;transform-origin:top;transform:scaleY(var(--p,0))}
 .flag{grid-template-rows:none;grid-template-columns:minmax(0,4fr) minmax(0,6fr)}
 /* 2026-11-16 Kさん（案C）：絵の欄を6割に広げ、絵は切らずに丸ごと見せる（顔が欄の外へはみ出さない）。スクロールでずらす動きは、絵が欄から欠けるので止める */
 .f-pic{display:flex;align-items:center;justify-content:center}.f-art{position:static;top:auto;width:auto;height:auto;max-width:100%;max-height:calc(100svh - 64px);object-fit:contain;transform:none!important}   /* 画面の高さから上の帯（48px）と少しの余白を引いた高さまで。大きな画面で足元が切れないように */
 .f-name,.f-tag{word-break:keep-all}   /* 2026-11-17（A-2）PCでは、名前と一文を言葉の途中で折らない（「トリアティ／ーク」「和ロ／ック」になっていた） */
 .f-txt{--pl:min(var(--gx),8vw);padding:120px 48px 60px var(--pl);align-self:center}.f-go{translate:calc((48px - var(--pl)) / 2) 0}   /* View More は、左の欄そのものの真ん中に（文字の欄の左右の空きが違う分をずらす） */.f-name{font-size:clamp(40px,3.6vw,60px)}   /* 2026-11-17（A-2）大きな画面で文字の欄の左が空きすぎて、名前が収まらなかった。左の空きを画面幅の8%まで、名前の大きさを画面幅に合わせる */.f-tag{font-size:24px}.f-mem{font-size:18px;max-width:440px}
 .bd-c{font-size:15px;margin-bottom:28px}.bd-g{gap:32px;max-width:960px}.bd-n{margin-top:10px;font-size:14px;letter-spacing:.06em}.bd-p{width:min(112px,100%)}
 .mems{grid-template-columns:repeat(5,1fr);gap:32px 20px}.mem .ph{width:96px;height:96px}.mem{font-size:13px}
 .news li{grid-template-columns:150px 84px 1fr}.news .n-t{grid-column:auto}
 .ft{grid-template-columns:1fr 420px;align-items:end}.ft .note{grid-column:1/-1}
}
/* narrow PC and tablets held sideways (900 to 1139px): same layout, with the menu button instead of the word links */
/* 文字の欄が4割になるので、幅の狭いPC・横向きタブレットではユニット名を少し小さく */
@media(min-width:900px) and (max-width:1279px){.f-name{font-size:clamp(34px,3.6vw,46px)}.f-mark{width:48px;height:48px}.f-hd{gap:14px}}
@media(min-width:900px) and (max-width:1139px){
 .catch span{display:block}.catch span+span{padding-top:4em}
 .hd .gnav{display:none}.burger{display:block}.yt{margin-left:auto}
 .pu-g{grid-template-columns:1fr 62%;column-gap:40px}
 h2 span{font-size:56px}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important;animation:none!important}.ph img,.trio img{filter:none}}
/* 2026-12-11 スマホ点検：最初の画面から曲に入れるように、見えている画面の下端に最新曲の帯（MV・Listen）。集合絵は動かさない。見える高さ（100svh）が最初の画面より低い端末でも隠れない */
.fv-now{position:absolute;z-index:5;left:0;right:0;top:calc(min(100svh,700px) - 72px);display:flex;align-items:center;gap:12px;padding:10px var(--gx);background:rgba(250,250,248,.92);border-top:1px solid var(--line);-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}
.fv-nt{margin:0;flex:1 1 auto;min-width:0;display:grid;gap:3px}
.fv-l{font:italic 500 12px/1 var(--en);letter-spacing:.06em;color:var(--sub)}
.fv-nt b{font:500 17px/1.3 var(--min);letter-spacing:.06em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}.fv-nt b rt{font-size:9px}
.fv-nt small{font:500 12px/1 var(--en);letter-spacing:.02em;color:var(--sub)}
.fv-b{flex:0 0 auto;width:176px;margin:0;background:var(--bg)}.fv-b .btn{min-width:0;min-height:44px;font-size:16px}
@media(min-width:700px) and (max-width:899px){.fv-now{top:calc(min(100svh,880px) - 76px)}}
@media(min-width:900px){.fv-now{top:calc(min(100svh,900px) - 108px);left:var(--gx);right:auto;width:440px;padding:12px 16px;border:1px solid var(--ink)}}
/* 2026-12-11 スマホ点検：お知らせの下からXへ */
.nx-c{margin:0 0 14px;font-size:13px;color:var(--sub)}.nx{margin:0;width:fit-content}.nx .btn{min-width:180px}
/* 2026-12-11 スマホ点検：ユニットの札を指で押しやすく（見た目の高さ34px＋上下5pxずつの押せる範囲＝44px） */
@media(max-width:699px){.upills{row-gap:10px}.up-a{position:relative;min-height:34px;font-size:12px}.up-a::after{content:"";position:absolute;inset:-5px 0}}
"""
JS="""/* ユニットのページの切り替え（2026-11-16 Kさん 案C＋少し凝る）：押した向きから次のユニットの色の面が絵を覆い（0.28秒）、
   次のページでは面が反対側へ抜けながら、絵・名前の札・文字が同じ向きから順に入る（全体で約0.9秒）。動きを減らす設定では何もしない */
(function(){var uv=document.querySelector('.uv[data-uc]');if(!uv)return;var H=document.documentElement,pic=uv.querySelector('.uv-pic'),wipe=uv.querySelector('.uv-wipe');
var mv=!matchMedia('(prefers-reduced-motion: reduce)').matches&&!!uv.animate&&!!wipe,E='cubic-bezier(.7,0,.3,1)',O='cubic-bezier(.2,.7,.2,1)',cols={};
try{cols=JSON.parse(uv.dataset.uc)}catch(e){}
var d=0;try{d=+sessionStorage.uvd||0;sessionStorage.removeItem('uvd')}catch(e){}
H.classList.remove('uvin');
if(d&&mv){var img=pic.querySelector(':scope>img'),ms=[].slice.call(uv.querySelectorAll('.uv-m')),tx=[].slice.call(uv.querySelectorAll('.uv-t>*'));
 wipe.style.transformOrigin=d>0?'0 50%':'100% 50%';wipe.animate([{transform:'none'},{transform:'scaleX(0)'}],{duration:540,delay:60,easing:E,fill:'backwards'});
 if(img)img.animate([{transform:'translateX('+8*d+'%) scale(1.04)'},{transform:'none'}],{duration:760,easing:O,fill:'backwards'});
 ms.forEach(function(m,i){m.animate([{opacity:0,transform:'translateY(12px)'},{opacity:1,transform:'none'}],{duration:420,delay:420+i*70,easing:O,fill:'backwards'})});
 tx.forEach(function(t,i){t.animate([{opacity:0,transform:'translateX('+40*d+'px)'},{opacity:1,transform:'none'}],{duration:560,delay:160+i*70,easing:O,fill:'backwards'})})}
var live=[];
function go(a,dir,slug,e){if(!mv||e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey)return;e.preventDefault();
 try{sessionStorage.uvd=dir}catch(x){}
 wipe.style.setProperty('--wc',cols[slug]||'');wipe.style.transformOrigin=dir>0?'100% 50%':'0 50%';
 live=[wipe.animate([{transform:'scaleX(0)'},{transform:'none'}],{duration:280,easing:E,fill:'forwards'})];
 [].forEach.call(uv.querySelectorAll('.uv-t>*'),function(t){live.push(t.animate([{opacity:1,transform:'none'},{opacity:0,transform:'translateX('+(-24*dir)+'px)'}],{duration:220,easing:'ease-in',fill:'forwards'}))});
 live[0].onfinish=function(){location.href=a.href}}
var cur=document.body.dataset.u,ord=[].map.call(document.querySelectorAll('.upills .up-a[data-u]'),function(x){return x.dataset.u});
document.addEventListener('click',function(e){var a=e.target.closest('a');if(!a)return;
 if(a.classList.contains('uv-ar')){go(a,a.classList.contains('nx')?1:-1,(a.pathname.split('/').pop()||'').replace('.html',''),e);return}
 if(a.matches('.upills .up-a[data-u]')&&a.dataset.u!==cur&&a.getAttribute('href').indexOf('units/')>=0){var i=ord.indexOf(cur),j=ord.indexOf(a.dataset.u);if(i>=0&&j>=0)go(a,j>i?1:-1,a.dataset.u,e)}});
/* 「戻る」でこのページに戻ったとき（ページが保存されていた場合）、覆ったままにしない */
addEventListener('pageshow',function(e){if(e.persisted){live.forEach(function(x){x.cancel()});live=[];try{sessionStorage.removeItem('uvd')}catch(x){}}})})();
/* Listen: one press opens the bar at the bottom and starts the song (Spotify's own player API). If that API cannot be loaded, the plain player is shown and the visitor presses play there. */
(function(){var d,ctl,api,wait;
function mark(b){[].forEach.call(document.querySelectorAll('[data-try]'),function(x){var on=x===b;x.classList.toggle('on',on);x.setAttribute('aria-pressed',on?'true':'false')})}
function shut(){if(d){try{ctl&&ctl.destroy()}catch(e){}ctl=null;d.parentNode.removeChild(d);d=null;document.documentElement.classList.remove('has-dock');mark(null)}}
function plain(id){var h=d&&d.querySelector('.dock-p');if(h)h.innerHTML='<iframe title="Spotify" allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture" src="https://open.spotify.com/embed/track/'+encodeURIComponent(id)+'"></iframe>'}
function start(id){var h=d&&d.querySelector('.dock-p');if(!h)return;
if(ctl){try{ctl.loadUri('spotify:track:'+id);ctl.play();return}catch(e){ctl=null}}
h.innerHTML='<div></div>';
try{api.createController(h.firstChild,{uri:'spotify:track:'+id,width:'100%',height:80},function(c){ctl=c;var go=function(){try{c.play()}catch(e){}};c.addListener('ready',go);go()})}catch(e){plain(id)}}
function load(id){if(api){start(id);return}
window.onSpotifyIframeApiReady=function(a){api=a;clearTimeout(wait);if(d&&d.dataset.id)start(d.dataset.id)};
if(!document.getElementById('sp-api')){var s=document.createElement('script');s.id='sp-api';s.async=true;s.src='https://open.spotify.com/embed/iframe-api/v1';s.onerror=function(){clearTimeout(wait);if(d)plain(d.dataset.id)};document.head.appendChild(s)}
clearTimeout(wait);wait=setTimeout(function(){if(!api&&d)plain(d.dataset.id)},4000)}
document.addEventListener('click',function(e){var b=e.target.closest('[data-try]');if(!b)return;var was=b.classList.contains('on');if(was||!b.dataset.try){shut();return}
if(!d){d=document.createElement('div');d.className='dock';d.setAttribute('role','region');d.setAttribute('aria-label','Spotify');
d.innerHTML='<div class="dock-p"></div><button type="button">閉じる</button>';d.querySelector('button').addEventListener('click',shut);document.body.appendChild(d);document.documentElement.classList.add('has-dock')}
d.dataset.id=b.dataset.try;mark(b);load(b.dataset.try)})})();
/* Mood: five jackets picked at random; a mood word picks again among the songs of that mood (fewer than five = all of them) */
(function(){var w=document.querySelector('.mds');if(!w)return;var cs=[].slice.call(w.children),ps=[].slice.call(document.querySelectorAll('.mood-s .md')),more=document.querySelector('.mood-s .more a'),
mv=!matchMedia('(prefers-reduced-motion: reduce)').matches&&!!w.animate;
function sh(a){for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}return a}
function draw(m,an){var pk=sh(cs.filter(function(c){return!m||c.dataset.m.split('|').indexOf(m)>=0})).slice(0,5);
cs.forEach(function(c){c.hidden=pk.indexOf(c)<0});for(var i=pk.length-1;i>=0;i--)w.insertBefore(pk[i],w.firstChild);
ps.forEach(function(p){var on=p.dataset.v===m;p.classList.toggle('on',on);p.setAttribute('aria-pressed',on?'true':'false')});
if(more)more.href='songs.html'+(m?'?m='+encodeURIComponent(m):'');
if(an&&mv)pk.forEach(function(c,i){c.animate([{opacity:0,transform:'translateY(16px)'},{opacity:1,transform:'none'}],{duration:420,delay:i*60,easing:'ease-out',fill:'backwards'})})}
ps.forEach(function(p){p.addEventListener('click',function(){draw(p.dataset.v,true)})});/* tags: mixed on every visit; only as many as fit on two rows (measured on the real width). すべて stays first; the chosen word is kept in view */var bx=ps[0].parentNode,rest=sh(ps.slice(1)),lw=0;rest.forEach(function(p){bx.appendChild(p)});function fit(){var cur=ps.filter(function(p){return p.classList.contains('on')})[0];var od=[ps[0]].concat(cur&&cur!==ps[0]?[cur]:[],rest.filter(function(p){return p!==cur}));od.forEach(function(p){p.hidden=false;bx.appendChild(p)});var tops=[];od.forEach(function(p){var t=p.offsetTop;if(tops.indexOf(t)<0)tops.push(t);if(tops.indexOf(t)>1)p.hidden=true})}draw('',false);fit();addEventListener('resize',function(){if(innerWidth!==lw){lw=innerWidth;fit()}});lw=innerWidth})();
(function(){var b=document.querySelector('.burger'),m=document.getElementById('menu');if(!b||!m)return;
function set(o){m.hidden=!o;b.setAttribute('aria-expanded',o?'true':'false');document.documentElement.style.overflow=o?'hidden':'';document.documentElement.classList.toggle('menu-open',o)}
b.addEventListener('click',function(){set(m.hidden)});m.addEventListener('click',function(e){if(e.target.closest('a'))set(false)});
addEventListener('keydown',function(e){if(e.key==='Escape')set(false)})})();
/* 押したときの動き（Units のたたみ・タッチでのユニットの札）は、動きを減らす設定の人にも必要なので、下の動きの仕掛けとは分けておく（2026-11-17 A-4） */
(function(){var f=document.querySelector('.uf');if(f)f.addEventListener('click',function(){f.setAttribute('aria-expanded',document.body.classList.toggle('uo')?'true':'false')})})();
(function(){if(!matchMedia('(hover:hover)').matches)document.addEventListener('click',function(e){var a=e.target.closest('.up-a'),u=a&&a.parentNode,o=document.querySelector('.up.open');if(o&&o!==u)o.classList.remove('open');if(!a||!u.querySelector('.up-m')||u.classList.contains('open'))return;e.preventDefault();u.classList.add('open')});})();
(function(){if(matchMedia('(prefers-reduced-motion: reduce)').matches||!('IntersectionObserver' in window))return;
/* colour only in the middle band of the screen */
document.documentElement.classList.add('js');
var ho=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');ho.unobserve(e.target)}})},{threshold:.6});
[].forEach.call(document.querySelectorAll('h2'),function(el){ho.observe(el)});
var pg=document.querySelector('.prog');
var pill={};[].forEach.call(document.querySelectorAll('.up-a'),function(a){pill[a.dataset.u]=a});
function mark(){var fs=[].slice.call(document.querySelectorAll('.flag.lit')),cur=document.body.dataset.u||(fs.length?fs[fs.length-1].dataset.u:'');for(var k in pill)pill[k].classList.toggle('on',k===cur)}
var io=new IntersectionObserver(function(es){es.forEach(function(e){e.target.classList.toggle('lit',e.isIntersecting)});mark()},{rootMargin:'-30% 0px -30% 0px'});
[].forEach.call(document.querySelectorAll('.rel,.flag,.mem,.fv,.pu-fr'),function(el){io.observe(el)});
/* layers move at their own speed */
var px=[].slice.call(document.querySelectorAll('[data-speed],[data-speedx]')).map(function(el){return{el:el,s:parseFloat(el.dataset.speed)||0,x:parseFloat(el.dataset.speedx)||0,h:el.closest('.flag,.rel,section')||el.parentNode}}),tk=false;
var pu=document.querySelector('.pu-fr'),us=document.getElementById('units'),fl=document.querySelector('.flags');
function fr(){tk=false;var vh=innerHeight;if(us&&fl)document.documentElement.classList.toggle('in-units',us.getBoundingClientRect().top<vh*.55&&fl.getBoundingClientRect().bottom>vh*.35);if(pu){var q=pu.getBoundingClientRect(),o=1.25-Math.abs(q.top+q.height/2-vh/2)/(vh*.42);o=Math.max(0,Math.min(1,o));pu.style.setProperty('--o',(o*o*(3-2*o)).toFixed(3))}pg.style.setProperty('--p',(scrollY/Math.max(1,document.documentElement.scrollHeight-vh)).toFixed(4));px.forEach(function(p){var r=p.h.getBoundingClientRect();if(r.bottom<-500||r.top>vh+500)return;
 var d=(r.top+r.height/2)-vh/2;p.el.style.translate=(-d*p.x).toFixed(1)+'px '+(-d*p.s).toFixed(1)+'px'})}
addEventListener('scroll',function(){if(!tk){tk=true;requestAnimationFrame(fr)}},{passive:true});addEventListener('resize',fr);fr();})();
/* Episode: opens the chat over the page; lines appear one by one (Skip shows all). #episode-<song> opens it directly. */
(function(){var tm=0;
function rows(d){return d.querySelectorAll('.ep-log>*')}
function noty(d){[].forEach.call(d.querySelectorAll('.ep-ty'),function(x){x.remove()})}
function all(d){clearTimeout(tm);noty(d);[].forEach.call(rows(d),function(x){x.classList.add('in')});d.querySelector('.ep-sk').hidden=true}
/* before each line, the speaker's side shows moving dots ("typing") for a moment, then the line takes their place */
function play(d){var r=[].slice.call(rows(d)),i=0,log=d.querySelector('.ep-log');log.scrollTop=0;
 function down(){log.scrollTo({top:log.scrollHeight,behavior:'smooth'})}
 function show(x){noty(d);x.classList.add('in');i++;down();tm=setTimeout(step,Math.min(1700,450+x.textContent.length*45))}
 function step(){if(!d.open)return;if(i>=r.length){d.querySelector('.ep-sk').hidden=true;return}
  var x=r[i];if(!x.classList.contains('ep-r')){show(x);return}
  var t=document.createElement('div');t.className='ep-r ep-ty in'+(x.classList.contains('me')?' me':'');t.setAttribute('aria-hidden','true');
  t.innerHTML='<img class="ep-av" src="'+x.querySelector('.ep-av').getAttribute('src')+'" alt=""><div><p><i></i><i></i><i></i></p></div>';
  log.insertBefore(t,x);down();tm=setTimeout(function(){show(x)},520+Math.min(900,x.textContent.length*28))}
 step()}
function open(s){var d=document.getElementById('ep-'+s);if(!d||!d.showModal||d.open)return;
 noty(d);[].forEach.call(rows(d),function(x){x.classList.remove('in')});d.querySelector('.ep-sk').hidden=false;
 d.showModal();document.documentElement.classList.add('ep-on');history.replaceState(null,'','#episode-'+s);
 if(matchMedia('(prefers-reduced-motion:reduce)').matches)all(d);else tm=setTimeout(function(){play(d)},380)}
document.addEventListener('click',function(e){var b=e.target.closest('[data-ep]');if(b){open(b.dataset.ep);return}
 var d=e.target.closest('dialog.ep');if(!d)return;
 if(e.target===d||e.target.closest('.ep-x'))d.close();else if(e.target.closest('.ep-ph'))e.target.closest('.ep-ph').classList.toggle('big');else if(e.target.closest('.ep-sk')){all(d);d.querySelector('.ep-log').scrollTop=0}});
[].forEach.call(document.querySelectorAll('dialog.ep'),function(d){d.addEventListener('close',function(){clearTimeout(tm);noty(d);document.documentElement.classList.remove('ep-on');
 if(/^#episode-/.test(location.hash))history.replaceState(null,'',location.pathname+location.search)})});
var m=location.hash.match(/^#episode-([a-z-]+)$/);if(m)open(m[1])})();

/* 重ねて開く画面（ユニットの About・キャラのモチーフ）：[data-pop="x"] で #pop-x を開く。
   PC・タブレットはボタンのすぐ上に、画面を暗くせずに出す。スマホは下から出す。外側・×・Esc で閉じる */
(function(){var wide=matchMedia('(min-width:700px)');
function shut(){[].forEach.call(document.querySelectorAll('dialog.pop[open]'),function(d){d.close()})}
document.addEventListener('click',function(e){var b=e.target.closest('[data-pop]');
 if(b){var d=document.getElementById('pop-'+b.dataset.pop);if(!d||!d.showModal)return;if(d.open){d.close();return}shut();
  if(wide.matches){/* 2026-11-16 ボタンの上の空き（上の帯の下まで）に収まる高さにする。収まらない分は中でスクロール */var h=document.querySelector('.hd'),top=h?h.getBoundingClientRect().bottom:0;d.style.maxHeight=Math.max(180,Math.min(420,b.getBoundingClientRect().top-top-20))+'px';d.show()}else{d.showModal();document.documentElement.classList.add('pop-on')}return}
 var d2=e.target.closest('dialog.pop');if(d2){if(e.target===d2&&!wide.matches||e.target.closest('.pop-x'))d2.close();return}
 shut()});
document.addEventListener('keydown',function(e){if(e.key==='Escape')shut()});
[].forEach.call(document.querySelectorAll('dialog.pop'),function(d){d.addEventListener('close',function(){document.documentElement.classList.remove('pop-on')})});
})();

/* TOP の Birds：開くたびに鳥を並べ替える（先頭の4羽だけ見える） */
(function(){var g=document.querySelector('.bd-g');if(!g)return;var a=[].slice.call(g.children);
for(var i=a.length-1;i>0;i--){var j=Math.floor(Math.random()*(i+1)),t=a[i];a[i]=a[j];a[j]=t}a.forEach(function(x){g.appendChild(x)})})();

/* Share: 上の帯の Share。スマホは端末の共有の画面を開く。使えない端末（PCなど）では、すぐ下に X と Copy を出す。送る一言は各ページの <meta name="share"> */
(function(){var b=document.querySelector('.sh');if(!b)return;var pop=null;
function shut(){if(pop){pop.remove();pop=null;b.setAttribute('aria-expanded','false')}}
b.addEventListener('click',function(e){e.stopPropagation();var m=document.querySelector('meta[name="share"]'),t=(m&&m.content)||document.title,u=location.href;
 if(navigator.share&&matchMedia('(pointer:coarse)').matches){navigator.share({title:document.title,text:t,url:u}).catch(function(){});return}
 if(pop){shut();return}
 pop=document.createElement('p');pop.className='sh-p';
 var x=document.createElement('a');x.className='btn';x.textContent='X';x.target='_blank';x.rel='noopener';x.href='https://x.com/intent/post?text='+encodeURIComponent(t)+'&url='+encodeURIComponent(u);
 var c=document.createElement('button');c.type='button';c.className='btn';c.textContent='Copy';
 c.addEventListener('click',function(ev){ev.stopPropagation();var done=function(){c.textContent='Copied';setTimeout(shut,900)};
  if(navigator.clipboard)navigator.clipboard.writeText(u).then(done,function(){prompt('',u)});else prompt('',u)});
 pop.appendChild(x);pop.appendChild(c);document.body.appendChild(pop);
 var r=b.getBoundingClientRect();pop.style.margin='0';pop.style.top=(r.bottom+scrollY+4)+'px';pop.style.left=Math.max(8,Math.min(r.right-216,innerWidth-224))+'px';b.setAttribute('aria-expanded','true')});
addEventListener('click',shut);addEventListener('keydown',function(e){if(e.key==='Escape')shut()});addEventListener('resize',shut)})();
"""

def ext_links(t):
    """外のサイトへのリンクは新しいタブで開く（2026-11-17 Kさんの回答 Q5：すべて新しいタブ）。サイトの中のリンクはそのまま"""
    return re.sub(r'<a (?![^>]*\btarget=)([^>]*?\bhref="https?://)', r'<a target="_blank" rel="noopener" \1', t)

def lazy_below_fv(t):
    """2026-12-11 スマホ点検：最初に開いたときの画像が約3.9MBあったため、最初の画面（上の帯と集合絵）より下の画像は、画面に近づいてから読み込む"""
    cut = t.find('</section>', t.find('<section class="fv"'))
    head, rest = t[:cut], t[cut:]
    rest = re.sub(r'<img (?![^>]*\bloading=)', '<img loading="lazy" decoding="async" ', rest)
    return head + rest

def main():
    # 共有の一文（2026-11-19 Kさん。2行目の「Youtube」は表記を YouTube にそろえた）
    html = page("Humming Hearts OFFICIAL SITE", DESC, "", body(), share="野鳥擬人化×AI楽曲プロジェクト「ハミングハーツ」公式サイト&#10;YouTubeほか各配信プラットフォームにて好評配信中！")
    html = lazy_below_fv(html)
    for path, text in (("index.html", ext_links(html)), ("css/style.css", CSS.lstrip("\n")), ("js/main.js", JS + "\n")):
        with open(os.path.join(ROOT, path), "w", encoding="utf-8") as f: f.write(text)
        print("ok", path)

if __name__ == "__main__":
    main()
