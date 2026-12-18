# 今週のハードウェアニュース（2026年11月第2週）

> この記事は、1週間のハードウェア・ものづくり関連のニュースから注目のものを選んで解説する、週1回のまとめです。
> ガジェット、クラウドファンディング、ハードウェアスタートアップの動きを、専門知識がなくても読めるように紹介します。

**今週のヘッドライン**

- メモリ高騰で Apple の粗利率見通しは最大2.9ポイント減（47.9%→45〜46%）
- Raspberry Pi 5（16GB）は385ドルに値上げ、発売時の120ドルの3.2倍
- ハード開発AIの Nominal が2億4,000万ドル調達、評価額は8か月で3倍の30億ドル
- 分析：DRAM は約40年で3回「不足→余り」を繰り返した。今回の底は2028年以降か

---

## 1. メモリ高騰で Apple の粗利率見通しは47.9%→45〜46%、Raspberry Pi 5（16GB）は120ドル→385ドルに

11月3日に予約が始まった小型コンピューター「Flipper One」は、メーカーが5月に目標としていた350ドル（約5万5,000円）未満から、379ドル（約6万円）に価格が上がりました。メーカーはその理由を「メモリ（RAM）の値上がりで採算が合わなくなったから」と説明しています。同じ問題は、もっと大きな会社の数字にも表れています。

### Apple：粗利率見通しを最大2.9ポイント引き下げ、購入義務は3か月で330億ドル増

Apple は11月2日の決算説明会で、メモリの値上がりが続いていることを説明しました。報道によると、主なポイントは次のとおりです。

- ジョン・ターナス CEO はメモリの価格を「前例のない（unprecedented）」水準と表現し、12月までの四半期は9月までの四半期より厳しくなるとした
- 12月以降もメモリの購入価格は上がり続ける見通しだと述べた
- 部品などの製造に関する購入の約束額（購入義務）は、6月から9月の四半期にかけて330億ドル（約5兆2,000億円）増えた
- 売上総利益率（粗利率）の見通しは、9月までの四半期の47.9%から、12月までの四半期は45〜46%に下がる。主な理由はメモリ費用の増加
- 12月までの四半期は、メモリの問題で Mac と iPad の供給が制約される

Apple は世界でも有数の部品調達力を持つ会社です。その Apple でも利益率の見通しを2〜3ポイント下げる規模の影響が出ている、という点が今回のニュースの重みです。

