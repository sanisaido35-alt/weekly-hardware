# ハードウェア分析：2027年の展望、AIを縛るのはメモリか電力か（2027年1月第1週）

> ハードウェア・ものづくり業界のニュースから1つのテーマを選び、過去の例と数字をもとに深掘りする分析号です。日曜に出し、平日（月〜金）には、ニュースをまとめるニュース号を出しています。
> 業界の外の方にも読めるよう、専門的な言葉や知られていない会社には短い説明を付けています。

**この記事の要点**

- AI への投資は、2027年も増える見込みです。では、その投資の壁になるのは何か。銀行や調査会社、半導体メーカーなどの見通しを、AI・半導体・データセンター・電力の4つで読み比べました
- 2027年は、AI 向けの半導体と電力の両方が壁になると考えられます。半導体でとくに足りないのは、高速なメモリの HBM です。Samsung Electronics は、2027年に供給できる分がすでに売り切れたと説明しています
- 電力不足の問題は、2028年に大きく広がりそうです。Morgan Stanley は、米国のデータセンターで足りない電力が、2027年までの12ギガワットから、2028年までに33ギガワットへ増えると試算しています
- 電力不足の理由の1つは、大型ガスタービンの順番待ちです。大型ガスタービンは天然ガスによる火力発電に欠かせませんが、今から注文しても早くて2028年ごろまで届きません

---

![図1：4つの分野の現状、課題、2027年の見通し](../charts/2027-01-03/fig1_summary.png)

## 1. AI：大手5社の設備投資は1兆ドル超へ。問われるのは、もうけが出るか

### どこがどう言っているか

- **続くとみる側**：三菱UFJリサーチ&コンサルティングは、AI への投資が急に大きく減り、日本の景気まで悪くする可能性は低いとみています。AI の需要そのものが増えているためです。米国でデータセンターを建てにくくなっても、海外に建てる選択肢があるとしています
- **注意を促す側**：米国の投資会社 KKR も、2027年は AI への投資が多い状態が続くとみています。ただ、2028年に向けて、投資に見合う利益が出ているかが厳しく問われるとしています。データセンターなどの新しい設備が次々に動き出し、実際にどれだけ使われ、利益が出ているかに注目が集まるためです

### 現状

Amazon、Alphabet、Microsoft、Meta の4社は、2026年の設備投資を合わせて7,330億ドル（約119兆5,000億円）と見込んでいます。この金額には、AI 以外の分野への投資も含まれており、2025年より79%多い計画です。コンサルティング会社の Accenture によると、2026年1〜9月に米国の経済が成長した分のうち、6割は AI に関わる投資によるものでした。

### 課題

課題は、大手クラウド企業の投資で、借金の割合が増えていることです。Accenture が2026年12月に公表した資料によると、新しい投資のうち借金でまかなう割合は、2024年度の9%から約32%に上がりました。

### 2027年の見通し

大手の設備投資は、2027年も増加が見込まれています。Bloomberg がまとめたアナリストの予想によると、上の4社に Oracle を加えた5社の設備投資は、AI 以外も含めて2027年に1兆ドルを超える見込みです。この予想は、2026年7月末の時点のものです。数字は State of AI Report を参照しました。

ただし、米国全体でみると伸びは鈍る見通しです。KKR は、ソフトやデータセンターなどを含む米国のハイテク投資について、伸びが年々小さくなると予測しています。物価の影響を除いた伸び率は、2026年が14.4%、2027年が12.3%、2028年が6.5%です。

![図2：米国のハイテク関連の投資の伸び](../charts/2027-01-03/fig2_growth.png)

2027年は、AI で売上やもうけが増えたと示せる会社がどれだけ出るかが焦点です。少なければ、KKR の見方どおり、2028年には投資に見合う利益が出ているかが厳しく問われると考えられます。

