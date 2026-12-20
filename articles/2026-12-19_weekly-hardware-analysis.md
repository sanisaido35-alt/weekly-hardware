# ハードウェア分析：AI専用チップはGPUの座をどこまで奪うか（2026年12月第3週）

> ハードウェア・ものづくり業界のニュースから1つのテーマを選び、過去の例と数字をもとに深掘りする分析号です。日曜に出し、平日の毎朝には、ニュースをまとめるニュース号を出しています。
> 業界の外の方にも読めるよう、専門的な言葉や知られていない会社には短い説明を付けています。

**この記事の要点**

- 何の話か：AI を動かす半導体には、Nvidia が売る汎用の「GPU」と、Google などが自社の処理に合わせて設計する「専用チップ」がある。今は GPU が主流だが、専用チップを手がける Broadcom の売上は、Nvidia のデータセンター部門より速く伸びている。この記事は、専用チップが GPU の取り分をどこまで奪うかを考える
- きっかけと根拠：専用チップの設計の仕上げと製造の手配を請け負う米 Broadcom が、12月9日に8〜10月期の決算を発表した。専用チップ（XPU）の売上は1年で約3.7倍（約45億ドルから約167億ドル、会社の発表から筆者が計算）になった。同じ期間に Nvidia のデータセンター部門の売上は約2.1倍だった。Broadcom の AI 向け半導体の売上は、Nvidia のデータセンター部門の12.7%（約8分の1）から20.7%（約5分の1）に上がった
- 過去の例：過去の2つの例では、専用チップが GPU に取って代わったのは、こなす処理が1つに決まっていて、性能の差が桁違いのときだった。2013年のビットコインの採掘では、専用チップの採掘機1台が GPU 1枚の約75倍の速さで（筆者の計算）、GPU はほぼ使われなくなった。イーサリアムでは、2018年に出た専用の採掘機の電力あたりの性能が高性能の GPU の約1.4倍（BitMEX Research の試算）にとどまり、GPU は2022年まで使われ続けた
- 今の差：米調査会社 SemiAnalysis の9月のベンチマークでは、Google の専用チップ TPU v7 が1ドルでこなせる処理の量は、Nvidia の GPU「B200」の最大約1.5倍だった（1つのモデルで、外部の会社が買って使う場合の費用で測った値）。差の大きさはビットコインよりイーサリアムの例に近く、条件によっては GPU が上回る
- 見立て：専用チップは、自社の AI を決まった形で大量に動かす Google や Meta などの大手の中では広がるが、GPU を置き換えるほどではないとみられる。AI サーバーの台数に占める専用チップの割合は、TrendForce の予測で2026年に約28%。TrendForce の2027年の伸びの予測から筆者が計算すると、2027年も3割前後にとどまり、半分を超えるのは早くても2030年になる

---

## 事実：Broadcom の AI 売上、Nvidia 比12.7%→20.7%

### 売上高で見た差

Broadcom は12月9日、8〜10月期（2026年度第4四半期）の決算を発表しました。AI 半導体の売上は223億ドル（約3兆6,100億円）で、前年同期の約65億ドルから245%増えました。同じ時期の Nvidia のデータセンター部門の売上は、512億ドルから1,076億ドル（約17兆4,300億円）に増えています。

![図1：Broadcom の AI 半導体と Nvidia のデータセンター部門](../charts/2026-12-17/fig1_avgo_vs_nvda.png)

Nvidia が1年で2.1倍になる間に、Broadcom は約3.4倍になり、差が縮みました。どちらもネットワークの機器を含む売上高で、AI の売上の数え方は2社で同じではないため、比率は目安です。

