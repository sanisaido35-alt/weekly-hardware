# ハードウェア分析：Intel受託製造は11四半期赤字、TSMCの代わりになれるか（2026年11月第4週）

> ハードウェア・ものづくり業界のニュースから1つのテーマを選び、過去の例と数字をもとに深掘りする分析号です。週の前半には、1週間の動きをまとめるニュース号を出しています。
> 業界の外の方にも読めるよう、専門的な言葉や知られていない会社には短い説明を付けています。

**この記事の要点**

- Intel は11月18日、最先端の製造プロセス「18A」で初の社外顧客と契約したと発表した。ただし受託製造部門の売上のうち社外の分は6.1%（67億ドル中4億1,100万ドル）で、TSMC の売上の約0.9%にとどまる
- 過去の2番手は、2つの形で最先端から消えた。顧客が離れた例（Samsung の A9→A10、Snapdragon）と、工場側が投資を続けられず退いた例（Intel の1回目、IBM、GlobalFoundries）。理由は、歩留まり、自社製品の優先、投資の体力の3つだった
- 見立て：2028年までに TSMC の「代わり」になる見込みは小さい。ただ、TSMC の生産枠が足りない分を「補う2番手」として残る余地はある。分かれ目は、社外の注文が2027〜2028年に一度きりでなく続くかどうか

---

## 事実：契約は1件、社外の売上は部門の6.1%

### 11月18日の発表

Intel のリップブー・タン CEO は11月18日、米オースティンで開かれた TomorrowX Summit で、最先端の製造プロセス「18A」で最初の社外顧客と契約したと明らかにしました。同社の CTO（最高技術責任者）プシュカル・ラナデ氏は X で、契約したのは18A の性能を高めた「18A-P」だと補足しています。18A-P は2026年6月に試験的な生産（リスク生産）を始めたばかりです。

顧客の名前、注文の量、価格、期間、生産開始の時期は、どれも明らかにされていません。

候補として名前が挙がっているのは Apple です。TF International Securities のアナリスト、ミンチー・クオ氏は X で、Apple が18A-P で試作を始め、早ければ2027年に下位の Mac 向けチップの出荷が始まりうると書いています。Apple も Intel も認めていません。

社外の顧客との取引は、これまでにも次のようなものがありました。

- 2026年7月21日：米ネットワーク機器大手 Fortinet の、ファイアウォール向け専用チップを Intel 4（2023年に登場した旧世代）で作ると発表。Intel 4 で名前が出た社外顧客としては初めて
- 2026年8月：日本の半導体設計会社ソシオネクストが、18A-P で特注の半導体を開発すると発表

### 部門の数字

Intel の受託製造部門「Intel Foundry」の数字は次のとおりです。売上には、Intel 自身の製品をつくる分（社内向け）が含まれます。Intel は2024年から、この部門を別の事業区分として数字を出しています。

- 2026年7〜9月期：売上高67億ドル（約1兆720億円）、営業赤字19億ドル（約3,040億円）。赤字は11四半期続いている
- 同じ期の社外の顧客からの売上：4億1,100万ドル（約658億円）。部門の売上の6.1%。4〜6月期の2億9,300万ドル（約469億円）から1億1,800万ドル増えたが、Intel 自身が決算説明会で、増えた分は主に一度きりの顧客案件によるものだと説明している
- 営業赤字は4〜6月期の約21億ドルから2億3,600万ドル（約378億円）縮んだ。Intel は、歩留まり（良品の割合）の向上と工場の稼働率の上昇を理由に挙げている
- 通年では、2024年が133億ドルの赤字、2025年が103億ドルの赤字（年次報告書）。1年で30億ドル（約23%）縮んだ
- 2025年通年の社外の売上は3億700万ドルだった

![図1：Intel Foundry の売上の内訳](../charts/2026-11-26/fig1_foundry_mix.png)

部門の売上の9割超は、Intel 自身の製品をつくる分です。

