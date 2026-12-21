# 米上院、AI半導体の輸出規制3法案を全会一致で可決｜今週のハードウェアニュース（12月第4週）

> ハードウェア・ものづくり業界の前の号からの動きを、数字つきでまとめるニュース号です。平日（月〜金）の昼から夕方に出し、日曜には1つのテーマを深掘りする分析号を出しています。
> 業界の外の方にも読めるよう、専門的な言葉や知られていない会社には短い説明を付けています。

**今週のヘッドライン**

- 米上院、AI 半導体と製造装置の輸出を絞る3法案を全会一致で可決。7〜9月期の中国向けの割合は ASML 23%、東京エレクトロン36%
- 報道によると、Nvidia は中国向けの AI 半導体4品目の出荷を止めた。3社の350億ドル超の注文があった新製品も、12月の出荷を取りやめ
- Apple、Micron のバージニア工場から約85億ドル分のメモリを買う約束。生産は2028年から

---

## 1. 米上院、AI 半導体の輸出規制3法案を全会一致で可決

米上院は12月20日未明、AI 半導体と半導体製造装置の輸出を絞る法案を、全会一致の同意（反対の議員がいなければ採決を省く手続き）で可決しました。米 CNBC によると、主な中身は次の3つの法案です。

- AI Overwatch Act：最も高性能な AI 半導体を、中国、イラン、キューバ、北朝鮮に輸出することを禁じる
- Chip Security Act：海外に売る先端の AI 半導体に、置かれている場所を確かめる仕組みを求める（横流しを防ぐため）
- MATCH Act：「敵対国」の企業への半導体製造装置の販売を禁じる。同盟国が同じ規制を入れなければ、その国の企業の装置にも米国の規制をかける

3法案は国防権限法（毎年の国防予算の大枠を決める法律）に入っていましたが、その国防権限法が12月に下院で3度否決されたため、上院が切り離して可決しました。米 The Next Web によると、法案の番号は S.6088 で、ほかに米国の AI モデルの盗用を防ぐ BLADE Act なども含みます。CNBC は、Nvidia のジェンスン・フアン CEO と、Megaspeed（AI 半導体を中国に横流しした疑いで、米商務省の取引制限の対象になった会社）の幹部だった人物との私的な関係が報じられたことが、議会の動きを急がせたと伝えています。CNBC の記事に、Nvidia の答えは載っていません。

The Next Web によると、下院は12月21日に再開し、短い審議で通す手続きを使う見通しです。その場合、3分の2の賛成が要ります。

![図1：輸出規制の法案が上院を通るまで](../charts/2026-12-21/fig1_export_bills.png)

上院では反対がありませんでしたが、国防権限法を3度否決した下院で3分の2を集められるかが、成立までの残りの関門です。

MATCH Act が成立すれば、米国の外の装置メーカーも、自国が同じ規制を入れない限り、中国向けの販売に米国の法律がかかります。2026年7〜9月期の中国向けの割合は、オランダの ASML（露光装置の最大手）が装置の売上の23%、東京エレクトロンが売上全体の36.4%です。物差しが少し違うため目安ですが、東京エレクトロンのほうが中国向けの割合が大きく、影響を受けやすい位置にあると言えそうです。オランダ政府は MATCH Act に反対しています（The Next Web）。CNBC と The Next Web の記事に、日本政府の立場は書かれていません。