参考：[Broadcom](https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000089/avgo-11012026x8kxex99.htm)、[Nvidia](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027)、[Nvidia2](https://investor.nvidia.com/news/press-release-details/2025/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2026/)、[Motley Fool](https://www.fool.com/earnings/call-transcripts/2025/12/12/broadcom-avgo-q4-2025-earnings-call-transcript/)

### AI 半導体の4分の3は専用チップ、前年同期比270%増

Broadcom は、AI 半導体のうち約75%が「XPU」だったと説明しています。XPU は、Google の TPU のように、AI の会社が自社の処理に合わせて設計し、Broadcom が設計の仕上げと製造の手配を請け負う専用チップ（ASIC）です。

![図2：Broadcom の AI 半導体の内訳](../charts/2026-12-17/fig2_avgo_ai_mix.png)

XPU の売上は約167億ドルで、270%増から逆算すると前年同期は約45億ドルです。XPU だけで見ると、Nvidia のデータセンター部門の約15.5%です。ホック・タン CEO は決算説明会で、取引のある大規模な AI モデルの開発会社5社の間で、XPU が GPU から「急速にシェアを奪っている」と述べました。XPU を量産している顧客は2026年度が3社、2027年度は4社で、2028年度は4社に5種類以上を出す見込みです。量産の顧客の社名は示していませんが、CNBC によると、Google と Meta のチップを開発しており、Anthropic と OpenAI も同社に多額を支出しています。

会社は、2027年度（2027年10月まで）の AI 半導体の売上の見通しを1,150億ドル（約18兆6,300億円）から1,250億ドル（約20兆2,500億円）に引き上げました。

参考：[Motley Fool2](https://www.fool.com/earnings/call-transcripts/2026/12/10/broadcom-avgo-q4-2026-earnings-call-transcript/)、[CNBC](https://www.cnbc.com/2026/12/09/broadcom-avgo-q4-2026-earnings-report.html)

### 専用チップは AI サーバーの27.8%に（2026年予測）

Anthropic は2025年10月、Google の TPU を最大100万個使う契約を結んだと発表し、金額は数百億ドル規模としました。調査会社 TrendForce は2026年1月、AI サーバーの出荷台数に占める専用チップの割合が2026年に27.8%になり、2023年以来の高さになると予測しました。

上の20.7%は売上高の比率、27.8%は台数の割合で、物差しが違います。

参考：[Anthropic](https://www.anthropic.com/news/expanding-our-use-of-google-cloud-tpus-and-services)、[TrendForce](https://www.trendforce.com/presscenter/news/20260120-12887.html)

<!-- 有料化するときは「歴史」の手前に有料エリアの線を置く想定 -->

## 歴史：専用と汎用は振り子のように入れ替わる

### 約10年ごとの波

当時日立製作所にいた牧本次生氏は1987年、半導体の主役が「誰でも買える汎用品」と「用途ごとの専用品」の間を約10年ごとに行き来していることに気づきました。1977〜1987年はマイコンやメモリの汎用品の時代、1987〜1997年は設計の自動化が進んで ASIC が広がった時代とされます。英 Electronics Weekly が1991年に「牧本ウェーブ」と名付けました。

![図3：専用チップと汎用チップの振り子（年表）](../charts/2026-12-17/fig3_timeline.png)

2013年以降の出来事を並べると、専用チップは、決まった処理を大量にこなす所で広がり、外に売る汎用の AI 専用チップはつまずいています。

参考：[牧本次生](https://www.shmj.or.jp/makimoto/en/pdf/makimoto_E_01_13.pdf)、[Semiconductor Engineering](https://semiengineering.com/knowledge_centers/standards-laws/laws/makimotos-wave/)

### ビットコイン（2013年）：差は約75倍、GPU はほぼ消えた

ビットコインの採掘は、2012年まで GPU が主力でした。2013年1月、中国の Avalon（現在の Canaan のブランド）が、初の専用チップを使った採掘機を客に出荷します。性能は採掘機1台で約60GH/sで、当時の GPU の Radeon HD 5970 1枚（約0.8GH/s）と比べると約75倍です（筆者の計算）。IEEE Spectrum は2013年、専用チップが GPU を採掘の市場からほぼ追い出したと伝えました。

### イーサリアム（2018〜2022年）：差は約1.4倍、GPU が残った

イーサリアムでは逆のことが起きました。Bitmain は2018年4月、専用の採掘機「Antminer E3」を発表しましたが、英 BitMEX Research の試算では、電力あたりの性能は高性能の GPU の約1.4倍にとどまりました。イーサリアムの計算はメモリを多く使う手順で、開発者が専用チップに有利にならないよう設計していたためです。GPU での採掘は、2022年9月にイーサリアムが採掘のいらない仕組みに移るまで続きました。

### AI（2015〜2024年）：決まった処理を持つ会社だけが勝った

Google は2013年、利用者が1日3分音声検索を使うだけで、データセンターの数を2倍にする必要があると試算しました。そこで推論用の専用チップ TPU を15カ月で設計し、2015年に使い始めます。2017年の論文では、当時の GPU や CPU より推論が15〜30倍速く、電力あたりの性能は30〜80倍でした。検索や翻訳という、決まった大量の処理があったから成り立った投資です。

一方、外に売る汎用の AI 専用チップは苦戦しました。Intel は2016年に AI 半導体の新興企業 Nervana を4億800万ドルで買収しましたが、2020年2月に学習用チップの開発を止め、2019年12月に約20億ドルで買った Habana に切り替えました。英 Graphcore は2016年創業の AI 半導体の会社で、2020年に評価額約28億ドルとされましたが、2024年に SoftBank に買われた価格は、報道によると約6億ドルで、集めた資金の約7億ドルを下回りました。AI のモデルの形が変わり続けるなかで、Nvidia の GPU とそのソフトの環境から乗り換える理由を示せなかったと考えられます。

参考：[Bitcoin Magazine](https://bitcoinmagazine.com/business/avalon-ships-bitcoins-first-consumer-asics-1358905223)、[IEEE Spectrum](https://spectrum.ieee.org/bitcoins-computing-crisis)、[Tom's Hardware](https://www.tomshardware.com/news/bitmain-antminer-e3-ethereum-miner,36817.html)、[BitMEX](https://www.bitmex.com/blog/nextstageinmining)、[Google](https://cloud.google.com/blog/products/ai-machine-learning/an-in-depth-look-at-googles-first-tensor-processing-unit-tpu)、[ISCA 2017](https://arxiv.org/abs/1704.04760)、[Network World](https://www.networkworld.com/article/3519354/intel-ends-nervana-ai-chip-in-favor-of-habana-labs-product.html)、[TechTarget](https://www.techtarget.com/ai/news/252477894/Intel-AI-hardware-roadmap-shifts-away-from-Nervana)、[TechCrunch](https://techcrunch.com/2024/07/11/softbank-acquires-uk-ai-chipmaker-graphcore)、[Sifted](https://sifted.eu/articles/graphcore-acquired-softbank-news)

---

## 見立て：専用チップは2027年も台数の3割前後、過半は早くても2030年以降

### 今の差は最大約1.5倍で、イーサリアムに近い

歴史から出てくる条件は2つです。処理が1つに決まっていることと、差が桁違いであることです。

![図4：専用チップと GPU の差](../charts/2026-12-17/fig4_btc_eth.png)

米調査会社 SemiAnalysis の推論のベンチマークでは、Google の第7世代の TPU v7（Ironwood）は、Nvidia の B200 より1ドルあたりの処理量が最大50.4%多いとされます。外部の会社が買って使う場合の費用で、1つのモデルで測った値です。応答の速さの条件を変えると差は約1.1〜1.2倍まで縮み、B200 や GB300 が上回る条件もあります。ビットコインの約75倍は採掘機1台と GPU 1枚の速さの比で物差しは違いますが、今の差はビットコインよりイーサリアムの1.4倍に近く、全面的に置き換わるほどの差ではないと言えそうです。

一方、1つめの条件は、大手には当てはまります。Google や Meta は自社のモデルを決まった形で大量に動かし、チップも毎年作り直しています。モデルの変化をチップの作り直しで吸収できるのは、自社でソフトまで持つ大手に限られます。

### 広がるのは大手の中

このため、専用チップが広がるのは、TrendForce が挙げる北米の大手4社（Google、Amazon、Meta、Microsoft）と中国の大手4社（ByteDance、Baidu、Alibaba、Tencent）、そこから計算力を借りる Anthropic のような会社までと考えられます。Broadcom の量産の顧客が3社から4社にしか増えないのも、この範囲の中で量が増えていることを示していると言えそうです。自社のモデルを持たない一般の企業や、計算力を貸す新興のクラウド（ネオクラウド）は、モデルを入れ替えても動く GPU を使い続けると考えられます。

### 割合の試算：台数で27.8%→3割前後

TrendForce は12月4日、2027年の出荷の伸びを、GPU が約30%、北米4社の専用チップが85%、中国4社の専用チップが66%超と予測しました。TrendForce は AI サーバー全体の伸びも約30%としており、GPU と同じです。台数で見れば、専用チップの割合は2026年の27.8%から大きくは動かず、2027年も3割前後にとどまる計算です。

![図5：AI サーバーに占める専用チップの割合](../charts/2026-12-17/fig5_asic_share.png)

参考として、台数の割合27.8%にチップの数の伸び（専用チップ全体で70〜85%と筆者が仮定、それ以外30%）を当てはめると33〜35%になります。物差しが混ざった参考値です。この参考値のペース（年に5〜7ポイント）で上がり続けても、過半になるのは早くて2030年です。台数の割合はほぼ横ばいのため、実際はそれより遅れると考えられます。一方、売上高では Broadcom の比率が1年で12.7%から20.7%に上がっており、大手の中で GPU の取り分が削られていることは金額に表れています。

### 結論

専用チップは、GPU を置き換えるのではなく、大手の中で GPU の取り分を削る形で広がると考えられます。牧本ウェーブを10年ごとに延ばすと、2017〜2027年は汎用の側に当たります。GPU が主役の今の時代がこれに重なり、その終わりに大手から専用への揺り戻しが始まった、というのは筆者の当てはめです。GPU と専用チップの両方に部品を売る会社（高速のメモリ HBM、基板、先端の製造ライン）にとっては、どちらが勝っても需要は残ります。違いは、Nvidia 1社に売るか、Google や Meta などの設計ごとに作り分けるかに出ます。

参考：[SemiAnalysis](https://newsletter.semianalysis.com/p/tpu-inferencex-full-steam)、[TrendForce2](https://www.trendforce.com/presscenter/news/20261204-13338.html)

## 反対の見方とリスク

### Nvidia の伸びは2.1倍、推論にも手を広げる

Nvidia のデータセンター部門は、上で見たとおり1年で2.1倍です。Nvidia は2025年12月、推論用チップの Groq と技術のライセンス契約を結び、創業者らを迎えました。報道によると額は200億ドルです。Anthropic も、TPU のほか Amazon の Trainium と Nvidia の GPU を使い分けると説明しています。大手の顧客も、1種類の専用チップに全てを任せてはいません。

参考：[TechCrunch2](https://techcrunch.com/2025/12/24/nvidia-acquires-ai-chip-challenger-groq-for-20b-report-says/)、[Tom's Hardware2](https://www.tomshardware.com/tech-industry/semiconductors/nvidia-confirms-20-billion-groq-deal-to-bolster-ai-inference-dominance)

### 残価保証は約500億ドル、年間の売上高の3割近く

Broadcom の CFO は決算説明会で、顧客が借りて使う設備の価値が下がったときに一部を補う「残価保証」の契約を2件結んだと説明しました。ホック・タン CEO は、相手の1社が Anthropic だと述べています。額は11月1日時点の15億ドル（約2,430億円）から、2027年度末に約500億ドル（約8兆1,000億円）になる見込みです。会社は、支払いが生じる可能性は小さいとしています。

![図6：供給側が抱える顧客のリスク](../charts/2026-12-17/fig6_rvg.png)

似た例は2000年の通信機器にあります。Lucent Technologies は2000年9月末、顧客への融資の約束を約67億ドル、顧客の借り入れの保証を約14億ドル抱えていました。2000年9月期の売上高338億ドルの約24%です。米 Computerworld によると、資金の弱い新興の通信会社が破綻し、融資は Lucent に数億ドルの損失をもたらしました。Broadcom の2027年度の売上高を、AI 半導体の見通し1,250億ドルに、AI 以外の11月〜2027年1月期の見通し127億ドルの4倍を足した約1,760億ドル（筆者の試算）とすると、約500億ドルはその約28%です。同じ年度の売上高に対する大きさは、Lucent の24%をやや上回ることになります。ただし、損が出る条件は違います。融資は顧客が返せないときに損になり、残価保証は設備の値打ちが約束より下がったときに損になります。売上を伸ばすために供給側が顧客のリスクを引き受ける形は共通しています。

参考：[Motley Fool2](https://www.fool.com/earnings/call-transcripts/2026/12/10/broadcom-avgo-q4-2026-earnings-call-transcript/)、[Lucent](https://www.sec.gov/Archives/edgar/data/0001006240/000095012301503418/y49457ae10-ka.txt)、[Lucent2](https://www.sec.gov/Archives/edgar/data/0001006240/000095012300011855/y43690ex27.txt)、[Computerworld](https://www.computerworld.com/article/1407089/report-sec-widens-accounting-investigation.html)

### 11〜12月の出来事とのつながり

- **Nvidia と Anthropic**：米 Bloomberg は12月16日、Anthropic が Nvidia の AI 半導体を買う資金として約170億ドル（約2兆7,500億円）を借りる交渉を、Goldman Sachs、Apollo Global、Blackstone と進めていると報じました。交渉は初期の段階で、額や仕組みは変わりうるとしています。Anthropic はコメントを控え、Nvidia は問い合わせに答えていません。まとまれば、TPU を使う側の Anthropic も GPU を大量に買い続けることになります。同時に、Broadcom が残価保証を結んだ相手と同じ会社が、借りたお金で GPU を買う形でもあり、AI の半導体の需要が貸し手の判断にも左右されることを示していると言えそうです
- **輸出規制**：インドネシア、マレーシア、シンガポール、タイ、ブラジルに先端の AI 半導体を送るときに許可を求める米商務省の規則が、11月19日に発効しました。TrendForce は12月4日、米商務省の新しい輸出規制で東アジア・東南アジアのネオクラウドが最も影響を受けるとして、2027年の AI サーバーの出荷の伸びを36%から約30%に下げました。ネオクラウドの社名は示していません。一方で規制は、中国の4社を自前の専用チップに向かわせるとしています。中国の4社の専用チップは66%超伸びる予測で、GPU が売りにくくなるほど、需要が増えなくても専用チップの割合は上がりえます
- **中間選挙**：11月3日の中間選挙で民主党が上下両院を制しました。米 Ballotpedia によると、2026年に結果が出たデータセンターに関する住民投票47件のうち46件が、建設を制限する側の結果でした。TrendForce は、選挙のあと、サプライチェーンが2028年以降の AI データセンターの建設の遅れを警戒しているとし、顧客が慎重になれば2027年後半にも遅れが出うるとしています。建設が遅れれば、残価保証の対象の設備が予定どおり使われるかにも関わります

参考：[Bloomberg Línea](https://www.bloomberglinea.com/negocios/anthropic-negocia-financiacion-por-us17000-millones-para-comprar-chips-de-nvidia/)、[TrendForce2](https://www.trendforce.com/presscenter/news/20261204-13338.html)、[Greenberg Traurig](https://gtlaw.com/en/insights/2026/11/bis-interim-final-rule-targets-remote-access-to-advanced-semiconductors-rescinds-ai-diffusion-rule)、[Ballotpedia](https://news.ballotpedia.org/2026/11/15/voters-have-decided-on-47-measures-related-to-data-centers-in-2026-in-december-they-will-consider-four-more/)

## 今後見ておきたいポイント

- **Broadcom の XPU の顧客数（2027年3月ごろの決算）**：4社から増えるか。増えれば、専用チップが大手の外に広がり始めた兆しになる
- **Nvidia の11月〜2027年1月期決算（2027年2月の見込み）**：会社の見通しは売上高1,300億ドル（約21兆600億円）。データセンター部門の伸びが Broadcom の AI 半導体の伸びを下回り続けるか
- **TrendForce の AI サーバーの見通し（例年1月）**：2027年の専用チップの割合を示すか。台数で3割前後（参考値33〜35%）という試算と比べる
- **Anthropic の約170億ドルの借り入れ**：額と条件が固まり、Nvidia の AI 半導体の購入につながるか
- **残価保証の額**：四半期ごとに、500億ドルに向けてどう積み上がるか
- **Google の第8世代 TPU と Nvidia の次の世代の差**：1ドルあたりの処理量の差（今は最大約1.5倍）が広がるか

---

（ドル円価格は2026年12月16日時点のレート、1ドル＝約162円で計算しています）

**出典**

[Broadcom](https://www.sec.gov/Archives/edgar/data/0001730168/000173016826000089/avgo-11012026x8kxex99.htm)、[Nvidia](https://nvidianews.nvidia.com/news/nvidia-announces-financial-results-for-third-quarter-fiscal-2027)、[Nvidia2](https://investor.nvidia.com/news/press-release-details/2025/NVIDIA-Announces-Financial-Results-for-Third-Quarter-Fiscal-2026/)、[Motley Fool](https://www.fool.com/earnings/call-transcripts/2025/12/12/broadcom-avgo-q4-2025-earnings-call-transcript/)、[Motley Fool2](https://www.fool.com/earnings/call-transcripts/2026/12/10/broadcom-avgo-q4-2026-earnings-call-transcript/)、[CNBC](https://www.cnbc.com/2026/12/09/broadcom-avgo-q4-2026-earnings-report.html)、[Anthropic](https://www.anthropic.com/news/expanding-our-use-of-google-cloud-tpus-and-services)、[TrendForce](https://www.trendforce.com/presscenter/news/20260120-12887.html)、[牧本次生](https://www.shmj.or.jp/makimoto/en/pdf/makimoto_E_01_13.pdf)、[Semiconductor Engineering](https://semiengineering.com/knowledge_centers/standards-laws/laws/makimotos-wave/)、[Bitcoin Magazine](https://bitcoinmagazine.com/business/avalon-ships-bitcoins-first-consumer-asics-1358905223)、[IEEE Spectrum](https://spectrum.ieee.org/bitcoins-computing-crisis)、[Tom's Hardware](https://www.tomshardware.com/news/bitmain-antminer-e3-ethereum-miner,36817.html)、[BitMEX](https://www.bitmex.com/blog/nextstageinmining)、[Google](https://cloud.google.com/blog/products/ai-machine-learning/an-in-depth-look-at-googles-first-tensor-processing-unit-tpu)、[ISCA 2017](https://arxiv.org/abs/1704.04760)、[Network World](https://www.networkworld.com/article/3519354/intel-ends-nervana-ai-chip-in-favor-of-habana-labs-product.html)、[TechTarget](https://www.techtarget.com/ai/news/252477894/Intel-AI-hardware-roadmap-shifts-away-from-Nervana)、[TechCrunch](https://techcrunch.com/2024/07/11/softbank-acquires-uk-ai-chipmaker-graphcore)、[Sifted](https://sifted.eu/articles/graphcore-acquired-softbank-news)、[SemiAnalysis](https://newsletter.semianalysis.com/p/tpu-inferencex-full-steam)、[TrendForce2](https://www.trendforce.com/presscenter/news/20261204-13338.html)、[TechCrunch2](https://techcrunch.com/2025/12/24/nvidia-acquires-ai-chip-challenger-groq-for-20b-report-says/)、[Tom's Hardware2](https://www.tomshardware.com/tech-industry/semiconductors/nvidia-confirms-20-billion-groq-deal-to-bolster-ai-inference-dominance)、[Lucent](https://www.sec.gov/Archives/edgar/data/0001006240/000095012301503418/y49457ae10-ka.txt)、[Lucent2](https://www.sec.gov/Archives/edgar/data/0001006240/000095012300011855/y43690ex27.txt)、[Computerworld](https://www.computerworld.com/article/1407089/report-sec-widens-accounting-investigation.html)、[Bloomberg Línea](https://www.bloomberglinea.com/negocios/anthropic-negocia-financiacion-por-us17000-millones-para-comprar-chips-de-nvidia/)、[Greenberg Traurig](https://gtlaw.com/en/insights/2026/11/bis-interim-final-rule-targets-remote-access-to-advanced-semiconductors-rescinds-ai-diffusion-rule)、[Ballotpedia](https://news.ballotpedia.org/2026/11/15/voters-have-decided-on-47-measures-related-to-data-centers-in-2026-in-december-they-will-consider-four-more/)
