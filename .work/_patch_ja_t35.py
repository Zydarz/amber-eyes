#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Thay khối JA trong _make_desc_t35.py bằng bản tiếng Nhật viết lại (bỏ chữ Trung
thuần, bỏ từ Anh lọt, bỏ khoảng trắng vỡ). Chạy 1 lần, có backup."""
import shutil
import sys
from pathlib import Path

P = Path(__file__).resolve().parent / "_make_desc_t35.py"
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

NEW = '''JA = f"""第35話：ハローキティ事件 — 群衆心理と非人間化のエスカレーション（香港・1999年） | Amber eyes

1999年3月、23歳のナイトクラブホステスで、小さな子どもの母親でもある Fan Man-yee（范敏儀）は、葵涌の麗都マンションから拉致され、尖沙咀グランビルロード31号3階のアパートへ連れ込まれました。そこで約1か月間、監禁されました。事件が表面化したのは、Chan Man-lok（陳文楽）の財布を盗む件に関与していた14歳の少女 A Fong（劉明芳）が、油麻地警察署に自分で出頭したことです。遺体が見つかった部屋には、大きなハローキティの人魚ぬいぐるみがあり、そのぬいぐるみの中に被害者の頭蓋骨が縫われていました。

三人の男 — Chan Man-lok（34歳）、Leung Shing-cho（27歳）、Leung Wai-lun（21歳） — は拉致、拷問、遺体の分割に関与しました。引き金になったのは、Wo Shing Wo（ワ・シン・ワー）三合会の闇金融における、数千香港ドルに及ぶ小さな借金でした。裁判は2000年10月20日から6週間続き、11月21日に陪審団は故意殺人を無罪としつつ加重情状殺人、不法拘禁、遺体の合法埋葬の阻止で有罪と判定しました。12月6日、Peter Nguyen判事は三人全員に終身刑、20年の経過措置を課しました。

Amber eyes独自の「10の心理・行動指標（§A2c）」で本事件を徹底解剖します：
1. 社会的衝撃：事件は香港社会に大きな衝撃を与え、グランビルロードは都市の記憶に残る犯罪場所となった。
2. 被害者の対象化：被害者は害を加えられる前に名前を失い、存在を剥ぎ取られた — 非人間化の最初の段階。
3. 心の区画化：加害者は二面性を持ち、夜の仕事と白日の生活を切り離していた。
4. 弱い者の利用：組織の幹部と未成年の少女が連携し、支配される側が巻き込まれた。
5. 集団圧力と画一性：従兄弟に反発できなかった理由は、自分たちの集団に罰せられる恐怖だった。
6. エスカレーション：拉致、借金取り立て、拷問、殺害へ。すべてが通常業務として感覚化された。
7. 共感の崩壊：弱い叫び声は集団の良心に届かなくなった。
8. 未成年の証人：14歳の少女は事件に巻き込まれ、自分の行為を証言する立場に立った。
9. 法の限界：殺人は無罪となりながら終身刑 — 残る証拠の限界を判決が示している。
10. 被害者学と3つのレッドフラッグ：①闇金融は暴力への入口 ②沈黙する隣人は共犯 ③適時の証言は一件の事件を救う。

⏱ チャプター
00:00 Intro
{CH['ja'][0]} 第1幕 · 尖沙咀のネオンと影、14歳の証人の告白
{CH['ja'][1]} 第2幕 · 小さな借金と強制統制の罠、九龍西のグループ
{CH['ja'][2]} 第3幕 · 非人間化のエスカレーションと自己の崩壊
{CH['ja'][3]} 第4幕 · 2000年の裁判、2004年の再審と判決
{CH['ja'][4]} 第5幕 · 残る爪跡、傍観者効果、そして3つの生き残り教訓

⚠️ ご注意
• お子様向けの視聴には適していません。犯罪心理学の視点からの教育・分析を目的としており、医療・心理・法律上の助言に代わるものではありません。
• 公開資料（裁判記録・報道資料）に基づいています。心理学の枠組みは行動を説明するためのものであり、臨床診断ではありません。当チャンネルは特定の個人を誹謗中傷、断罪、または美化する意図はありません。
• フクロウ、オオカミ、キツネ、ヒツジは解説用の架空のキャラクターです。捜査官、専門家、証言者の発言は公開資料をもとに再構成したものです。音声、画像、音楽はAIツールを使用して制作されています。

📚 参考文献・出典
香港の控訴法院の判決および報道記録と照合しています：

▸ 裁判記録
• 香港控訴法院 — HKSAR v Chan Man Lok and Another（CACC 522/2000、2003年8月15日判決）— {SRC['vlex']}
▸ 判決と量刑
• ABC News（2000年12月6日）— 「ハローキティ」判決で3名に終身刑 — {SRC['abc']}
• South China Morning Post（2000年10月18日）— 証人 A Fong の法廷証言 — {SRC['scmp1']}
• South China Morning Post（2003年3月27日）— 控訴法院で3名が有罪を争う — {SRC['scmp2']}
• South China Morning Post（2003年11月13日）— 最高裁が上訴を却下 — {SRC['scmp3']}
• South China Morning Post（2004年3月9日）— 最後の被告の執行 — {SRC['scmp4']}
▸ 事件ファイル
• Wikipedia — Hello Kitty murder case — {SRC['wiki']}
• CrimeCases — Fan Man-yee and the Hello Kitty case — {SRC['cc']}
▸ 名前の対応
• 動画内の名前はベトナム語表記：Phan Man Nghi = Fan Man-yee · Tran Van Nhac = Chan Man-lok · Luong Thang To = Leung Shing-cho · Luong Vi Luan = Leung Wai-lun · A Phuong = Lau Ming-fong。
▸ 相談窓口
• ベトナム児童保護全国ホットライン 111（24時間無料）— {SRC['hot']}

{HIGGS}

#AmberEyes #TrueCrime #香港 #ハローキティ事件 #犯罪心理学 #事件ファイル
"""
'''

src = P.read_text(encoding="utf-8")
start = src.index('JA = f"""')
end = src.index('"""', src.index('"""', start) + 3) + 3
old = src[start:end]
bk = P.parent / "_cu" / "t35_desc_20261207"
bk.mkdir(parents=True, exist_ok=True)
if not (bk / "_make_desc_t35.py.bak").exists():
    shutil.copy2(P, bk / "_make_desc_t35.py.bak")
src = src[:start] + NEW + src[end:]
P.write_text(src, encoding="utf-8", newline="\n")
print(f"thay khoi JA: {len(old)} -> {len(NEW)} ky tu")
print("backup ->", bk / "_make_desc_t35.py.bak")