参考：[三菱UFJリサーチ&コンサルティング](https://www.murc.jp/wp-content/uploads/2026/12/short_2612_01.pdf)、[KKR](https://www.kkr.com/content/dam/kkr/insights/pdf/2027-outlook-escalator-to-staircase.pdf)、[State of AI Report](https://www.stateof.ai/)、[Accenture](https://www.accenture.com/content/dam/accenture/final/accenture-com/document-fy27/q2/Accenture-Strategy-Macro-Foresight-Brief-2027-Top-10-Trends.pdf)

<!-- 有料化するときは「歴史」の手前に有料エリアの線を置く想定 -->

---

## 2. 半導体：市場は約1.4倍に。AI 向けのメモリは2027年分がほぼ売り切れ

### どこがどう言っているか

- **業界団体の WSTS**：世界の半導体市場が、2027年に2兆5,986億ドル（約424兆円）になると予測しています。2026年は1兆8,032億ドル（約294兆円）の見込みです
- **メモリの大手3社**：売る側の説明ですが、3社とも2026年秋の決算説明会で、メモリの不足が続くとの見方を示しました。HBM は、AI 向けの主な半導体に組み込む、高速なメモリです。HBM が足りなければ、つくれる AI 向けの半導体の数も限られます。Samsung Electronics は、HBM の2027年分が売り切れたと説明しています。SK hynix は、2029年までに供給する DRAM と HBM について、商談中の分も含めればほぼ買い手が決まっているとしています。Micron は、HBM の2027年分について契約の大半を結び、供給不足が2028年度まで続くとみています
- **調査会社の TrendForce**：作業用のメモリである DRAM（HBM を除く）について、大口の取引価格の上がり幅が2027年を通じて縮むとみています。下がり始めるのは2028年1〜3月で、サーバー向けの購入が今より減った場合は、2027年10〜12月に早まるという予測です

### 現状

2026年の市場は、前の年の約2.3倍になる見込みです。WSTS は、市場の規模が2027年に約7,950億ドル（約130兆円）増えると予測しています。増える分のうち6割強がメモリ、3割弱が計算用の半導体などのロジックです。

![図3：世界の半導体市場](../charts/2027-01-03/fig3_semis.png)

同じメモリでも、種類によって状況が分かれ始めました。HBM は AI 向けで、足りないままです。一方、パソコンなどにも使う DDR5 のチップは、取引価格が2026年12月に51ドル（約8,300円）から46ドル（約7,500円）へ下がりました。TrendForce は、チップを基板に載せて製品にする会社が購入を減らしたことを、値下がりの理由の1つに挙げています。HBM と状況が違うのは、買う会社と使い道が違うためと考えられます。

### 課題

HBM の生産は増えていますが、需要に追いつきません。SK hynix は、顧客の求める量が、今供給できる量の2倍を超えるとしています。新しい工場を建てて生産を始めるまでには、時間がかかります。Micron の場合、米アイダホ州の工場は2027年半ばに最初の生産が始まる予定です。日本で増設する DRAM の設備で生産が始まるのは、2028年の終わりごろの予定です。HBM の生産を増やすと、ほかのメモリに回せる生産能力は減ります。

### 2027年の見通し

AI 向けのメモリは、2027年を通じて足りないと考えられます。HBM の2027年分は、ほぼ売り先が決まっているためです。新しい工場が動き始めても、生産が増えるまでには時間がかかります。

一方、パソコンなどに使うメモリの値上がりは、2027年の後半にほぼ止まると考えられます。TrendForce は、HBM を除く DRAM の価格が後半に横ばいになる可能性があるとしています。SK hynix は、2029年までの分について、商談中の分も含めればほぼ買い手が決まっているとしています。ただ、これは販売する量についての説明で、価格の予測ではありません。メモリの市場は、2021年に30.9%増えたあと、2年で約4割減ったことがあります（WSTS）。AI 向けのメモリの不足が解消したときに、市場が再び大きく縮むおそれは残ります。

日本の半導体装置メーカーには、2027年も注文の多い状態が続くと考えられます。三井住友銀行は、半導体を組み立てる装置や検査する装置の需要が増えているとしています。

参考：[WSTS 日本協議会](https://www.jeita.or.jp/japanese/stat/wsts/docs/20261201WSTS.pdf)、[Samsung Electronics の決算説明会](https://stockanalysis.com/quote/krx/005930/transcripts/718820-q3-2026/)、[SK hynix の決算説明会](https://finance.yahoo.com/markets/stocks/articles/sk-hynix-skhy-q3-2026-154435867.html)、[Micron の決算説明会](https://finance.yahoo.com/markets/stocks/articles/micron-technology-q4-earnings-call-230239520.html)、[三井住友銀行](https://www.smbc.co.jp/hojin/report/investigationlecture/resources/pdf/3_00_CRSDReport148.pdf)、[Hardware Busters](https://hwbusters.com/news/trendforce-sees-dram-contract-prices-peaking-in-2027-and-falling-from-early-2028-or-sooner-if-servers-stall/)、[CWN](https://www.cwn.kr/news/articleView.html?idxno=65484)

---

## 3. データセンター：米国の計画は今の6倍。2027年に動き出す量は、見方が割れる

### どこがどう言っているか

- **米国の投資会社 Apollo**：2027年にデータセンターの建設が鈍るおそれが高まっているとしています。理由に、借り入れのコストの上昇、電力と送電網の不足、データセンターに反対する政治の動きなどを挙げています
- **半導体の調査会社 SemiAnalysis**：逆に、建設は2027年に大きく進むとしています。不足の中心が、建物や電力から半導体へ移る可能性があるとみています

### 現状

Apollo は、調査会社 Cleanview の集計を紹介しています。それによると、米国で動いているデータセンターは62ギガワット、計画中は386ギガワットです。ギガワットは電力の大きさの単位で、データセンターの規模を表すのに使われます。1ギガワットは大型の原子力発電所およそ1基分にあたります。

### 課題

大きな課題の1つが、地元の反対です。Accenture によると、2026年に新しく22の州が、データセンターの開発を制限したり、条件を付けたりする措置を打ち出しました。新しい建設を全面的に一時停止したのは2州です。ほかの州の措置は、許可の条件付けや優遇策の縮小、電気料金を誰が負担するかの取り決めなどです。

### 2027年の見通し

予測は大きく割れています。SemiAnalysis は、中国を除く世界のデータセンターが、2027年に51ギガワットほど増えるとみています。2026年に増える量の約2倍です。米国の投資会社 Altimeter Capital の創業者は、2027年に増えるのは25ギガワットほどが現実的だとしています。ただ、どの地域の数字かがはっきりせず、単純には比べられません。SemiAnalysis の予測には、まだ計画段階の12ギガワットほどが含まれています。

![図4：2027年に増えるデータセンターの規模の予測](../charts/2027-01-03/fig4_dc.png)

実際の増え方がどちらの予測に近いかで、壁になるものが変わります。SemiAnalysis の予測どおりに建てば、建物より半導体が足りなくなる可能性があります。25ギガワットほどにとどまった場合は、建設や電力の確保が間に合わなかったためと言えそうです。

参考：[Apollo](https://www.apollo.com/content/dam/apolloaem/pdf/daily-spark/2026/dec/16/121626-DataCenters.pdf)、[Accenture](https://www.accenture.com/content/dam/accenture/final/accenture-com/document-fy27/q2/Accenture-Strategy-Macro-Foresight-Brief-2027-Top-10-Trends.pdf)、[Data Center Frontier](https://www.datacenterfrontier.com/hyperscale/article/55415349/the-50-gigawatt-test-semianalysis-sees-a-historic-data-center-surge-in-2027)

---

## 4. 電力：不足は2028年に広がる。米国で12→33ギガワットの試算

### どこがどう言っているか

- **Morgan Stanley**：2026年9月に、米国のデータセンターで電力不足が年々広がるという試算を出しました。自前の発電などで補っても足りない量は、2027年までに12ギガワット、2028年までに33ギガワットです（2026年からの累計）
- **米国の資産運用会社 BlackRock**：電力不足だけを理由に、AI 向けのデータセンターの建設が止まる可能性は低いとしています（2026年4月の時点）。2027年まではガス火力や蓄電池などで補えるものの、その後は電力の余裕が小さくなるとみています

### 現状

データセンターは、昼も夜も大量の電気を使います。その電気をまかなう手段の1つが、天気に左右されない天然ガスの火力発電です。ガスタービンは、その発電所に欠かせない機械で、届かなければ新しい発電所は動かせません。

State of AI Report によると、大型のガスタービンの注文は、GE Vernova、Siemens Energy、三菱重工業の3社だけで、発電能力にして220ギガワット分たまっています。世界で1年につくれるのは60〜70ギガワットなので、今の注文だけで3年分を超えます。ガスタービンの値段は、2019年の約3倍になりました。

![図5：大型ガスタービンの注文残と、1年につくれる量](../charts/2027-01-03/fig5_turbine.png)

### 課題

大型の発電機は、注文してもすぐには届きません。三菱重工業の場合、直近の四半期に受けた注文の納期は、2028〜2030年です。送電網の整備も遅れています。日本総合研究所がまとめた米国の送電網の計画748件では、2026年8月の時点で、半分近くが予定より遅れています。

### 2027年の見通し

電力は2027年も足りませんが、不足が大きく広がるのは2028年だと考えられます。2027年は、短い期間で設置できる再生可能エネルギーや蓄電池、自前の発電で補う動きが続きそうです。大和証券によると、データセンターが電力を確保する主な手段のうち、約半分は太陽光などの再生可能エネルギーと蓄電池です。

![図6：米国のデータセンターで足りない電力](../charts/2027-01-03/fig6_shortfall.png)

それでも、大型のガスタービンは、今から注文しても早くて2028年ごろ、場合によっては2030年ごろまで届きません。送電網の計画も遅れています。このため、2028年に動き出すデータセンターの分までは、補いきれないおそれがあります。

日本では、2027年4月をめどに、電力の「空押さえ」を防ぐ対策の導入が検討されています。使う予定のない電力の申し込みが減れば、実際に使う工場やデータセンターが、早く電力の供給を受けられる可能性があります。

参考：[Morgan Stanley の試算](https://finance.yahoo.com/energy/articles/morgan-stanley-raises-us-data-134656211.html)、[BlackRock](https://www.blackrock.com/us/individual/insights/energy-and-the-ai-buildout)、[大和証券](https://www.daiwa.jp/content/dam/daiwasecurities/products/pdf/monthly_stock.pdf)、[State of AI Report](https://www.stateof.ai/)、[日本総合研究所](https://www.jri.co.jp/MediaLibrary/file/report/researchreport/pdf/17196.pdf)、[三井住友銀行](https://www.smbc.co.jp/hojin/report/investigationlecture/resources/pdf/3_00_CRSDReport148.pdf)

---

## まとめ：2027年は半導体も電力も足りない。2028年は電力不足が約3倍に広がる試算

2027年は、AI 向けの半導体と電力の両方が壁になると考えられます。半導体でとくに足りないのは HBM です。生産は増えていますが、需要に追いつくには時間がかかりそうです。電力も足りません。Morgan Stanley は、自前の発電などで補っても、米国のデータセンターで2027年までに12ギガワット足りないと試算しています。

2028年は、電力不足がさらに深刻になると考えられます。Morgan Stanley が、米国のデータセンターで足りない電力は2027年までの約3倍に増えると試算しているためです。大型の発電機も送電網も、増やすのに何年もかかります。Micron はメモリの不足も2028年度まで続くとみており、電力とメモリの不足が同時に起きるおそれがあります。

### 反対の見方

この見立てが外れる場合として、2つが考えられます。

- **AI への投資が先に減る**：Accenture は、複数の主要国が不況に陥りかねない状況になる確率を、2027年末の時点で25%と試算しています。きっかけとして挙げるのは、AI への信頼が失われることや、中東の紛争が広がることです。日本総合研究所が紹介している IMF の試算では、AI への期待が大きく後退すると、2027年の世界の GDP は約1%押し下げられます。AI への投資が減れば、電力不足も和らぐと考えられます
- **どちらか一方が、より大きな壁になる**：イーロン・マスク氏は2026年8月、AI 向けの半導体を動かす電源設備などが間に合わないと述べました。2027年につくられる AI 向けの半導体のうち、約15ギガワット分は2027年のうちに動かせないという見方です。一方、SemiAnalysis は、電力の問題はおおむね解決したとしています。2027〜2028年の最大の制約は、メモリや計算用の半導体になる可能性があるとみています

参考：[24/7 Wall St.](https://247wallst.com/investing/2026/08/30/elon-musks-15-gigawatt-warning-points-to-a-very-different-set-of-ai-winners-in-2027/)、[Data Center Frontier](https://www.datacenterfrontier.com/hyperscale/article/55415349/the-50-gigawatt-test-semianalysis-sees-a-historic-data-center-surge-in-2027)、[Accenture](https://www.accenture.com/content/dam/accenture/final/accenture-com/document-fy27/q2/Accenture-Strategy-Macro-Foresight-Brief-2027-Top-10-Trends.pdf)、[日本総合研究所](https://www.jri.co.jp/MediaLibrary/file/report/researchreport/pdf/17196.pdf)

### 今後見ておきたいポイント

- **1月下旬から：米国の大手4社の決算。** 2027年の設備投資の計画が増えるか、減るか
- **1月下旬から：Samsung Electronics と SK hynix の決算。** HBM の不足が続くという説明が変わらないか
- **4月ごろ：日本の「空押さえ」対策。** 使う予定のない大口の電力の申し込みが、どれだけ減るか

---

（ドル円価格は2026年12月31日時点のレート、1ドル＝約163円で計算しています。見通しの数字は、それぞれの資料が公表された時点のものです）

**出典**

[三菱UFJリサーチ&コンサルティング](https://www.murc.jp/wp-content/uploads/2026/12/short_2612_01.pdf)、[KKR](https://www.kkr.com/content/dam/kkr/insights/pdf/2027-outlook-escalator-to-staircase.pdf)、[State of AI Report](https://www.stateof.ai/)、[Accenture](https://www.accenture.com/content/dam/accenture/final/accenture-com/document-fy27/q2/Accenture-Strategy-Macro-Foresight-Brief-2027-Top-10-Trends.pdf)、[WSTS 日本協議会](https://www.jeita.or.jp/japanese/stat/wsts/docs/20261201WSTS.pdf)、[Samsung Electronics の決算説明会](https://stockanalysis.com/quote/krx/005930/transcripts/718820-q3-2026/)、[SK hynix の決算説明会](https://finance.yahoo.com/markets/stocks/articles/sk-hynix-skhy-q3-2026-154435867.html)、[Micron の決算説明会](https://finance.yahoo.com/markets/stocks/articles/micron-technology-q4-earnings-call-230239520.html)、[三井住友銀行](https://www.smbc.co.jp/hojin/report/investigationlecture/resources/pdf/3_00_CRSDReport148.pdf)、[Hardware Busters](https://hwbusters.com/news/trendforce-sees-dram-contract-prices-peaking-in-2027-and-falling-from-early-2028-or-sooner-if-servers-stall/)、[CWN](https://www.cwn.kr/news/articleView.html?idxno=65484)、[Apollo](https://www.apollo.com/content/dam/apolloaem/pdf/daily-spark/2026/dec/16/121626-DataCenters.pdf)、[Data Center Frontier](https://www.datacenterfrontier.com/hyperscale/article/55415349/the-50-gigawatt-test-semianalysis-sees-a-historic-data-center-surge-in-2027)、[Morgan Stanley の試算](https://finance.yahoo.com/energy/articles/morgan-stanley-raises-us-data-134656211.html)、[BlackRock](https://www.blackrock.com/us/individual/insights/energy-and-the-ai-buildout)、[大和証券](https://www.daiwa.jp/content/dam/daiwasecurities/products/pdf/monthly_stock.pdf)、[日本総合研究所](https://www.jri.co.jp/MediaLibrary/file/report/researchreport/pdf/17196.pdf)、[24/7 Wall St.](https://247wallst.com/investing/2026/08/30/elon-musks-15-gigawatt-warning-points-to-a-very-different-set-of-ai-winners-in-2027/)