赤字がなくなる時期について、Intel の CFO（最高財務責任者）は8月に「2027年末に営業損益をゼロにする目標は変えていない」としつつ、社外の顧客が想定より早く増えれば、先行の費用がかさんで2028年末にずれ込む可能性もあると述べています。2027年もフリーキャッシュフロー（本業で稼いだお金から設備投資を引いた残り）はプラスにならない見通しです。

### 歩留まり

18A の歩留まりは公式には公表されていません。報じられている数字は次のとおりです。

- 2025年：Reuters が、2024年末時点で約5%だったと報じた（Intel は反論）。2025年には10%前後とする報道もあった
- 2026年7月：米 KeyBanc の推定として、約65%から約85%に上がったと台湾メディアなどが報じた（原本は確認できていない）
- 2026年11月18日：タン CEO が「70%」と述べたと報じられた

![図2：18A の歩留まりとして報じられた数字](../charts/2026-11-26/fig4_yield.png)

数字は報道ごとに違いますが、上がってきているとは言えそうです。ただ、18A でいま量産しているのは Intel 自身の PC 向け CPU「Panther Lake」で、設計の違う社外のチップでも同じ数字が出るとは限りません。

### TSMC との差

比べる相手の TSMC は、2026年7〜9月期の売上高が467億2,000万ドル（約7兆4,750億円）、売上総利益率（粗利率）は66.4%、営業利益率は58.7%でした。

- Intel の社外売上4億1,100万ドルは、TSMC の同じ期の売上の約0.9%（約114分の1）
- 2026年の設備投資は、TSMC が600億〜640億ドル（約9兆6,000億〜10兆2,400億円）の計画で、約200億ドル（約3兆2,000億円）と報じられる Intel の3倍強。Intel の2025年の実績は約177億ドル
- 台湾の調査会社 TrendForce によると、受託製造（ファウンドリー）の世界シェアは、2026年4〜6月期に TSMC が72.5%（1〜3月期は72.3%）で過去最高。2位の Samsung は5.9%（同6.5%）、3位の中国 SMIC が5.4%でした。Intel はこの集計の上位に入っていません

![図3：TSMC との規模の差](../charts/2026-11-26/fig2_tsmc_gap.png)

売上の棒を並べると、Intel の社外売上は線にしか見えない大きさです。

![図4：受託製造の世界シェア](../charts/2026-11-26/fig3_share.png)

TSMC の魏哲家（C.C. ウェイ）CEO は10月15日の決算説明会で、AI 向けの需要は TSMC の今の供給能力をはるかに上回っていると述べました。同社は、2nm 世代の生産能力を2027年に2倍以上にする計画です。

### 支える側

Intel には、2025年から外部の資金が入っています。

- 米政府：2025年8月、Intel 株4億3,330万株を1株20.47ドルで取得し、約9.9%の株主になった。総額89億ドルで、財源は CHIPS 法（2022年の半導体補助金の法律）の未払いの補助金など。Intel が受託製造の部門の過半を手放した場合に、さらに5%を買える権利も付いている
- Nvidia：50億ドルを出資。製造の注文を約束するものとは発表されていない

2つを合わせた139億ドルは、2025年の受託製造部門の赤字（103億ドル）の約1.3年分、2025年の設備投資（約177億ドル）の約8割です。

![図5：外部から入った資金と、赤字・設備投資](../charts/2026-11-26/fig5_funding.png)

<!-- 有料化するときは「歴史」の手前に有料エリアの線を置く想定 -->

## 歴史：2番手は「顧客が離れる」か「工場が退く」かで消えてきた

最先端の受託製造で、TSMC に次ぐ2番手が定着できるかは何度も試されてきました。消え方は2つに分かれます。

![図6：2番手が最先端から消えてきた年表](../charts/2026-11-26/fig6_timeline.png)

### 工場側が退いた例

**① Intel の1回目（2010〜2018年）：自社の CPU が優先された**

Intel が社外の半導体をつくるのは、今回が初めてではありません。時系列で並べると次のとおりです。

