# R02：Robotaxi 一年後對帳

> 來自 DebugAfterDark 自動研究題庫（R02），Clarence 2026-11-30 分流到 gptresearch 做初稿。研究截止日以實際調查日為準。

## 題型

一年後對帳：2025 年 imitator 上的舊報告講過的說法和數字，到現在對了幾個、錯了幾個、為什麼。舊報告連結在下方舊稿裡。

---

## 附：我們手上的舊稿（02-robotaxi.md，未核，只當待查證材料）

# 02 · Robotaxi 一年後對帳（重製研究）

- 重製自（四篇合一）：
  - [伊隆·馬斯克 CNBC 專訪互動解析](https://imitator.ai-apps.work/r/elonmusk)（專訪 2025-05-20）
  - [特斯拉 vs. Waymo：互動式對比分析](https://imitator.ai-apps.work/r/tesla-vs-waymo)（2025-06-11）
  - [互動式網頁報告：特斯拉 RoboTaxi 深度解析](https://imitator.ai-apps.work/r/ray-on-robotaxi)（2025-08-16）
  - [伊隆·馬斯克訪談精華](https://imitator.ai-apps.work/r/elon-on-allin-podcast)（2025-09-10，只取 FSD/AI5 那一段）
- 研究日期：2026-11-22（下文「查詢日」皆為此日）
- 驗證程度標記：**【原文】** = 已開原始頁面核對（公司公告、SEC 文件、監管機關頁面、或該新聞本身就是第一手報導）；**【轉述】** = 只看到二手整理、追蹤站或維基摘要，寫報告前要再開原文
- 範圍：只講自駕／Robotaxi。不講馬斯克財富、xAI、星艦、Optimus（EP19 和 2026 報告 elon-interview 已涵蓋）。

---

## 要回答的一個問題

**2025 年夏天，特斯拉說 Robotaxi「穩了」，年底會覆蓋半個美國。一年半後，街上真的在跑、真的在收錢的，是誰的車？差距是技術、還是別的東西？**

副問題（報告可以分節回答）：
1. 馬斯克 2025 年講過哪些具體數字和期限？逐條對帳，哪些做到、哪些沒做到、哪些改了說法？
2. 2026 年 11 月兩家的實際規模：城市、車隊、每週載客、無人里程。
3. 監管這一年在查什麼？兩家各有哪些 NHTSA／NTSB 案子？
4. 2025 年報告裡的論點（純視覺 vs. 多感測器、圍欄是技術邊界還是營運選擇、AI5 才是轉捩點）一年後哪些站得住？
5. 聽眾怎麼讀下一次「年底前就會…」？

---

## 2025 原文要點

### elonmusk（CNBC 專訪，2025-05-20）
- 2025 年 6 月底前奧斯汀上路無人監督；第一週 10–12 輛，「幾個月內」1,000 輛，接著舊金山、洛杉磯、聖安東尼奧。
- 純視覺：8–9 個攝影機＋神經網路＋麥克風；說 Waymo 約 28 個攝影機加光達雷達，多感測器「容易混淆」。
- 初期地理圍欄、遠端監控，隨信心減少。
- **預測：2026 年底，美國有「數十萬甚至超過一百萬輛」特斯拉無人監督自駕。**（報告原文寫法，CNBC 逐字稿未核，見「還沒查到的」）
- 車主可把車加入或移出 Robotaxi 車隊（Uber＋Airbnb 模式）；對授權給其他車廠「非常開放」。
- 稱 Waymo 是「概念驗證」。

### tesla-vs-waymo（2025-06-11）
- 兩條路：特斯拉 8 攝影機、端到端；Waymo 4+ 光達、6+ 雷達、14+ 攝影機、模組化。
- 特斯拉靠 FSD 軟體銷售與「未來車主共享網路」變現；Waymo 自營車隊、資本密集、逐城攻克。
- 成本對照：特斯拉目標約 0.12 美元／公里 vs. Waymo「約 8.75 美元／公里」（後者數字原文沒給來源，明顯偏高，重製時不要沿用）。
- 結論：還沒分勝負，可能多元共存。

### ray-on-robotaxi（2025-08-16，特斯拉長期投資人 Ray 與前自駕工程師對談）
- 奧斯汀首發體驗：車少、等很久、圍欄小、要走到指定上下車點；4.20 美元定價是玩笑。
- 副駕安全員是「技術保險＋政治保險」。
- 論點：Waymo 圍欄是高精地圖的技術邊界，特斯拉圍欄只是營運選擇；多感測器在端到端模型裡是「悖論」；HW4 算力不足，真正轉捩點是 AI5 的 Cybercab。
- 三步走：單點驗證 → AI5/Cybercab → 全面擴張。
- 金句：「這事兒穩了…second wave 現在就已經開始了。」
- 提醒投資人避免「靜態思維」。

### elon-on-allin-podcast（2025-09-10，只取自駕段）
- AI5 某些指標是 AI4 的 40 倍；FSD v14 是 v12 後最大升級，「年底前讓你的車感覺像有知覺」；即使 AI4 也能比人類安全 2–3 倍甚至 10 倍。

**重製時要改的地方**
- 2025 的四篇都是「轉述單方說法」（馬斯克本人、特斯拉投資人），沒有對照數字。重製改成**用時間軸對帳**：每一句承諾放旁邊，寫上期限和結果。
- 「圍欄是營運選擇」那一段剛好能用 2026 的資料驗證：特斯拉一年內開了 8 個城市，速度確實快；但每個城市一開始都有安全員或只部分無人，車主自己的車到查詢日仍沒有無人監督。
- tesla-vs-waymo 的成本數字和「瑞士再保」安全圖表是簡化示意，重製一律換成有來源的數字。

---

## 更新後數據

> 每一條都附來源與查詢日（2026-11-22）。

### A. 馬斯克的承諾 vs. 結果（報告主體）

| 說的時間 | 原話／內容 | 期限 | 結果（查詢日） | 來源 | 驗證 |
|---|---|---|---|---|---|
| 2024-10 | 「We do expect actually to start fully autonomous, unsupervised FSD in Texas and California next year.」 | 2025 年底 | 沒做到。2025 年奧斯汀有安全員、灣區有駕駛 | [Wikipedia 預測列表](https://en.wikipedia.org/wiki/List_of_predictions_for_autonomous_Tesla_vehicles_by_Elon_Musk) | 【轉述】 |
| 2025-01 | 「We're going to be launching unsupervised Full Self-Driving as a paid service in Austin in June.」 | 2025-06 | 2025-06-22 上線，**但副駕坐安全員** | 同上 | 【轉述】 |
| 2025-05-20 | 奧斯汀 10–12 輛起步，「幾個月內」1,000 輛 | 2025 年內 | 2025-12 底約 30 輛；2026-02 約 42 輛（Austin） | [Electrek 2025-12-30](https://electrek.co/2025/12/30/elon-musk-top-5-tesla-predictions-2025-didnt-happen/)、[Electrek 2026-02-16](https://electrek.co/2026/02/16/tesla-robotaxi-status-check-8-months-in/) | 承諾內容取自 imitator 原報告；車數【原文】（Electrek 是批評立場的媒體） |
| 2025-07 | 「I think we'll probably have autonomous ride hailing in probably half the population of the U.S. by the end of the year.」 | 2025 年底 | 沒做到。年底只有奧斯汀、灣區兩地，都還有人 | [Wikipedia 預測列表](https://en.wikipedia.org/wiki/List_of_predictions_for_autonomous_Tesla_vehicles_by_Elon_Musk)、[Electrek 2025-12-30](https://electrek.co/2025/12/30/elon-musk-top-5-tesla-predictions-2025-didnt-happen/) | 【轉述】（引句要回 Q2 2025 財報電話會議逐字稿核） |
| 2025-07 | 「I think [FSD] will be available for unsupervised personal use by the end of this year in certain geographies.」 | 2025 年底 | 沒做到。查詢日車主的車仍是 FSD（Supervised）；Q3 2026 財報註腳：「Active driver supervision required; does not make the vehicle autonomous.」 | 同上、[Tesla Q3 2026 Update（SEC 8-K Ex.99.1）](https://www.sec.gov/Archives/edgar/data/0001318605/000162828026066738/exhibit9914.htm) | 財報句【原文】 |
| 2025-09 | 「Should be no safety driver by end of year.」 | 2025 年底 | 沒做到；**2026-01-22 起**奧斯汀才有部分車無人監督 | [Wikipedia 預測列表](https://en.wikipedia.org/wiki/List_of_predictions_for_autonomous_Tesla_vehicles_by_Elon_Musk)（引 Teslarati 2025-09-04）、[Wikipedia Tesla Robotaxi](https://en.wikipedia.org/wiki/Tesla_Robotaxi) | 【轉述】 |
| 2025-10 | 奧斯汀 500 輛；「8 to 10 metro areas by the end of the year」 | 2025 年底 | 11 月改口約 60 輛；年底 2 個地區 | [Electrek 2026-02-16](https://electrek.co/2026/02/16/tesla-robotaxi-status-check-8-months-in/) | 【轉述】（Electrek 轉述，要回 Q3 2025 電話會議核） |
| 2025-05-20 | 2026 年底美國有「數十萬甚至超過一百萬輛」特斯拉無人監督自駕 | 2026 年底 | 查詢日：Robotaxi 公司在德州登記約 1,300–1,500 輛，車主車 0 輛無人監督。離期限還有 5 週，幾乎不可能達成 | 承諾取自 imitator 原報告；現況見 B 表 | 承諾【轉述】 |
| 2026-01 | 「seven additional cities in the first half of 2026」 | 2026-06 | 上半年只加 2 個（達拉斯、休士頓，04-18）；到 11 月共 8 城無人 | [Wikipedia Tesla Robotaxi](https://en.wikipedia.org/wiki/Tesla_Robotaxi)（引 Teslarati） | 【轉述】 |
| 2026-01 | 「fully autonomous vehicles in probably somewhere between a quarter and half of the United States by the end of the year」「dozens of major cities」 | 2026 年底 | 進行中；查詢日 8 城（全在德州和佛州）＋灣區有駕駛 | [Wikipedia 預測列表](https://en.wikipedia.org/wiki/List_of_predictions_for_autonomous_Tesla_vehicles_by_Elon_Musk) | 【轉述】 |
| 2026-01 | Cybercab「We expect to start production in April.」 | 2026-04 | 做到，但「very slow」；09-03 開始在奧斯汀載客 | 同上（引 CNET 2026-04-24）、[Tesla Q3 2026 Update](https://www.sec.gov/Archives/edgar/data/0001318605/000162828026066738/exhibit9914.htm) | 載客日【原文】 |
| 2025-09 | FSD v14「年底前讓你的車感覺像有知覺」；AI5 是 AI4 的 40 倍 | 2025 年底 | 主觀說法，無法對帳；AI5 車還沒出現。v15 查詢日剛開始推送，「owners are still supervising」 | [Electrek 2026-11-21](https://electrek.co/2026/11/21/tesla-fsd-v15-rollout-25x-safety-reality-view/) | 【轉述】 |

**一句話小結**：2025 年的期限幾乎全部跳票；但 2026 下半年特斯拉的擴張是真的在加速（1 月第一輛無人車 → 11 月 8 城、德州登記數超過 Waymo）。報告要兩邊都講，不能只做「打臉清單」。

### B. 2026-11 現況：Tesla

| 事實 | 數字 | 來源 | 驗證 |
|---|---|---|---|
| 時間軸 | 2025-06-22 奧斯汀（有安全員）→ 2025-07-30 灣區（有駕駛）→ 2026-01-22 奧斯汀部分無人 → 04-18 達拉斯、休士頓 → 07-03 邁阿密 → 07-21 奧蘭多、坦帕 → 09-03 Cybercab 奧斯汀載客 → 11-02 沃斯堡 → 11-09 聖安東尼奧 | [Wikipedia Tesla Robotaxi](https://en.wikipedia.org/wiki/Tesla_Robotaxi)、[Not a Tesla App 11-05](https://www.notateslaapp.com/news/4748/teslas-active-robotaxi-markets-and-their-sizes) | 【轉述】 |
| 無人城市 | 8 個（奧斯汀、達拉斯、沃斯堡、休士頓、聖安東尼奧、邁阿密、奧蘭多、坦帕）；灣區每台都有駕駛；鳳凰城、拉斯維加斯、傑克遜維爾未上線 | 同上 | 【轉述】。**追蹤站說除奧斯汀外多數城市只是「部分車無人」**，Tesla 從未書面說所有車都無人 |
| 德州 DMV 登記數 | 2026-11-10：Tesla 1,302（Model Y 729＋Cybercab 573）vs. Waymo 1,297 | [Teslarati 2026-11-11](https://www.teslarati.com/tesla-overtakes-waymo-texas-robotaxi-fleet-performs-shock-flip/) | 【轉述】，**登記數 ≠ 在跑的車數**，而且只算德州（Waymo 主力在加州、亞利桑那） |
| 登記數成長 | 09-03 約 420（Cybercab 45）→ 10-27 1,051 → 11-10 1,302 | [Wikipedia](https://en.wikipedia.org/wiki/Tesla_Robotaxi)（引 Bloomberg）、[ChargePort tracker](https://thechargeport.com/robotaxi-tracker) | 【轉述】 |
| 無人里程 | Q3 結束時「nearly two million cumulative unsupervised miles」，季增 8 倍 | [Tesla Q3 2026 Update](https://www.sec.gov/Archives/edgar/data/0001318605/000162828026066738/exhibit9914.htm) | 【原文】 |
| 無人里程（較新） | 2026-01-22 到 10-18 約 310 萬英里（Tesla Robotaxi Safety Report 10-21）；The Verge 寫 330 萬 | [ChargePort tracker](https://thechargeport.com/robotaxi-tracker)、[Wikipedia](https://en.wikipedia.org/wiki/Tesla_Robotaxi) | 【轉述】，兩個數字對不起來 |
| 每週載客數 | **Tesla 沒公布** | Q3 Update 無此數字 | 【原文】（確認沒有） |
| 營運時間 | Q3：奧斯汀 6am–午夜；11-11 Tesla 貼文「now runs 24/7」 | [Tesla Q3 2026 Update](https://www.sec.gov/Archives/edgar/data/0001318605/000162828026066738/exhibit9914.htm)、[ChargePort tracker](https://thechargeport.com/robotaxi-tracker) | 前者【原文】、後者【轉述】 |
| 2026-02 時的狀況（對照用） | 奧斯汀約 42 輛；過去 48 小時只有 19% 時間叫得到車 | [Electrek 2026-02-16](https://electrek.co/2026/02/16/tesla-robotaxi-status-check-8-months-in/) | 【原文】（Robotaxi Tracker 數據，Electrek 轉載） |
| FSD 訂閱數 | 1.04M（Q3 2025）→ 1.74M（Q3 2026） | [Tesla Q3 2026 Update](https://www.sec.gov/Archives/edgar/data/0001318605/000162828026066738/exhibit9914.htm) | 【原文】 |
| Cybercab 產能 | 德州「>125,000」年產能（安裝產能，不是實際產量）；馬斯克說產量配合自家車隊 | 同上、[Q3 電話會議逐字稿](https://www.fool.com/earnings/call-transcripts/2026/10/22/tesla-tsla-q3-2026-earnings-call-transcript/) | 產能【原文】、說法【轉述】 |
| 何時對財報有感 | 馬斯克：Q2 2027 開始看得到，Q3–Q4 2027 較明顯 | [Driven Tesla Canada](https://driveteslacanada.ca/news/tesla-q3-2026-earnings-results/)、[Yahoo 摘要](https://finance.yahoo.com/markets/stocks/articles/tesla-inc-tsla-q3-2026-110148986.html) | 【轉述】 |
| Cybercab 個人販售 | 11-13 宣布 29,990 美元＋每月 299 美元，12 月德州交車 | [ChargePort tracker](https://thechargeport.com/robotaxi-tracker) | 【轉述】，**很重要但只有一個來源，一定要核** |

### C. 2026-11 現況：Waymo

| 事實 | 數字 | 來源 | 驗證 |
|---|---|---|---|
| 每週付費載客 | 2024-05 約 5 萬 → 2026-02 約 40 萬（6 城）→ **2026-03 50 萬（10 城）** → 2026-08 仍「約 50 萬」 | [TechCrunch 2026-03-27](https://techcrunch.com/2026/03/27/waymo-skyrocketing-ridership-in-one-chart/)、[Dataintelo 彙整](https://dataintelo.com/insights/robotaxi-scoreboard-2026-fleets-cities-rides-per-week.html) | 3 月【原文】；2 月、8 月【轉述】 |
| 年底目標 | 共同執行長 Tekedra Mawakana 2026-02-10 在 Bloomberg TV：年底每週 100 萬趟 | [Dataintelo](https://dataintelo.com/insights/robotaxi-scoreboard-2026-fleets-cities-rides-per-week.html)（引 Automotive World 02-12） | 【轉述】。**Waymo 自己也有年底期限**，這是好鉤子：兩家都在跟年底賽跑 |
| 無人里程 | 「Through June 2026, Waymo has driven 271.3M rider-only miles」（鳳凰城 9,212 萬、灣區 8,242 萬、洛杉磯 6,710 萬、奧斯汀 2,106 萬、亞特蘭大 862 萬） | [Waymo Safety Impact](https://waymo.com/safety/impact/) | 【原文】 |
| **規模對比** | Waymo 2.7 億英里（到 6 月）vs. Tesla 約 200–330 萬英里（到 9–10 月）≈ **差 80 倍以上** | 上兩列 | 計算值，兩邊截止日不同要註明 |
| 車隊 | 2025-12 NHTSA 文件 3,067 輛（第五代）；Waymo 對外仍說「over 3,000」；維基 2026-06 寫 3,871；另有 Ojai 新車陸續上路 | [TechCrunch 2026-03-27](https://techcrunch.com/2026/03/27/waymo-skyrocketing-ridership-in-one-chart/)、[Wikipedia Waymo](https://en.wikipedia.org/wiki/Waymo) | 3,067【原文】；其餘【轉述】 |
| 城市 | 2026-03：鳳凰城、舊金山、洛杉磯、奧斯汀、亞特蘭大、邁阿密、達拉斯、休士頓、聖安東尼奧、奧蘭多（10 城）；之後加納許維爾、拉斯維加斯、丹佛、聖地牙哥、坦帕。10-14 Waymo 部落格：聖安東尼奧、聖地牙哥、坦帕對所有人開放 | [TechCrunch](https://techcrunch.com/2026/03/27/waymo-skyrocketing-ridership-in-one-chart/)、[Waymo blog](https://waymo.com/blog/) | 10 城【原文】；目前總數（約 14–15）【轉述】，各城開放日來源互相矛盾 |
| 機場 | 聖安東尼奧機場（10-14）、拉斯維加斯 Harry Reid（10-21，T1/T3） | [Waymo blog](https://waymo.com/blog/) | 【原文】 |
| 國際 | 倫敦測試中（約 100 輛 I-Pace，有安全員）；東京 2027 與日本交通、GO 合作 | [Dataintelo](https://dataintelo.com/insights/robotaxi-scoreboard-2026-fleets-cities-rides-per-week.html)、[Wikipedia](https://en.wikipedia.org/wiki/Waymo) | 【轉述】 |
| 新車 | Ojai（Zeekr 製第六代）2026-05-28 小範圍、08-20 對舊金山／洛杉磯／鳳凰城所有乘客開放；Hyundai Ioniq 5 預計年底起在喬治亞生產 | 同上、[Waymo blog 10-06](https://waymo.com/blog/) | 【轉述】 |
| 募資 | 2026-02 募 160 億美元，估值 1,260 億 | [Wikipedia](https://en.wikipedia.org/wiki/Waymo)（引 CNBC 02-02） | 【轉述】 |
| 安全數據 | 到 2026-06，跟人類駕駛基準比：受傷事故少 82%（少 841 起）、重傷以上少 95%、行人受傷少 93% | [Waymo Safety Impact](https://waymo.com/safety/impact/)、Waymo blog 09-24 | 【原文】（Waymo 自己算的，基準方法要在報告中講清楚） |
| 高速公路 | 2025-11 開放部分乘客；**2026-05 到 07 暫停全部高速公路服務** | [Wikipedia Waymo](https://en.wikipedia.org/wiki/Waymo) | 【轉述】；另有「2026-11 加州 DMV 要求停高速公路」只見於維基摘要，未核，不要用 |

### D. 監管：NHTSA／NTSB 案件（查詢日狀態）

| 公司 | 案號 | 內容 | 範圍 | 狀態 | 來源 | 驗證 |
|---|---|---|---|---|---|---|
| Tesla | PE24031 → **EA26002**（約 2026-03-18 升級） | FSD 在低能見度（陽光眩光、霧、灰塵）沒偵測到攝影機看不清，撞前才警示。NHTSA：「did not detect common roadway conditions that impaired camera visibility…until immediately before the crash occurred」 | 3,203,754 輛；9 起事故、1 死 1 傷 | 進行中。2026-07-02 NHTSA 要求交出內部文件「**Radar Saves Us**」，08-12 為期限；之後結果未查到 | [Electrek 03-19](https://electrek.co/2026/03/19/nhtsa-upgrades-tesla-fsd-visibility-investigation-3-2-million-vehicles/)、[Electrek 07-21](https://electrek.co/2026/07/21/nhtsa-tesla-radar-saves-us-document-fsd-probe/) | 【轉述】（要開 NHTSA 原始文件） |
| Tesla | PE25012（2025-10 開） | FSD 闖紅燈、逆向等交通違規，58 起 | 車數未核 | 2026-03 時仍進行中，Tesla 多次延期 | [Electrek 03-19](https://electrek.co/2026/03/19/nhtsa-upgrades-tesla-fsd-visibility-investigation-3-2-million-vehicles/) | 【轉述】 |
| Tesla | 2026-09 起 | Cybercab 沒方向盤、踏板、後視鏡，查它怎麼自我認證 | — | Tesla 獲延期，10-30 前回覆 21 題；之後未查到 | [Not a Tesla App](https://www.notateslaapp.com/news/4813/tesla-robotaxis-accused-of-speeding-in-school-zones-nhtsa-launches-probe) | 【轉述】 |
| Tesla | **DP26010**（2026-10-09） | 陳情：Robotaxi 在學區超速 | 約 1,000 輛（Model Y＋Cybercab）；4 起，無碰撞傷亡 | 審查是否正式立案 | 同上 | 【轉述】 |
| Tesla | SGO 事故回報 | 2026-02 前：約 50 萬英里 9 起事故 ≈ 每 5.5 萬英里一次（人類報警事故約每 50 萬英里一次）；**Tesla 每份回報的事故經過都塗黑** | — | — | [Electrek 2026-02-16](https://electrek.co/2026/02/16/tesla-robotaxi-status-check-8-months-in/) | 【轉述】。Electrek 自己的倍數前後不一（3 倍 vs 9 倍），**比較基準不同不能直接比**，報告只能說「Tesla 不公開細節，外界算法差很大」 |
| Waymo | PE25013（2025-10-17）→ 召回 25E-084（2025-12-10，3,067 輛）→ **RQ26006**（2026-11-06） | 經過停靠中、閃燈伸出停車牌的校車。修補 11-17 推完，**大部分違規發生在修補之後**；NHTSA：「calls into question the effectiveness of the recall remedy」 | 2,895 輛；奧斯汀學區 19 起、亞特蘭大 6 起 | 召回查核進行中；Waymo 稱 2026-03 後未再收到相關罰單 | [stockanalysis（引 Reuters 11-09）](https://stockanalysis.com/news/waymo-school-bus-recall-probe/)、[electrive 11-10](https://electrive.com/2026/11/10/faulty-software-waymo-faces-potential-new-recall) | 【轉述】 |
| Waymo | NTSB **HWY26FH007** | 2026-01-12 07:55 奧斯汀，Waymo 經過正在上學生的校車（同時 6 輛車經過），無碰撞 | — | Ongoing，初步資訊 2026-03-03 | [NTSB](https://www.ntsb.gov/investigations/Pages/HWY26FH007.aspx) | 【原文】 |
| Waymo | **PE26001**（2026-01） | 2026-01-23 聖塔莫尼卡小學上學時間，Waymo 撞到一名孩童（輕傷）；NTSB 也另案調查 | — | 進行中 | [electrive](https://electrive.com/2026/11/10/faulty-software-waymo-faces-potential-new-recall)、[stockanalysis](https://stockanalysis.com/news/waymo-school-bus-recall-probe/) | 【轉述】 |

**觀察**：兩家的案子性質不一樣。Waymo 的案子是「已經是無人車隊，出了特定情境的錯，召回後再查修得好不好」；Tesla 最大的案子查的是**一般車主開的 FSD（320 萬輛）**，焦點正好是純視覺被眩光、霧擋住時怎麼辦。這把 2025 原文「多感測器會混淆 vs. 純視覺」的辯論，變成監管機關正在要的一份內部文件（Radar Saves Us）。

---

## 新角度和鉤子

1. **「穩了」對帳（主鉤子）**：開場放 2025-08 Ray 那句「這事兒穩了」，接著放 2025-07 馬斯克「年底覆蓋半個美國」。然後報數字：2025 年底，奧斯汀約 30 輛車，還坐著安全員。
2. **但別只做打臉清單：「慢的那家先到，快的那家正在追」**：Waymo 用 7 年從鳳凰城走到 10 城、每週 50 萬趟、2.7 億英里；Tesla 從 2026-01 第一輛無人車到 11 月 8 城、德州登記數超過 Waymo。2025 報告說「軟體推送 vs. 逐城攻克」，結果兩家**都是逐城攻克**，只是速度不同。
3. **「Radar Saves Us」**：馬斯克 2025 在 CNBC 說多感測器「容易混淆」，所以拔掉雷達；2026 年 NHTSA 調查 320 萬輛 FSD 的低能見度事故，點名要一份特斯拉內部文件，標題叫「雷達救了我們」。這是全篇最好的口播畫面（文件內容未公開，只能講標題和調查範圍）。
4. **一個數字講完差距**：無人里程 2.7 億 vs. 約 300 萬，差 80 倍以上。對照 EP10 Huntley「還剩幾天」的倒數形式：Tesla 還剩 5 週要變出「數十萬輛無人車」。
5. **兩家都在跟年底賽跑**：Waymo 也說年底要每週 100 萬趟，但 3 月到 8 月一直停在約 50 萬。不是只有馬斯克會喊期限，報告可以公平地對 Waymo 也做一次對帳（12 月發片時結果可能已經出來）。
6. **校車這個畫面**：最被看好的 Waymo，一年內出了「經過停靠的校車」，召回之後還繼續發生。說明安全數據平均很好看（受傷事故少 82%），但監管和家長在意的是特定情境。
7. **聽眾的讀法**（收尾）：聽到「年底前就會…」時問三件事：①有沒有安全員／遠端操作？②是登記數還是在跑的車？③是「部分車」還是「全部車」？這三個字面差異就是 2025 到 2026 所有落差的來源。

建議標題方向：「說好年底半個美國，一年後街上跑的是誰的車 — Robotaxi 一年後對帳」

---

## 跟已做集數怎麼區隔

| 相近內容 | 重疊在哪 | 這篇怎麼分開 |
|---|---|---|
| EP19〈錢不重要之後，誰握著產能〉（ownership-token） | 都是馬斯克 | EP19 講財富、產能所有權；這篇只講自駕，不提財富、xAI、Optimus。開場不要用「馬斯克說未來…」的宏大敘事，直接用一個具體承諾＋期限。 |
| EP10〈還剩幾天：Huntley 的賭注〉 | 「預言對帳」形式 | 形式相同但主題不同；可沿用倒數結構，節目調性一致。不要再用「賭注」當比喻，改用「對帳」。 |
| EP16〈加薪留不住〉（外送）、EP45〈farebox〉 | 交通／平台經濟 | EP16 是外送員薪資，EP45 是台股與旅遊價格，無衝突。Robotaxi 對司機工作的影響**這篇不展開**，留一句即可。 |
| EP46〈practice-on-purpose〉 | 提到民航機師與「自動駕駛」 | 那是飛機的 autopilot 與技能退化，詞同義不同；這篇口播要說「無人車」或「自駕車」，避免聽眾聯想混淆。 |
| 2026 報告 elon-interview（07-26）、xai-will-win（03-24） | 都是馬斯克 | report-candidates.md 已標「與 EP19 重疊」不做；這篇只取自駕承諾，可以引 elon-interview 裡 2026 的自駕說法當對帳的一條（未查，見下）。 |
| 2026 報告 tesla-with-clickhouse | 特斯拉 | 工程觀測平台，無關。 |

已查：episodes/ 底下所有 script.json 只有 EP46 出現「自動駕駛」（指飛機）；沒有任何一集提到 Robotaxi、Waymo、FSD（grep 查詢日 2026-11-22）。docs/report-candidates.md 的 2026 報告中沒有以 Robotaxi 為主題的一篇。

---

## 還沒查到的

1. **CNBC 2025-05-20 逐字稿**：「數十萬甚至超過一百萬輛」「幾個月內 1,000 輛」目前只來自 imitator 原報告，要開 CNBC 原片或逐字稿核對原話。
2. **「half the population」「8 to 10 metro areas」原始出處**：要回 Tesla Q2、Q3 2025 財報電話會議逐字稿。
3. **Tesla 每週付費載客數**：Tesla 從沒公布。要比較只能比無人里程，報告要明講這個不對稱。
4. **Tesla 無人里程 310 萬 vs 330 萬**：開 Tesla Robotaxi Safety Report（10-21）原文。
5. **Tesla 在跑的無人車數**：只有德州登記數（1,302）和追蹤站估計（奧斯汀約 777 輛在服務），沒有官方數字。
6. **Cybercab 個人販售（29,990 美元＋每月 299 美元）**：只有一個追蹤站來源，必須找 Tesla 官方或主流媒體。
7. **Waymo 最新每週載客數**：8 月後沒有新公布；年底 100 萬趟目標是否達成要等 12 月。Alphabet Q3 2026 財報電話會議沒查。
8. **Waymo 目前城市總數與各城開放日**：Waymo 部落格、維基、Dataintelo 互相矛盾（10 / 14 / 15）。報告前逐城對 Waymo 官方公告。
9. **EA26002 後續**：Tesla 有沒有在 08-12 交出「Radar Saves Us」、內容有沒有曝光、是否走向召回。要查 NHTSA 原始文件（static.nhtsa.gov）。
10. **Tesla SGO 事故最新數字**：只有 2026-02 的 9 起／50 萬英里；之後擴張到 300 萬英里的事故數未查。Tesla 自己的 Safety Report 是自報、未經稽核。
11. **2026-11 加州 DMV 要求 Waymo 停高速公路**：只見於維基的自動摘要，未核，不要用。
12. **中國對照組**（百度蘿蔔快跑、小馬智行）：沒查。若報告要回答「全世界誰跑最多」，這段必補；若只做美國兩家對帳可不用。
13. **台灣端**：台灣自駕法規與試辦（如淡海、新竹的自駕巴士）沒查；可當收尾一句，非必要。
14. **elon-interview（2026-07-26 報告）裡的自駕說法**：可當 2026 年中的一條承諾對帳，未開。