参考：[Flipper One の予約開始と価格（pasqualepillitteri.it）](https://pasqualepillitteri.it/en/news/29920/flipper-one-pre-orders-379-dollar-price)、[Apple Dodges Question on More Price Hikes as Memory Costs Climb（MacRumors）](https://www.macrumors.com/2026/11/02/apple-memory-costs-increase-december/)

### Raspberry Pi：16GB モデルは80ドル値上げの385ドル、発売から22か月で3.2倍

小型コンピューター「Raspberry Pi 5」のメモリ16GB版が、11月2日に80ドル（約1万3,000円）値上げされ、305ドル（約4万8,000円）から385ドル（約6万1,000円）になりました。

Raspberry Pi は、教育や電子工作で広く使われている、2012年発売の手のひらサイズのコンピューターです。

このモデルは2025年1月に120ドル（約1万9,000円）で発売されたので、2年足らずで3倍を超えたことになります。報道によると、Raspberry Pi 側は「16GB の DRAM にほかの調達先がない」ことを理由に挙げています。

値上げは今回で4回目です。

- 2025年1月：120ドル（発売時）
- 2025年12月：145ドル（＋25ドル）
- 2026年2月：205ドル（＋60ドル）
- 2026年4月：305ドル（＋100ドル）
- 2026年11月：385ドル（＋80ドル）

1回あたりの値上げ幅は最初の25ドルから最大100ドルに広がり、2025年12月以降は2〜7か月おきに値上げが続いています。Raspberry Pi はもともと「安く手に入るコンピューター」であることが価値の中心でした。その製品の値段が、11か月で2.7倍（145ドル→385ドル）になったことに、今回のメモリ不足の広がりが表れています。

参考：[Raspberry Pi 5 16GB Now Costs $385（Circuit Digest）](https://circuitdigest.com/news/raspberry-pi-5-16gb-now-costs-385-more-than-three-times-its-120-launch-price)、[205ドルへの値上げ（Tom's Hardware）](https://www.tomshardware.com/raspberry-pi/raspberry-pi-5-price-increases-drastically-as-ai-shortage-bites-16gb-version-now-usd205-second-price-increase-in-three-months-over-70-percent-more-expensive-than-original-msrp)、[305ドルへの値上げ（BGR）](https://bgr.com/2150106/raspberry-pi-cost-ram-crisis/)

### 背景：7〜9月のスマホ出荷は前年比22.0%減の2億5,530万台、メモリ費用は約350%上昇

少し前のデータですが、背景として押さえておきたい数字があります。調査会社 IDC が10月14日（米国時間）に出した速報によると、2026年7〜9月の世界のスマートフォン出荷台数は2億5,530万台で、前の年の同じ時期より22.0%減りました。IDC が記録している中で、四半期として最も大きな落ち込みです。

IDC はその理由として、メモリの費用が前の年から約350%上がっていることを挙げています。

参考：[IDC：Smartphone shipments decline in 3Q26](https://www.idc.com/resource-center/press-releases/smartphone-shipments-decline-3q26/)

---

## 2. 試験データ分析AIの Nominal が2億4,000万ドル調達、評価額は8か月で10億ドル→30億ドル

アメリカ・テキサス州オースティンの Nominal（ノミナル）が11月9日、シリーズCで2億4,000万ドル（約380億円）を調達したと発表しました。企業としての評価額は30億ドル（約4,700億円）です。

Nominal は、飛行機やロケットエンジン、ドローンなどの試作品から出る、センサーの数値、ログ、映像といったばらばらの試験データをまとめ、AI で分析するソフトウェアを作る創業4年ほどの会社です。

報道によると、主なポイントは次のとおりです。

- 調達を主導したのは Lightspeed Venture Partners、共同で主導したのは Insight Partners。Sequoia、General Catalyst、Founders Fund、Lockheed Martin Ventures なども出資している
- 2026年3月の時点の評価額は10億ドル（約1,600億円）で、約8か月で3倍になった
- 利用している組織は、民間と政府を合わせて80以上。大手防衛企業7社のうち5社が顧客
- 名前が出ている顧客には、防衛テックの Anduril、造船の Huntington Ingalls Industries などがある
- 10月には米空軍から、7,120万ドル（約112億円）の「STRATFI」の対象に選ばれている。STRATFI は、有望な技術を持つ企業に空軍が資金を出す仕組みで、民間からも同程度の資金を集めることが条件になっている
- 共同創業者でCEOのキャメロン・マッコード氏は元米海軍の潜水艦士官で、Anduril の出身

11月2日前後には、衛星の地上局を作る Northwood Space が3億7,500万ドル（約590億円）、極超音速ミサイルを作るドイツの Hypersonica が1億ユーロを集めるなど、ハードウェアの大型の資金調達は宇宙・防衛・半導体に集まっています。Nominal の顧客の顔ぶれを見ると、その流れの延長線上にある会社と言えそうです。

参考：[11月2日の資金調達ニュースまとめ（Tech Startups）](https://techstartups.com/2026/11/02/startup-funding-news-today-november-2-2026-northwood-space-hypersonica-roboscience-more/)、[AI hardware startup Nominal triples valuation to $3B in 8 months（TechCrunch）](https://techcrunch.com/2026/11/09/ai-hardware-startup-nominal-triples-valuation-to-3b-in-8-months/)、[SiliconANGLE](https://siliconangle.com/2026/11/09/ai-powered-hardware-testing-and-engineering-startup-nominal-raises-240m-at-3b-valuation/)

---

<!-- ここから下を note の有料エリアにする想定 -->

## 今週の分析：メモリ不足は「いつか来た道」なのか

ここからは、今週のニュースを過去の出来事と並べて考えます。

### 事実：今わかっていること

まず、ここまでの事実を整理します。

- メモリの値上がりは、Apple のような大手の利益率と供給にまで影響している
- Raspberry Pi や Flipper のような、中小のハードウェアメーカーの価格にも直接出ている
- スマートフォンの出荷は、四半期として記録上最大の落ち込みになった
- 調査会社 TrendForce は、10〜12月期も DRAM の契約価格（メーカーと大口の買い手が四半期ごとなどに決める取引価格）が前の四半期より上がると予測している（9月時点の予測では10〜15%、10月の報道では約20%）。10月の報道によると、上がり幅は4〜6月期の約80%、7〜9月期の約40%から縮んでいる

### 歴史：DRAM は約40年で少なくとも3回、「不足と値上がり」のあとに「余りと値下がり」が来た

DRAM の市場には、昔から「シリコンサイクル」と呼ばれる波があります。代表的な例を3つ挙げます。

**① 1988年の DRAM 不足：256K DRAM は1年で約4倍、日本メーカーは米国の圧力で減産**

1980年代半ば、DRAM の世界市場は NEC、日立製作所、東芝、富士通などの日本メーカーが8〜9割を握っていました（資料により8割、9割と幅があります）。

流れを時系列で並べると、次のとおりです。

- **1985年6月**：米国半導体工業会（SIA）が、日本メーカーのダンピング（不当な安売り）を通商法301条で提訴
- **1986年9月**：日米半導体協定を締結。日本のメーカーは、製造コストに適正な利益を上乗せした下限価格（公正市場価格、FMV）を下回って売れなくなり、通産省（今の経済産業省）が各社のコストと価格を監視した
- **1987年2月**：通産省が各社に20%の減産を指導。3月23日には、さらに11%の追加減産を指導したと報じられた。協定を守っている姿勢を示し、米国の制裁を避ける狙いがあった
- **1987年3月27日**：それでも米国は「日本が協定を守っていない」として、日本製のパソコン、カラーテレビ、電動工具など約3億ドル分に100%の報復関税をかけると発表（4月17日に発動）

つまり、日本メーカーは自分から生産を抑えたのではなく、協定と米国の制裁の圧力を背景にした通産省の指導によって抑えさせられた、というのが実態に近いと考えられます。ただし当時の報道では、通産省には各社をシェア争いから利益重視に切り替えさせる狙いもあったとされています。

ちょうどこの時期は、256Kビットから1MビットへのDRAMの世代交代と、パソコン需要の伸びが重なっていました。その結果、不足は次の数字に表れました。

- 256K DRAM の価格は、1987年10月の約1.80ドルから、1988年3月にはスポット市場で最大8ドルまで上昇（約4.4倍）
- 1M DRAM は15ドルから40ドルに上昇（約2.7倍）
- 別の集計では、256K DRAM は2.95ドルから12.45ドル（約4.2倍）に上がり、1988年はほぼ1年その水準が続いた
- メモリの1メガバイトあたりの価格は、1988年7月の1か月だけで199ドルから505ドル（約2.5倍）に跳ね上がった
- 当時のメモリ工場の稼働率は約95%で、増産の余地はほとんどなかった

このとき得をしたのが韓国のメーカーです。下限価格の仕組みは韓国製品には適用されなかったため、日本製が高く止まる中で、韓国製は売り込みやすくなりました。

その代表が Samsung です。1986年に1M DRAM の量産を始め、1992年には64M DRAM の開発に日本勢とほぼ同時に成功し、同じ年に DRAM の世界シェアで日本メーカーを抜いて1位になりました。その後30年以上、DRAM の首位をほぼ守り続けています。2017年には、メモリの値上がりを追い風に、半導体全体の売上高でも612億ドル（世界シェア14.6%）となり、1992年から首位だった Intel（577億ドル）を初めて抜きました。

供給不足は、作り手の顔ぶれが入れ替わるきっかけになったのです。

参考：[日米半導体協定（半導体産業人協会）](http://www.shmj.or.jp/museum2010/exhibi074.htm)、[1988年の DRAM 不足（Christian Science Monitor、1988年3月28日）](https://www.csmonitor.com/1988/0328/fchip.html)、[The Year That the Entire Computer Industry Ran Out of Memory（Vice）](https://www.vice.com/en/article/the-year-that-the-entire-computer-industry-ran-out-of-memory/)、[通産省の減産指導（Nature、1987年4月）](https://www.nature.com/articles/326427b0.pdf)、[レーガン大統領の制裁発表（1987年3月27日）](https://www.reaganlibrary.gov/research/speeches/032787e)、[日本の DRAM、「安すぎる」と非難され…（日経xTECH）](https://xtech.nikkei.com/dm/article/COLUMN/20131225/324816/?P=5)、[Samsung の DRAM 首位（TheElec）](https://thelec.net/news/articleView.html?idxno=1768)、[Samsung の1988〜1992年（Samsung Newsroom）](https://news.samsung.com/global/the-worlds-first-dual-deck-vcr-completed-and-massive-chinese-production-begins-1988-1992)、[Gartner：2017年の半導体売上高ランキング（Design & Reuse）](https://us.design-reuse.com/news/43325/2017-top-10-semiconductor-vendors-by-revenue-worldwide.html)

**② 2017〜2018年の「スーパーサイクル」**

スマートフォンの大容量化とデータセンターの増加で DRAM の需要が伸び、価格が上がりました。Samsung の2018年の営業利益は58兆8,900億ウォンで、2年続けて過去最高となり、その約4分の3を半導体部門が稼ぎました。ところが2019年には一転して、DRAM の価格は1年で累計50%以上下がりました（TrendForce）。1〜3月期だけで約30%の下落で、2011年以来の大きな落ち込みでした。各社が増やした生産能力が、需要の伸びが鈍ったところで一斉に効いてきたためです。

**③ 2021〜2023年の需要の山と、その後の急落**

コロナ禍で半導体全体が不足し、自動車の生産が止まるほどの騒ぎになりました（不足の中心は自動車向けなどのロジック半導体でした）。在宅勤務の広がりでパソコンやスマートフォンも売れ、メモリの需要も膨らみました。しかし2022年後半からはその需要が一気に落ち、メモリは余りました。2023年の営業損益は、Samsung の半導体部門が約14兆9,000億ウォンの赤字、SK hynix が7兆7,300億ウォンの赤字でした。Samsung は2023年4月、それまで否定してきた減産に踏み切っています。

3つに共通するのは、**「不足と値上がり」のあとに、ほぼ必ず「余りと値下がり」が来ている**ことです。きっかけは、②のように各社の増産が遅れて効いてくる場合もあれば、③のように需要が急に落ちる場合もあります。工場を建ててから量産が始まるまでに2〜3年かかるため、供給は需要の変化にいつも遅れてついていく。この構造が波を生みます。

参考：[日米半導体協定（Wikipedia）](https://ja.wikipedia.org/wiki/日米半導体協定)、[TrendForce 9月30日の予測](https://www.trendforce.com/presscenter/news/20260930-13258.html)

### 見立て：今回も波は来る。ただし底は、供給増の効果が出る2028年以降にずれ込む可能性

この歴史から考えると、今回のメモリ不足もいずれは落ち着き、どこかで供給過剰に転じる可能性は高いと考えられます。各社はすでに新しい工場への投資を進めています。ただ、米メモリ大手の Micron は「2027年と2028年は供給がさらに厳しくなる」との見方を示しており、新しい工場の効果が本格的に出てくるのは早くても2028年以降と考えられます。

ただし、今回は過去の波とは違う点が2つあります。

**1つ目は、需要の中心が AI のデータセンターであることです。** 過去の不足は、パソコンやスマートフォンといった消費者向けの製品の需要が引き金でした。消費者の需要は景気で上下しやすく、それが急落の原因にもなりました。今回の需要の中心は、巨大IT企業による AI 向けの設備投資です。この投資が続く限り、需要の落ち込みは過去より緩やかになるかもしれません。

**2つ目は、HBM（広帯域メモリ）の存在です。** AI 向けの GPU に積まれる HBM は、同じ容量を作るのに、通常の DRAM（DDR5）の約3倍のウエハー（半導体の材料となる円盤）を使います。Micron は「HBM を100ビット作ると、通常の DRAM が約300ビット作れなくなる」という趣旨の説明をしており、世代が進むほどこの差は広がるとしています。メモリメーカーが利益率の高い HBM に生産を振り向けるほど、パソコンやスマートフォン、Raspberry Pi のような製品に回る通常の DRAM は少なくなります。

この2点から、**「波は来るが、底が来るのは過去のパターンより遅く、その間は中小メーカーほど苦しい」** というのが今回の見立てです。大手がメモリを長期契約で押さえる一方で、調達力の弱い中小メーカーやクラウドファンディングの製品が値上げや延期に追い込まれる、という形が考えられます。

参考：[Samsung の2018年決算（Engadget）](https://www.engadget.com/2019-01-31-samsung-earnings-q4-2018.html)、[2019年の DRAM 価格下落（SemiMedia）](https://www.semimedia.cc/8069.html)、[2019年1〜3月期の下落（TrendForce）](https://trendforce.com/presscenter/news/20190121-10096.html)、[Samsung・SK hynix の2023年の赤字（Korea JoongAng Daily）](https://www.koreajoongangdaily.com/business/industry/Samsung-SK-hynix-suffer-16-billion-loss-in-chip-business-rewind-2023/10953071)、[SK hynix の2023年決算（TechPowerUp）](https://techpowerup.com/318279/sk-hynix-reports-financial-results-for-2023-4q23)、[Samsung の減産（KED Global）](https://amp.kedglobal.com/newsAmp/ked202304070005)、[HBM と DDR5 のウエハー差（Tom's Hardware）](https://www.tomshardware.com/tech-industry/semiconductors/micron-says-the-silicon-gap-between-hbm-and-ddr5-is-widening-with-every-generation)、[Micron の見通し（Computerworld）](https://www.computerworld.com/article/4229635/memory-squeeze-set-to-tighten-through-2028-micron-says-3.html)

### 反対の見方とリスク

この見立てには、反対の見方もあります。

- **AI 投資の減速と米中間選挙**：AI 向けの設備投資が想定より早く鈍れば、需要が急に落ち、2019年や2023年のような急落が早めに来る可能性があります。その引き金になりうるのが、11月3日の米中間選挙です。
  - 民主党が上下両院で多数を取った
  - CNBC の有権者調査では、有権者の56%が「データセンターが投票の決定的、または大きな要因になった」と答えた
  - 10州で41件あったデータセンター関連の住民投票は、1件を除いてすべて建設に反対・規制する側が勝った
  - 選挙後の11月5日、Micron の株価は17.5%、Nvidia は9.3%下落した
  - 米調査会社 Yorkville Ives & Co. のダン・アイブス氏は、巨大IT企業の設備投資の伸びのピークを、2028〜2029年から2027年に前倒しする見方に変えた
  - 一方で、Barclays は「反対は地域ごとのもので、建設は止まるのではなく高くつくようになる」とみており、OpenAI の CFO（最高財務責任者）サラ・フライヤー氏も、選挙結果で大きく変わったとは考えていないと述べている
  - データセンターの建設が遅れれば、HBM やサーバー向け DRAM の需要の伸びも鈍ります。民主党が多数となった議会のもとで、規制や許認可がどこまで厳しくなるかが、メモリ需要の前提を左右します。
- **需要の「先食い」**：値上がりを恐れて各社がメモリを多めに買い込んでいる場合、在庫が積み上がり、どこかで買い控えが起きます。IDC も、需要が弱いままなら2027年に向けて在庫が積み上がる可能性を指摘しています。
- **数字のぶれ**：メモリの値上がり幅については、調査会社や報道によって数字がかなり違います。この記事で挙げた数字も、前提によって変わりうるものです。

参考：[AI stocks hammered by midterm shock（CNBC）](https://www.cnbc.com/2026/11/06/ai-data-center-midterms-selloff.html)、[Voters rebuff data centers in every ballot measure except one（CNBC）](https://www.cnbc.com/2026/11/04/data-center-ballot-measures-2026-midterm.html)、[OpenAI will keep investing in AI data centers（CNBC）](https://www.cnbc.com/2026/11/06/open-ai-data-centers-election.html)

### Nominal の話も「いつか来た道」

2つ目のニュースの Nominal にも、似た前例があります。

1980年代、半導体チップの設計が人の手に負えないほど複雑になったとき、チップの設計を助けるソフトウェアの会社が生まれました。今の Synopsys（1986年設立）や Cadence（1988年発足）です。これらは EDA（電子設計自動化）と呼ばれる分野になり、今では半導体産業に欠かせない存在になっています。

飛行機やロケット、ドローンのような機械の開発も、センサーやソフトウェアが増えて複雑になり、人の手で試験データを追いきれなくなってきました。Nominal への大きな出資は、**「物理的な機械の開発にも、EDA にあたる道具の市場が生まれるのではないか」** という期待の表れと読むことができます。

一方で、EDA が大きな産業になったのは、半導体という巨大な市場があり、どのメーカーも同じような設計の手順を踏んでいたからです。飛行機、原子炉、ドローンでは、開発の手順も規制もばらばらです。共通の道具として広がるのか、防衛向けの特化型にとどまるのかは、まだわかりません。

参考：[Synopsys（Wikipedia）](https://en.wikipedia.org/wiki/Synopsys)、[Cadence Design Systems（Wikipedia）](https://en.wikipedia.org/wiki/Cadence_Design_Systems)

### 今後見ておきたいポイント

- **メモリメーカーの設備投資の発表**：Samsung、SK hynix、Micron が通常の DRAM の増産にどこまで踏み込むか。増産の発表が相次げば、2〜3年後の供給過剰の芽になる
- **TrendForce などの契約価格**：値上がり幅が縮み始めるか。上がり幅は4〜6月期の約80%→7〜9月期の約40%→10〜12月期の約20%（予測）と縮んでいる。この縮小が続くか
- **中小メーカーの値上げ・延期**：Raspberry Pi や Flipper のような会社が、次にどう動くか。クラウドファンディングの製品の価格や発送の延期にも表れやすい
- **AI 向け投資の勢い**：巨大IT企業の設備投資計画と、民主党が多数となった議会でのデータセンター規制の議論。ここが鈍ると、需要の前提が崩れる

（ドル円価格は2026年11月4日時点のレート、1ドル＝約158円で計算しています）

---

### 出典

- Flipper One の価格：[pasqualepillitteri.it](https://pasqualepillitteri.it/en/news/29920/flipper-one-pre-orders-379-dollar-price)
- Apple の決算説明会：[MacRumors](https://www.macrumors.com/2026/11/02/apple-memory-costs-increase-december/)
- Raspberry Pi 5 16GB の値上げ：[Phoronix](https://phoronix.com/news/Raspberry-Pi-5-16GB-385)、[Circuit Digest](https://circuitdigest.com/news/raspberry-pi-5-16gb-now-costs-385-more-than-three-times-its-120-launch-price)
- スマートフォン出荷台数：[IDC](https://www.idc.com/resource-center/press-releases/smartphone-shipments-decline-3q26/)
- 過去の DRAM サイクル（2018〜2023年）：[Engadget](https://www.engadget.com/2019-01-31-samsung-earnings-q4-2018.html)、[SemiMedia](https://www.semimedia.cc/8069.html)、[TrendForce](https://trendforce.com/presscenter/news/20190121-10096.html)、[Korea JoongAng Daily](https://www.koreajoongangdaily.com/business/industry/Samsung-SK-hynix-suffer-16-billion-loss-in-chip-business-rewind-2023/10953071)、[TechPowerUp](https://techpowerup.com/318279/sk-hynix-reports-financial-results-for-2023-4q23)、[KED Global](https://amp.kedglobal.com/newsAmp/ked202304070005)
- HBM のウエハー消費：[Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/micron-says-the-silicon-gap-between-hbm-and-ddr5-is-widening-with-every-generation)
- メモリ不足の見通し：[Micron（Computerworld）](https://www.computerworld.com/article/4229635/memory-squeeze-set-to-tighten-through-2028-micron-says-3.html)
- DRAM 契約価格の予測：[TrendForce 9月30日](https://www.trendforce.com/presscenter/news/20260930-13258.html)、[TrendForce](https://www.trendforce.com/news/2026/10/20/news-dram-prices-seen-rising-20-qoq-in-4q26-despite-slower-gains-ai-demand)
- 11月2日前後の資金調達：[Tech Startups](https://techstartups.com/2026/11/02/startup-funding-news-today-november-2-2026-northwood-space-hypersonica-roboscience-more/)
- 1988年の DRAM 不足と日米半導体協定：[半導体産業人協会](http://www.shmj.or.jp/museum2010/exhibi074.htm)、[Christian Science Monitor](https://www.csmonitor.com/1988/0328/fchip.html)、[Vice](https://www.vice.com/en/article/the-year-that-the-entire-computer-industry-ran-out-of-memory/)、[Nature](https://www.nature.com/articles/326427b0.pdf)、[Reagan Library](https://www.reaganlibrary.gov/research/speeches/032787e)、[日経xTECH](https://xtech.nikkei.com/dm/article/COLUMN/20131225/324816/?P=5)
- Samsung の DRAM 首位と半導体売上高：[TheElec](https://thelec.net/news/articleView.html?idxno=1768)、[Gartner（Design & Reuse）](https://us.design-reuse.com/news/43325/2017-top-10-semiconductor-vendors-by-revenue-worldwide.html)
- 米中間選挙と AI データセンター：[CNBC（株価）](https://www.cnbc.com/2026/11/06/ai-data-center-midterms-selloff.html)、[CNBC（住民投票）](https://www.cnbc.com/2026/11/04/data-center-ballot-measures-2026-midterm.html)、[CNBC（OpenAI）](https://www.cnbc.com/2026/11/06/open-ai-data-centers-election.html)
- Nominal の資金調達：[TechCrunch](https://techcrunch.com/2026/11/09/ai-hardware-startup-nominal-triples-valuation-to-3b-in-8-months/)、[SiliconANGLE](https://siliconangle.com/2026/11/09/ai-powered-hardware-testing-and-engineering-startup-nominal-raises-240m-at-3b-valuation/)