- 2010年11月：米 Achronix（FPGA という、買った後に回路を書き換えられる半導体の会社）の製品を、当時最先端の22nm でつくる契約を発表した（出荷は2013年2月から）。Intel が最新の工場を社外に開いたのは、これが初めてだった
- 2013年2月（2012年とする資料もある）：FPGA 大手の米 Altera と、14nm で製造する契約を結んだ。業界メディアの SemiWiki は、受託製造で最大の勝ち取りと評した
- 2015年：Intel は Altera を167億ドルで買収した。最大の社外顧客が、社内の部門になった
- 2015〜2016年：中国の Spreadtrum が14nm、韓国の LG エレクトロニクスが10nm を使うと発表された
- 10nm は当初2015年の予定だったが、量産は2019年10〜12月期にずれ込むと報じられた
- 2018年9月：Intel は、自社の CPU をつくる14nm の生産が足りなくなったとして、14nm に10億ドルを追加で投じると発表した
- 2018年12月：SemiWiki は、Intel が社外向けの受託製造の事業を閉じると伝えた

社外向けの売上の規模は公表されていません。10nm が4年ほど遅れ、自社の CPU の枠さえ足りなくなった時点で、社外に回す余地はなくなったと考えられます。

**② IBM（2014年）：お金を払って工場を手放した**

IBM は2014年10月20日、半導体の製造部門を GlobalFoundries に渡すと発表しました。IBM が15億ドルを3年かけて払って引き取ってもらう形で、税引き前で47億ドルの損失を計上しました。代わりに GlobalFoundries が IBM の一部のサーバー向け CPU を10年間つくります。IBM は研究開発では最先端にいましたが、自社の CPU だけでは工場を回す量が足りませんでした。

**③ GlobalFoundries（2018年）：7nm の開発をやめた**

GlobalFoundries は、2009年に AMD の製造部門が分かれてできた会社です。2018年8月27日、7nm の開発を無期限に止めると発表しました。

- 理由として報じられたのは、TSMC と Samsung に追いつくために新しいラインに数十億ドルずつ投じ続けることができない、という費用の問題
- 最大の顧客だった AMD は、7nm の製品（CPU の Zen 2、GPU の Navi）を TSMC でつくることにした

### 顧客が離れた例

**④ Samsung：注文は取れても、次の世代で離れた**

Samsung は、最先端で TSMC と競り合い続けている唯一の会社です。それでも大口の顧客は、次の世代で TSMC に移っています。

- 2015年：Apple の iPhone 6s の A9 チップは、Samsung（14nm）と TSMC（16nm）の2社でつくられた。チップの面積は Samsung 版が96mm²、TSMC 版が104.5mm²で、Samsung 版が約8%小さかった。どちらの会社も新しいプロセスの生産能力と歩留まりが足りず、1社では Apple の量をまかなえなかったためとみられている
- 2016年：翌年の A10 は、TSMC が1社で受けたと報じられた。アナリストや業界紙は、TSMC の新しいパッケージ技術「InFO」（チップを薄く包む技術）が決め手とみている
- 2021〜2022年：Qualcomm のスマートフォン向け最上位チップ Snapdragon 8 Gen 1 は Samsung の4nm でつくられたが、報道によると歩留まりは30〜35%にとどまった。2022年5月に出た改良版の 8+ Gen 1 は TSMC の4nm に移った

TrendForce の集計では、Samsung のファウンドリーのシェアは2019年10〜12月期に17.8%（見込み）、2020年通年で17%ほどでした。2026年4〜6月期は5.9%です。

![図7：Samsung のファウンドリーのシェア](../charts/2026-11-26/fig7_samsung_share.png)

なお、Samsung は2025年7月に Tesla から2033年末までの165億ドルの製造契約を取っています。量産は2027年後半とも報じられており、この契約が顧客の定着につながるかの答えはまだ出ていません。

### 共通すること

並べると、2番手が最先端から消えた理由は3つに集約できます。

- 歩留まり：Samsung の4nm と Snapdragon（2022年）
- 自社製品の優先と開発の遅れ：Intel の10nm と14nm の不足（2018年）
- 投資の体力：IBM（2014年）、GlobalFoundries（2018年）