参考：[CNBC](https://www.cnbc.com/2026/12/20/senate-passed-chip-export-control-bills-nvidia-scandal-china.html)、[The Next Web](https://thenextweb.com/news/senate-passes-chip-export-controls-overwatch-match-chip-security-act)、[Tech Wire Asia](https://techwireasia.com/2026/10/asml-china-sales-q3-2026/)、[The Outpost](https://theoutpost.ai/news-story/tokyo-electron-q2-profit-jumps-27-as-ai-demand-for-semiconductor-equipment-accelerates-32910/)

---

## 2. Nvidia、中国向け4品目の出荷停止。350億ドル注文の新製品も

英 Reuters は12月15日、Nvidia が中国の顧客に、米国の輸出規制を満たしている AI 半導体4品目の出荷を止めると伝えたと、関係者の話として報じました。CNBC が配信した Reuters の記事によると、L20、RTX Pro 5000、RTX Pro 6000D などが対象です。理由と期間は報じられておらず、Nvidia はすぐには回答していません。

- 4品目とは別に、新しく開発した RTX Pro 5500 の、12月に予定していた少量の出荷も取りやめた。カード256枚をつなぐラック単位のシステムの計算能力が、米国の輸出規制の上限を超えるためとされる
- Reuters は10月に、ByteDance、Alibaba、Tencent の3社が RTX Pro 5500 を合わせて300万枚超、定価で350億ドル（約5兆6,400億円）超を注文したと報じていた
- Reuters によると、Nvidia の中国・香港に本社がある顧客からの売上は、2026年8〜10月期に110億5,000万ドル（約1兆7,800億円）。1年前の29億7,000万ドルの3.7倍

![図2：Nvidia の中国・香港向けの四半期の売上高](../charts/2026-12-21/fig2_nvidia_china.png)

中国・香港向けは、Nvidia の8〜10月期の売上高1,158億ドル（約18兆6,400億円）の約1割です。RTX Pro 5500 の注文額（定価で数えた額）は、中国・香港向けの四半期の売上の約3.2倍です。納期は報じられていませんが、その3四半期分を超える注文が宙に浮くことになります。

報道の5日後に上院が法案を可決しており、法案の審議やフアン CEO をめぐる報道を前にした対応とも考えられます。規制を満たした製品でも止まることがあると中国の顧客が受け止めれば、Huawei や Cambricon（中国の AI 半導体メーカー）には顧客を取り込む機会になると言えそうです。

参考：[CNBC2（Reuters）](https://www.cnbc.com/2026/12/15/nvidia-halts-china-shipments-of-ai-chips-that-comply-with-us-export-rules-sources-say.html)、[Nvidia](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/)

---

## 3. Apple、Micron の米国工場から85億ドル分のメモリ購入を約束

Apple と Micron は12月16日、Micron のバージニア州マナサス工場から、Apple が約85億ドル（約1兆3,700億円）分のメモリを買う約束を結んだと発表しました。買うのは、Apple が自社で設計する5G 通信のモデム向けの省電力メモリ（LPDDR5X）です。

- 生産は2028年に始まり、2030年より先まで続く予定。両社によると、LPDDR5X を米国でつくるのは初めて
- Micron はマナサス工場に10億ドル（約1,610億円）超を投じる。バージニア州への投資は、数年かけて合わせて35億ドル（約5,640億円）超になる
- 価格と買う量の細かい条件は示していない

Micron は工場に投じる額の8倍ほどの売り先を、投資の前に確保したことになります。Apple のジョン・ターナス CEO は「消費者向け製品のメモリは今も供給が限られている」と述べ、この契約を、米国に6,000億ドル（約96兆6,000億円）を投じる計画の一部と位置づけています。

メモリの確保と米国での部品づくりの、2つの理由が重なった契約と言えそうです。機器メーカーが2028年以降の分を数年前に押さえる例が出たことになります。

参考：[Apple](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/)、[UPI](https://www.upi.com/Top_News/US/2026/12/16/apple-micron-memory-chips-virginia/7531797451517)

---

（ドル円価格は2026年12月18日時点のレート、1ドル＝約161円で計算しています）

**出典**

[CNBC](https://www.cnbc.com/2026/12/20/senate-passed-chip-export-control-bills-nvidia-scandal-china.html)、[The Next Web](https://thenextweb.com/news/senate-passes-chip-export-controls-overwatch-match-chip-security-act)、[Tech Wire Asia](https://techwireasia.com/2026/10/asml-china-sales-q3-2026/)、[The Outpost](https://theoutpost.ai/news-story/tokyo-electron-q2-profit-jumps-27-as-ai-demand-for-semiconductor-equipment-accelerates-32910/)、[CNBC2（Reuters）](https://www.cnbc.com/2026/12/15/nvidia-halts-china-shipments-of-ai-chips-that-comply-with-us-export-rules-sources-say.html)、[Nvidia](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2027/)、[Apple](https://www.apple.com/newsroom/2026/12/micron-and-apple-expand-partnership-with-american-made-memory/)、[UPI](https://www.upi.com/Top_News/US/2026/12/16/apple-micron-memory-chips-virginia/7531797451517)
