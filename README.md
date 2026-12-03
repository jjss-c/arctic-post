<a id="zh"></a>

# 北極郵局：使命必達 🎅✉️

**中文** ｜ [English](#en)

寫信給聖誕老人，通過北極海關的乖寶寶審核，讓紙飛機飛越世界地圖，最後由一位肌肉快遞員把你的願望扛到面前。

2026 年末聖誕限定的網頁小遊戲，用手機或電腦的瀏覽器打開就能玩，不用下載、不用註冊。

**👉 [立即試玩](https://jjss-c.github.io/arctic-post/)**

![手機版遊戲流程：寫信、審核、寄送、回信、送達](screenshots/flow-mobile.jpg)

## 遊戲流程

1. **寫信**：寫下願望（最多 40 字），從 25 個地方選一個寄出地，署名，也可以加一張塗鴉。
2. **審核**：北極海關從題庫抽 5 題乖寶寶問答，每答一題都會跳出分數、增減血條，海關人員還會吐槽。
3. **寄送**：信摺成紙飛機，從出發地飛到芬蘭的聖誕老人村，途中會遇到海鷗、鯨魚、沙塵暴等隨機事件。
4. **回信**：聖誕老人依照出發地、乖寶寶指數和願望內容回信，好笑但永遠站在你這邊。
5. **送達**：快遞員從遠方衝過來，在最後一刻按「抱抱！」可以給他一個愛的大抱抱。最後可以產生分享卡傳給朋友。

| 世界地圖飛行（電腦版） | 分享卡 |
| --- | --- |
| ![紙飛機飛越世界地圖](screenshots/map-desktop.jpg) | ![分享卡](screenshots/share-card.jpg) |

## 內容

- **25 個出發地**，涵蓋七大洲，每個地方都有專屬郵票、地圖地標、旁白和途中事件（共 32 種）
- **33 類願望**、約 370 個關鍵字：錢錢、脫單、考試、抽卡、股市、房貸……聖誕老人都有話說
- **乖寶寶審核**：25 題題庫、125 個選項，8 種稱號；100% 會由隱藏快遞員親自送達，0% 也有特別禮物
- **5 位快遞員**：肌肉麋鹿、袋鼠、雪人、精靈，還有一位隱藏角色，抱過的快遞員會收進抱抱圖鑑
- 還有 7 個藏在預設願望裡的彩蛋（標 ✦ 的那些）

## 技術

整個遊戲只有一個 `index.html`：

- 圖案、動畫全部用 SVG 和 CSS 畫，沒有任何圖片素材
- 音效用 Web Audio API 即時合成
- 分享卡用 Canvas 繪製（1080×1620），手機可以透過系統分享選單直接傳到 LINE、IG 或存進相簿，卡片下方印有遊戲網址；也可以只分享遊戲連結
- 唯一的外部資源是 Google Fonts 的「Chiron GoRound TC」圓體字型

## 怎麼做出來的

這是一個 **vibe coding** 作品：作者不寫程式，從一個 IG 上看到的靈感開始，用 Claude 以對話的方式一輪一輪做出來。2026 年 12 月 1 日晚上做出第一版，兩天內迭代了 13 個版本，邊做邊給朋友試玩。

每一輪的流程：

1. 提出想法，或描述「看到什麼、哪裡怪怪的」（例如「手機上路牌被切掉了」）
2. Claude 修改程式
3. 自動試玩 10 輪，隨機選出發地、願望、署名和答案，並在 360～1440 寬的螢幕上檢查文字有沒有超出框
4. 上線給朋友玩，收集回饋，回到第 1 步

### 版本演進重點

| 版本 | 改了什麼 |
| --- | --- |
| v13.6 | 分享卡視窗改成兩顆按鈕：「分享圖片」和「分享遊戲連結」，玩家一看就知道要傳什麼 |
| v13.5 | 分享卡最下面印上遊戲網址；按分享時順便複製連結（LINE、IG 傳圖片時常會丟掉附帶的文字） |
| v13.4 | 加上作者 jjss_c 的 logo：分享卡右下角淡淡蓋一個，頁尾顯示版本號 |
| v13.3 | 搬到 GitHub Pages：加上系統分享按鈕（解決 iPhone 存不了分享卡）、連結預覽圖 |
| v13.2 | 禮物改成每類隨機抽，新增貸款、股市類願望（共 33 類） |
| v13.1 | 關鍵字擴充到約 350 個，修正「升職」被當成「不想上班」 |
| v13 | 答題即時計分與海關吐槽、8 種稱號、隱藏快遞員、抱抱按鈕與抱抱圖鑑 |
| v12 | 乖寶寶審核大改：25 題題庫、保留扣分選項，低分改蓋「特赦」章 |
| v11 | 出發地擴充到 25 處，聖誕老人回信加上暖心 P.S. |
| v10 | 分享卡改版：航空信封、聖誕燈串、雪景村莊與距離路牌 |
| v6～v9 | 出發地涵蓋七大洲、地圖地標、實際距離計算、台詞全面校對 |
| v4～v5 | 塗鴉看板、乖寶寶審核、隨機快遞員、選擇出發地 |
| v1 | 寫信、紙飛機、聖誕老人吐槽、肌肉麋鹿送達 |

完整的開發紀錄（每一版改了什麼、遇到的問題與解法）在 [DEVLOG.md](DEVLOG.md)。

### 學到的事

- 先做出能從頭玩到尾的最小版本，再一輪一輪加功能，比一開始就規劃完整更快。
- 不懂程式也能精準修正：描述「看到什麼、感覺哪裡不對」就夠了。
- 朋友試玩找到的問題比任何規劃都多：iPhone 存不了圖、手機畫面被裁切、台詞對不上，都是實際玩了才發現。
- 內容越多越需要整體校對：加了 25 個地點和 30 多類台詞後，要回頭檢查每個組合說不說得通。

## 版權

© 2026 jjss-c。原始碼公開供參考與觀看，未提供開源授權；如需使用或改作，請先聯絡作者。

---

<a id="en"></a>

# Arctic Post: Mission Delivered 🎅✉️

[中文](#zh) ｜ **English**

Write a letter to Santa, get through the North Pole customs "good kid" check, watch your letter fly across the world map as a paper plane, and finally have a very buff courier carry your wish right to your door.

A small Christmas 2026 web game. It runs in any phone or computer browser, with nothing to download and no sign-up.

> **Note:** the game itself is in Traditional Chinese only. It was made for my friends in Taiwan, and a lot of the jokes only work in Chinese. An English version might come later.

**👉 [Play now](https://jjss-c.github.io/arctic-post/)**

## How it plays

1. **Write**: write a wish (up to 40 characters), pick where you're sending it from (25 places), sign it, and add a doodle if you like.
2. **Customs check**: North Pole customs asks you 5 "were you good this year?" questions. Every answer pops up a score, moves a health bar, and gets a comment from the customs officer.
3. **Flight**: the letter folds into a paper plane and flies to Santa Claus Village in Finland, running into a random event on the way (seagulls, whales, sandstorms…).
4. **Santa's reply**: Santa writes back based on where you live, your good-kid score and your wish. He roasts you a little, but he's always on your side.
5. **Delivery**: the courier sprints toward you. Hit "Hug!" at the very last moment to give them a big hug. At the end you can make a share card for your friends.

## What's inside

- **25 starting points** on all seven continents, each with its own stamp, map landmark, narration and in-flight events (32 in total)
- **33 wish categories** and about 370 keywords: money, finding love, exams, gacha luck, the stock market, mortgages… Santa has something to say about all of them
- **The good-kid check**: 25 questions, 125 answers, 8 titles. Score 100% and a secret courier delivers in person; score 0% and you still get a special gift
- **5 couriers**: a buff reindeer, kangaroo, snowman, elf, and one hidden character. Everyone you hug goes into your hug collection
- 7 Easter eggs hidden in the suggested wishes (the ones marked ✦)

## Tech

The whole game is a single `index.html`:

- All art and animation are drawn with SVG and CSS, with no image files
- Sound effects are synthesized live with the Web Audio API
- The share card is drawn on a Canvas (1080×1620); on phones it can go straight to LINE or Instagram, or into the photo album, through the system share sheet, with the game link printed at the bottom; you can also share just the game link
- The only outside resource is the "Chiron GoRound TC" font from Google Fonts

## How it was made (a beginner's diary)

This is a **vibe coding** project. I don't write code. It started from an idea I saw on Instagram, and I built it with Claude by just talking, one round at a time. The first version was done on the night of December 1, 2026, and it went through 13 versions in two days while friends played along.

Every round went like this:

1. Share an idea, or describe what I see and what feels off (like "the road sign gets cut off on my phone")
2. Claude changes the code
3. An automated player runs 10 rounds with random places, wishes, names and answers, and checks on screens from 360 to 1440 pixels wide that no text spills out of its box
4. Put it online for friends, collect feedback, back to step 1

### Version highlights

| Version | What changed |
| --- | --- |
| v13.6 | The share dialog now has two clear buttons: "Share picture" and "Share game link" |
| v13.5 | The game link is now printed at the bottom of the share card, and sharing also copies the link (LINE and Instagram often drop the text that comes with a shared picture) |
| v13.4 | Added my jjss_c logo: a faint one on the share card, plus the version number in the footer |
| v13.3 | Moved to GitHub Pages: system share button (fixes saving the share card on iPhone) and a link preview image |
| v13.2 | Gifts are now random per category; new mortgage and stock-market wishes (33 categories) |
| v13.1 | Keywords expanded to about 350; "promotion" is no longer read as "I don't want to work" |
| v13 | Live scoring with customs comments, 8 titles, the hidden courier, the hug button and hug collection |
| v12 | Customs check overhaul: 25-question pool, kept the minus-point answers, a "pardoned" stamp for low scores |
| v11 | 25 starting points; Santa's reply gets a warm P.S. |
| v10 | Share card redesign: airmail envelope, Christmas lights, snowy village and a distance signpost |
| v6–v9 | Starting points on all seven continents, map landmarks, real distances, a full proofread of every line |
| v4–v5 | Doodle sign, good-kid check, random couriers, choosing where to send from |
| v1 | Write a letter, paper plane, Santa's roast, buff reindeer delivery |

The full dev log (every version, every problem and how it was fixed) is in [DEVLOG.md](DEVLOG.md), written in Chinese.

### What I learned

- Making a tiny version you can play from start to finish, then adding to it round by round, is faster than planning everything up front.
- You can fix things precisely without knowing code: describing what you see and what feels wrong is enough.
- Friends playing it found more problems than any plan: the iPhone share card, the cropped phone screen, lines that didn't match the wish. I only found them by actually playing.
- The more content you add, the more you need to check it all together: after adding 25 places and 30-plus wish categories, I had to go back and make sure every combination still made sense.

## Copyright

© 2026 jjss-c. The source code is public to read and look at, but it has no open-source license. Please contact me before using or adapting it.