一方で、2番手に注文が来たのは、2015年の A9 のように「TSMC 1社では生産能力が足りないとき」でした。そしてその注文は、TSMC の生産能力と技術が追いついた翌年に戻っています。

参考：[IEEE Spectrum](https://spectrum.ieee.org/intel-first-making-chips-for-strangers)、[SemiWiki](https://semiwiki.com/semiconductor-manufacturers/intel/7912-intel-discontinues-the-custom-foundry-business/)、[Design & Reuse](https://design-reuse.com/news/37460/spreadtrum-intel-14nm-finfet.html)、[Design & Reuse2](https://design-reuse.com/news/40366/intel-arm-10nm-foundry.html)、[Guru3D](https://www.guru3d.com/news-story/intel-10nm-delay-raises-speculation-of-foundry-business-scale-down.html)、[AnandTech](https://www.anandtech.com/show/13410)、[Bloomberg](https://www.bloomberg.com/news/articles/2014-10-19/ibm-agrees-to-pay-globalfoundries-1-5-billion-to-take-chip-unit)、[AnandTech2](https://www.anandtech.com/show/13277)、[AnandTech3](https://anandtech.com/show/9665)、[MacRumors](https://www.macrumors.com/2016/08/10/tsmc-info-wlp-apple-exclusivity/)、[AnandTech4](https://www.anandtech.com/show/17395)、[TrendForce](https://www.trendforce.com/presscenter/news/20191210-10204.html)、[eeNews Europe](https://www.eenewseurope.com/en/foundry-market-jumps-24-percent-in-2020/)、[Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/samsung-inks-usd16-5-billion-tesla-ai-chip-deal-elon-musk-says-samsung-will-produce-new-a16-chips-the-strategic-importance-of-this-is-hard-to-overstate)

## 見立て：社外売上は部門の6.1%。2番手として残るかは2027〜2028年の受注次第

### 赤字がなくなる時期は、社外の顧客とは別の話

まず、部門の赤字がいつなくなるかを、2つの方法で計算します。

- 四半期のペース：7〜9月期の赤字は19億ドルで、前の期から2億3,600万ドル縮んだ。このペースが続くと、ゼロになるのは8四半期後の2028年7〜9月期ごろ
- 通年のペース：2024年の133億ドルから2025年の103億ドルへ、1年で30億ドル縮んだ。このペースが続くと、2026年に73億ドル、2027年に43億ドル、2028年に13億ドルとなり、ゼロになるのは2029年ごろ

![図8：Intel Foundry の営業赤字の実績と単純計算](../charts/2026-11-26/fig8_loss.png)

どちらも単純な計算ですが、Intel が目標とする「2027年末」より遅い、2028年後半〜2029年という幅になります。CFO が触れた「2028年末にずれ込む可能性」と重なります。

ただ、この赤字の大半は社内向けの製造の費用です。社外の売上4億ドルが倍になっても、部門の売上の1割ほどです。赤字の縮み方は、Intel 自身の製品の歩留まりと稼働率でほぼ決まると考えられ、「2番手として残れるか」とは分けて見る必要があります。

### 2番手として残れるか：歴史の3つの理由と突き合わせる

**歩留まり：改善しているが、社外の製品ではまだ試されていない。** 報じられている70〜85%は、2022年に Qualcomm が離れた Samsung の4nm（報道で30〜35%）を大きく上回ります。ただ、18A でいま量産しているのは Intel 自身の CPU で、その数字とみられます。顧客ごとに設計の違うチップで同じ水準を出せるかは、2027年に社外の製品の量産が始まるまで分かりません。

**自社製品の優先：2018年と同じ芽が残っている。** 2018年に社外の顧客を手放したのは、自社の CPU の生産枠が足りなくなったからでした。今の Intel も、18A でまず自社の Panther Lake をつくっています。違いは、受託製造を別の事業区分にして社外の売上を毎四半期示していることと、次の世代「14A」を社外の顧客も前提に計画していることです（7月に2028年の量産に踏み切ると表明し、10月には2027年の設備投資が大きく増えるとした）。社外の顧客を後回しにしにくい仕組みにはなりましたが、生産枠の取り合いが起きないとまでは言えません。

**投資の体力：一番の違いは、政策の後押し。** IBM と GlobalFoundries は、投資を続けるお金が尽きて退きました。今の Intel には9.9%を持つ米政府がおり、「受託製造を手放したら追加で5%を買える権利」は、工場の切り離しへの歯止めとして働くと考えられます。「工場側が退く」形は2018年より起きにくいと言えそうです。ただ、外部から入った139億ドルは赤字の約1.3年分で、資金が尽きない保証にはなりません。

**注文が来る条件：TSMC の生産枠の不足は、2015年と同じ。** TSMC の CEO 自身が「需要は供給能力をはるかに上回る」と述べており、2番手に注文が回る典型的な条件がそろっています。ただし、2015年の A9 の注文は翌年に TSMC に戻りました。TSMC は2nm の生産能力を2027年に2倍以上にする計画で、不足がこの計画どおりに和らげば、「足りない分を回す」理由も薄れます。

### 結論

以上から、**「2028年までに TSMC の代わりになる見込みは小さい。ただ、工場が退く形での撤退は2018年より起きにくく、TSMC の生産枠が足りない分を補う2番手として残る余地はある」**というのが今回の見立てです。

TSMC の売上は Intel の社外売上の約114倍、2026年の設備投資は Intel の3倍強で、この差は数年では埋まりません。一方で、2番手に求められるのは同じ規模ではなく、「次の世代も同じ顧客から注文が来るか」です。Samsung は A9 でも Snapdragon でもここでつまずきました。Intel の最初の答えは、18A-P の顧客の量産（早くて2027年）と、14A に社外の顧客が付くか（量産は2028年の計画）で出てきます。

半導体を買う側にとっては、2027年までは TSMC の生産枠をどう押さえるかが引き続き最大の課題で、Intel は「2028年以降の選択肢」と考えられます。

参考：[The Next Web](https://thenextweb.com/news/intel-ceo-lip-bu-tan-says-intel-has-signed-its-first-outside-18a-customer)、[DCD](https://www.datacenterdynamics.com/en/news/intel-secures-first-external-customer-for-18a-p-process-node/)、[Notebookcheck](https://www.notebookcheck.net/Apple-M7-tipped-to-be-manufactured-by-Intel-Foundry.1173260.0.html)、[Wccftech](https://wccftech.com/apple-has-handed-intel-a-once-in-a-generation-foundry-lifeline-claims-analyst-but-80-of-the-orders-hinge-on-a-single-iphone-chip/)、[Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/intel-4-gets-its-first-foundry-customer-in-fortinet-three-years-after-intel-scoped-the-node-to-meteor-lake)、[Motley Fool](https://www.fool.com/earnings/call-transcripts/2026/10/30/intel-intc-q3-2026-earnings-call-transcript/)、[SEC](https://www.sec.gov/Archives/edgar/data/50863/000005086326000060/intc014890-arsa.pdf)、[TSMC](https://investor.tsmc.com/english/quarterly-results/2026/q3)、[CRN Asia](https://www.crnasia.com/news/2026/components-and-peripherals/tsmc-third-quarter-revenue-tops-guidance-as-ceo-says-ai-dema)、[TrendForce](https://www.trendforce.com/presscenter/news/20260909-13225.html)、[The Register](https://www.theregister.com/2025/08/23/us_government_snaps_up_10/)、[DCD2](https://www.datacenterdynamics.com/en/news/us-government-takes-10-stake-in-intel/)

## 反対の見方とリスク

### 「量が小さすぎる」という見方

- 米 Bernstein のマーク・リー氏は、報じられている Apple と Intel の取引について、量は「小さい」とみており、Intel が TSMC との差を縮めている兆しはないとしています
- 18A は、名前から受ける印象より、TSMC の1つ前の世代（3nm 級）に近いという見方もあります。一方で米 Northland のガス・リチャード氏は、Intel はまもなく TSMC と同じ水準の製造技術を持つとみており、評価は分かれています

### 今月の出来事とのつながり

- **TSMC の生産枠が空く動き**：11月19日に発効した米国の新しい輸出規制を受け、TSMC が中国の設計会社からの16nm 以下の注文を、輸出許可を取るまで止めたとロイターが報じました。中国の顧客は TSMC の売上の5%（2026年7〜9月期）と小さいものの、その分の枠は他の顧客に回せます。TSMC の不足が和らぐほど、2番手に回る注文は減ります
- **AI 需要の前提**：11月20日には、米証券取引委員会（SEC）が Nvidia の会計を調べているとロイターが報じました（ロイターは、調査は不正の証拠ではないとも書いています）。米国の半導体株の ETF「SOXX」は、9月30日から11月20日までに約34.5%下がりました（米 Benzinga によると、これより大きい2カ月の下げは2001年の35.1%だけ）。AI 向けの投資が鈍れば TSMC の不足も和らぎ、Intel に注文が回る条件が崩れます
- **Fab 28 の爆発（10月）**：イスラエルの工場で10月に爆発が起き、Intel は2026年10〜12月期と2027年1〜3月期に合わせて約6億ドル（約960億円）の売上を失うと見込んでいます。18A の工場とは別ですが、安定した稼働は受託製造の顧客が最も気にする点の1つです
- **Samsung の2nm**：Samsung はテイラー工場で2nm の試験生産を2026年末までに始める計画と報じられています。「TSMC 以外の最先端」の座は、Intel と Samsung の取り合いでもあります

参考：[Wccftech](https://wccftech.com/tsmc-to-shrug-off-apples-pivot-to-intel-fabs-for-the-m7-and-a21-chips-as-bernstein-calls-the-deals-18a-p-node-volumes-too-small-to-matter/)、[Wccftech2](https://wccftech.com/intel-is-the-only-alternative-to-tsmc-and-will-be-a-leader-in-advanced-packaging-claims-a-wall-street-analyst/)、[Yahoo Finance](https://finance.yahoo.com/technology/ai/articles/tsmc-halting-china-chip-orders-131332877.html)、[Reuters](https://www.investing.com/news/economy-news/exclusiveus-secs-nvidia-probe-is-examining-potential-accounting-issues-sources-say-5042460)、[Benzinga](https://www.tradingview.com/news/benzinga:4f3699961094b:0-semiconductor-stocks-heading-for-worst-2-month-slump-since-2001-as-nvidia-anthropic-and-the-ai-trade-crack-this-week-on-wall-street/)、[DCD](https://www.datacenterdynamics.com/en/news/intel-says-israel-fab-explosion-will-cost-company-600m-in-losses-as-q3-26-revenue-hits-165bn/)、[Tom's Hardware](https://tomshardware.com/tech-industry/samsungs-fab-roadmap-examined)

## 今後見ておきたいポイント

- **顧客の名前と規模**：18A-P の顧客が名前と量を公表するか。一度きりの試作か、量産の長期契約か
- **2026年10〜12月期の決算（2027年1月下旬の見込み）**：一度きりの案件を除いた社外の売上が、4億1,100万ドルから増えるか
- **14A の顧客**：試験的な生産は2027年後半、量産は2028年の計画。社外の顧客の名前はまだ出ていない。ここが「次の世代も残るか」の最初の答えになる
- **TSMC の生産枠**：2nm の生産能力を2027年に2倍以上にする計画が予定どおり進むか
- **Samsung のテイラー工場**：2nm の試験生産が2026年末までに始まるか

---

（ドル円価格は2026年11月20日時点のレート、1ドル＝約160円で計算しています）

**出典**

[The Next Web](https://thenextweb.com/news/intel-ceo-lip-bu-tan-says-intel-has-signed-its-first-outside-18a-customer)、[DCD](https://www.datacenterdynamics.com/en/news/intel-secures-first-external-customer-for-18a-p-process-node/)、[Notebookcheck](https://www.notebookcheck.net/Apple-M7-tipped-to-be-manufactured-by-Intel-Foundry.1173260.0.html)、[Wccftech](https://wccftech.com/apple-has-handed-intel-a-once-in-a-generation-foundry-lifeline-claims-analyst-but-80-of-the-orders-hinge-on-a-single-iphone-chip/)、[Tom's Hardware](https://www.tomshardware.com/tech-industry/semiconductors/intel-4-gets-its-first-foundry-customer-in-fortinet-three-years-after-intel-scoped-the-node-to-meteor-lake)、[Motley Fool](https://www.fool.com/earnings/call-transcripts/2026/10/30/intel-intc-q3-2026-earnings-call-transcript/)、[Intel](https://www.sec.gov/Archives/edgar/data/50863/000005086326000060/intc014890-arsa.pdf)、[DCD2](https://www.datacenterdynamics.com/en/news/intel-says-israel-fab-explosion-will-cost-company-600m-in-losses-as-q3-26-revenue-hits-165bn/)、[TSMC](https://investor.tsmc.com/english/quarterly-results/2026/q3)、[CRN Asia](https://www.crnasia.com/news/2026/components-and-peripherals/tsmc-third-quarter-revenue-tops-guidance-as-ceo-says-ai-dema)、[TrendForce](https://www.trendforce.com/presscenter/news/20260909-13225.html)、[The Register](https://www.theregister.com/2025/08/23/us_government_snaps_up_10/)、[DCD3](https://www.datacenterdynamics.com/en/news/us-government-takes-10-stake-in-intel/)、[IEEE Spectrum](https://spectrum.ieee.org/intel-first-making-chips-for-strangers)、[SemiWiki](https://semiwiki.com/semiconductor-manufacturers/intel/7912-intel-discontinues-the-custom-foundry-business/)、[Design & Reuse](https://design-reuse.com/news/37460/spreadtrum-intel-14nm-finfet.html)、[Design & Reuse2](https://design-reuse.com/news/40366/intel-arm-10nm-foundry.html)、[Guru3D](https://www.guru3d.com/news-story/intel-10nm-delay-raises-speculation-of-foundry-business-scale-down.html)、[AnandTech](https://www.anandtech.com/show/13410)、[Bloomberg](https://www.bloomberg.com/news/articles/2014-10-19/ibm-agrees-to-pay-globalfoundries-1-5-billion-to-take-chip-unit)、[AnandTech2](https://www.anandtech.com/show/13277)、[AnandTech3](https://anandtech.com/show/9665)、[MacRumors](https://www.macrumors.com/2016/08/10/tsmc-info-wlp-apple-exclusivity/)、[AnandTech4](https://www.anandtech.com/show/17395)、[TrendForce2](https://www.trendforce.com/presscenter/news/20191210-10204.html)、[eeNews Europe](https://www.eenewseurope.com/en/foundry-market-jumps-24-percent-in-2020/)、[Tom's Hardware2](https://www.tomshardware.com/tech-industry/semiconductors/samsung-inks-usd16-5-billion-tesla-ai-chip-deal-elon-musk-says-samsung-will-produce-new-a16-chips-the-strategic-importance-of-this-is-hard-to-overstate)、[Tom's Hardware3](https://tomshardware.com/tech-industry/samsungs-fab-roadmap-examined)、[Wccftech2](https://wccftech.com/tsmc-to-shrug-off-apples-pivot-to-intel-fabs-for-the-m7-and-a21-chips-as-bernstein-calls-the-deals-18a-p-node-volumes-too-small-to-matter/)、[Wccftech3](https://wccftech.com/intel-is-the-only-alternative-to-tsmc-and-will-be-a-leader-in-advanced-packaging-claims-a-wall-street-analyst/)、[Yahoo Finance](https://finance.yahoo.com/technology/ai/articles/tsmc-halting-china-chip-orders-131332877.html)、[Reuters](https://www.investing.com/news/economy-news/exclusiveus-secs-nvidia-probe-is-examining-potential-accounting-issues-sources-say-5042460)、[Benzinga](https://www.tradingview.com/news/benzinga:4f3699961094b:0-semiconductor-stocks-heading-for-worst-2-month-slump-since-2001-as-nvidia-anthropic-and-the-ai-trade-crack-this-week-on-wall-street/)
