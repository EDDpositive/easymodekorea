# Google Play listing kit

Everything to paste into Play Console. Text limits: name 30, short description 80, full description 4,000 characters.
Graphics are in this repo: icon `icon-512.png`, feature graphic `store/feature-graphic.png` (1024x500), phone screenshots `store/screenshots/1-sos.png` to `8-show.png` (8 images, the most Play allows) (1080x1920, a one-line caption above each screen in a phone frame; upload in that order, SOS first). The plain screens in `shots/` are for the web install prompt. Each other listing has its own eight in its language, same order and captions translated: `store/screenshots/ja/` (ja-JP), `zh-tw/` (zh-TW), `zh-cn/` (zh-CN), `vi/` (vi). Their feature graphics are `store/feature-graphic-ja.png`, `-zh-tw`, `-zh-cn` and `-vi`. In Play Console, open that language's listing and replace the English screenshots and feature graphic with these. Rebuild them with `python tools/make_store_assets.py` (all five) or name languages, for example `python tools/make_store_assets.py ja vi`.

| Field | Value |
|---|---|
| Package name | `com.easymodekorea.app` (cannot change after the first upload) |
| Category | Travel & Local |
| Price | Free, no ads, no in-app purchases |
| Website | https://easymodekorea.com/?ref=play (the tag counts visits from the Play page apart, see [docs/ref-tags.md](../docs/ref-tags.md)) |
| Privacy policy | https://easymodekorea.com/privacy.html |
| Contact email | edandco.biz@gmail.com (already public on the site) |
| Default language | English (United States); add Japanese, Chinese (Traditional), Chinese (Simplified) and Vietnamese. No Korean listing: the app has no Korean screens |

Paste only what is live: each line describes something on easymodekorea.com, which the app opens. When you update the listing, check that the pull request behind every new line is merged to `main` (the same rule as [release-notes.md](release-notes.md)); a line that is not live yet waits.

## English (default)

**App name** (30): `EasyMode Korea SOS & Food Card`

**Short description** (74): `Offline Korea guide: SOS, Korean food card, refused card or app, next step`

**Full description**

```
A Korea travel guide for the moment something goes wrong, and it works offline. Your card is refused. The app wants a Korean phone number. The kitchen can't read your allergy. You can't say where you are. EasyModeKorea gives you the next step in a few taps.

WHEN IT HAPPENS
• SOS: call 119, 112 or the 1330 interpreter line. Tap "Where am I?" and your phone works out the national point number, the location code Korean rescuers use, without data. Say it, show it in Korean, or open your own messages app with the Korean text ready. Nothing is sent unless you press Send.
• My food card: tap what you can't or don't eat, once. Staff read it in big Korean and tap an answer; you read it in your language. It also shows the Korean words to look for on packages. Send the card to a companion's phone as a link.
• Refused? 3 taps: restaurant, taxi, subway and bus, KTX, shop, ATM, app sign-up, online payment. One thing to do now, the Korean to show, and what works with your phone and card, with the date we checked it.
• Your trip days: enter your dates and Home shows only today's steps, from arrival to leaving day in order. Add a step to your calendar and it rings even when the app is closed.

BEFORE YOU FLY
• Korea Ready check: a few taps, no typing, a plan for your own phone, card and trip.
• Short answers first: the verdict, where, cost and time, then numbered steps. Every key fact shows the date it was checked and the source.
• Answers for your phone: say once if you have a Korean number, and guides show what works for you.
• Passport check: tap your passport, age and trip: K-ETA, arrival card or visa, and how long you can stay, from the official list.
• Arrival helper: enter your landing time and see when you can submit the e-Arrival Card.
• Holiday alerts for your dates: what Seollal and Chuseok change for a visitor. All 24 days of 2027 go to your calendar in one tap.

WHILE YOU ARE HERE
• Korean cards: show a driver or staff a sentence in big Korean letters. Make your own card for a hotel name. Play a card aloud when your phone has a Korean voice.
• Ask cards: show a question ("Can I pay by card?"), staff tap one of the Korean answers, and you read it in your language.
• Find nearby: one tap opens Naver Map on the right Korean word for a convenience store, restroom, subway station, police box or pharmacy.
• Places to go: save your stay and other places once, show them to a driver full screen, or open them in Naver Map or KakaoMap. On Android, share a place from Google Maps, Naver Map or KakaoMap straight into the list.
• When something goes wrong: lost phone or passport, missed the last train, card refused, taxi trouble. One screen each, step by step, with call buttons and dated sources.
• A real offline pack: guides, cards, SOS and your trip list open with no signal, and the app tells you when everything is saved.
• Share your stay address and place list with a companion by link or QR code.

TOPICS
Entry rules and arrival forms, airport to the city, Seoul subway and bus, T-money and transit passes, maps, taxis, KTX trains, mobile data and eSIM, cash and ATMs, restaurant bookings, food delivery without a Korean number, translation, shopping and tax refund, luggage storage, power plugs, Busan, Jeju and the DMZ.

FIVE LANGUAGES
English, Japanese, Traditional Chinese, Simplified Chinese and Vietnamese.

PRIVATE BY DESIGN
No account, no ads. Your answers, food card, dates, address and cards stay on your phone. Your location is read only when you tap, worked out on the phone, and never sent to us.

INDEPENDENT
EasyModeKorea is an independent guide, not affiliated with any app, company or government body it writes about. It is not an emergency or medical service: in an emergency call 119 or 112, and ask a doctor or pharmacist about your health. Rules change often, so confirm in the official app or site before you rely on an answer.

Questions or corrections: edandco.biz@gmail.com
```

## Japanese (日本語)

**App name** (23): `EasyMode 韓国旅行ガイド 困ったときに`

**Short description** (47): `オフラインで使える韓国旅行ガイド。SOS位置番号、韓国語の食事カード、断られたときの次の一手。`

**Full description**

```
韓国旅行で「困った」その瞬間のためのガイドです。通信がなくても開けます。カードが使えない。アプリに韓国の電話番号を求められた。厨房にアレルギーが伝わらない。自分の居場所を説明できない。EasyModeKoreaは、数回のタップで次にやることを1つ示します。

困ったとき
• SOS:119(救急・消防)、112(警察)、1330(通訳・24時間)に電話。「ここはどこ?」を押すと、韓国の救助隊が使う国家地点番号をスマホの中だけで計算します。読み上げる、韓国語で見せる、自分のメッセージアプリに韓国語の文を入れて開く、のどれでも。送信を押さない限り、何も送られません。
• 食事カード:食べられないもの、食べないものを一度だけ選びます。スタッフは大きな韓国語を読んで答えを押し、あなたは日本語で読みます。包装で探す韓国語の文字も分かります。同行者のスマホにリンクで送れます。
• 断られたら3タップ:飲食店、タクシー、地下鉄・バス、KTX、店、ATM、アプリ登録、オンライン決済。今やること1つ、見せる韓国語、あなたのスマホとカードでの状況と確認日。
• 旅行日程:日付を入れると、その日にやることだけがホームに出ます。出国日は順番どおり(荷物を預ける前に免税手続き)。カレンダーに入れれば、アプリを閉じていても知らせます。
• アイコンの長押しで、SOS、断られたとき、食事カード、マイページへ。

出発前
• Korea Readyチェック:入力なし、タップだけで、あなたのスマホ・カード・日程に合わせた準備リスト。
• 短い答えが先:結論、場所、費用と時間、次に番号つきの手順。大事な事実には確認日と出典があります。
• パスポートチェック:パスポート・年齢・旅の形を選ぶと、K-ETA・電子入国カード・ビザが要るか、何日いられるかが公式リストで分かります。
• 到着時刻を入れると、電子入国カード(e-Arrival Card)をいつから出せるか分かります。
• 旅行日に旧正月や秋夕が重なると、何が変わるかを知らせます。2027年の祝日24日は一度でカレンダーに入ります。

滞在中
• 韓国語カード:運転手さんや店員さんに大きな韓国語で見せます。ホテル名のカードも作れます。スマホに韓国語の音声があれば読み上げます。
• 質問カード:「カードで払えますか?」などを見せると、相手が韓国語の答えを押し、日本語で読めます。
• コンビニ、トイレ、地下鉄駅、交番、薬局を、正しい韓国語でNaver Mapに開きます。
• 宿と行きたい場所を保存して運転手さんに見せる、Naver MapやKakaoMapで開く。AndroidではGoogleマップやNaver Mapから共有するだけで追加できます。
• スマホやパスポートの紛失、終電を逃した、カードが使えない、タクシーのトラブル。1画面に手順と電話ボタン、日付つきの出典。

テーマ
入国ルール、空港から市内、ソウルの地下鉄・バス、T-moneyと交通パス、地図、タクシー、KTX、eSIMとデータ、現金とATM、飲食店の予約、デリバリー、翻訳、買い物と免税、荷物の預け、電源プラグ、釜山、済州、DMZ。

5言語:英語、日本語、中国語(繁体字・簡体字)、ベトナム語。

登録も広告もありません。答え、食事カード、日付、住所はスマホの中だけに残ります。位置は押したときだけ読み、スマホの中で計算し、こちらには送りません。

EasyModeKoreaは独立したガイドで、紹介するアプリ、会社、政府機関とは関係ありません。救急・医療サービスではありません。緊急のときは119か112に電話し、体のことは医師や薬剤師に聞いてください。ルールはよく変わるため、公式アプリやサイトで確認してから頼ってください。

質問・訂正:edandco.biz@gmail.com
```

## Chinese, Traditional (繁體中文)

**App name** (21): `EasyMode 韓國旅遊自由行 離線指南`

**Short description** (42): `離線可用的韓國自由行指南:SOS位置編號、韓文飲食卡、刷卡或App被拒絕時的下一步。`

**Full description**

```
為韓國旅遊「卡住的那一刻」做的指南,沒有網路也能打開。刷卡被拒絕、App要韓國電話號碼、廚房看不懂你的過敏、說不出自己在哪裡。EasyModeKorea用幾次點按告訴你下一步。

發生狀況時
• SOS:撥打119(救護、消防)、112(警察)、1330(24小時口譯)。點「我在哪裡?」,手機不用網路就算出韓國救援人員使用的國家地點編號。可以唸出來、用韓文給人看,或開啟你自己的簡訊App並填好韓文。不按傳送就不會傳送任何內容。
• 我的飲食卡:把不能吃或不吃的東西選一次。店員看大字韓文並點回答,你用中文看。也列出包裝上要找的韓文字。可用連結傳到同行者的手機。
• 被拒絕?點三下:餐廳、計程車、地鐵與公車、KTX、商店、ATM、App註冊、線上付款。現在做的一件事、給對方看的韓文,以及以你的手機和卡來說能不能用,附確認日期。
• 旅程日期:輸入日期,首頁只顯示當天要做的事,從抵達到離境依順序(行李託運前先辦退稅)。加進行事曆,App關著也會提醒。
• 長按App圖示:SOS、被拒絕?、飲食卡、我的旅程。

出發前
• Korea Ready檢查:不用打字,點幾下就有符合你的手機、卡片和行程的準備清單。
• 先給短答案:結論、地點、費用與時間,再來是編號步驟。重要資訊附確認日期和來源。
• 護照檢查:選護照、年齡和行程,就知道要不要K-ETA、電子入境卡或簽證,以及能待多久,依官方名單並附確認日期。
• 輸入抵達時間,就知道電子入境卡(e-Arrival Card)什麼時候可以填。
• 旅程遇到春節或中秋,告訴你旅客會受什麼影響。2027年的24天假日一次加進手機行事曆。

在韓國
• 韓文卡:用大字韓文給司機或店員看,也能做飯店名稱卡。手機有韓文語音時可以播放。
• 問答卡:出示「可以刷卡嗎?」等問題,對方點韓文回答,你用中文看。
• 一鍵用正確的韓文在Naver Map找便利商店、洗手間、地鐵站、派出所、藥局。
• 儲存住宿和想去的地方,全螢幕給司機看,或用Naver Map、KakaoMap開啟。Android可從Google地圖或Naver Map直接分享加入。
• 遺失手機或護照、錯過末班車、刷卡被拒、計程車糾紛。一個畫面,依序做,附電話按鈕和有日期的來源。

主題
入境規定、機場到市區、首爾地鐵與公車、T-money與交通票券、地圖、計程車、KTX、eSIM與上網、現金與ATM、餐廳訂位、叫外送、翻譯、購物與退稅、寄放行李、插頭、釜山、濟州、DMZ。

5種語言:英文、日文、繁體中文、簡體中文、越南文。

不用註冊,沒有廣告。你的回答、飲食卡、日期、地址都只留在手機裡。只有你點的時候才讀取位置,在手機裡計算,不會傳給我們。

EasyModeKorea是獨立指南,與介紹的App、公司、政府機關沒有合作關係。這不是緊急或醫療服務:緊急時請打119或112,身體問題請問醫師或藥師。規定常變,使用前請在官方App或網站再確認。

問題或更正:edandco.biz@gmail.com
```

## Chinese, Simplified (简体中文)

**App name** (21): `EasyMode 韩国旅游自由行 离线指南`

**Short description** (42): `离线可用的韩国自由行指南:SOS位置编号、韩语饮食卡、刷卡或App被拒绝时的下一步。`

**Full description**

```
为韩国旅游“卡住的那一刻”做的指南,没有网络也能打开。刷卡被拒绝、App要韩国手机号、厨房看不懂你的过敏、说不出自己在哪里。EasyModeKorea用几次点按告诉你下一步。

发生状况时
• SOS:拨打119(急救、消防)、112(警察)、1330(24小时口译)。点“我在哪里?”,手机不用网络就算出韩国救援人员使用的国家地点编号。可以念出来、用韩文给人看,或打开你自己的短信App并填好韩文。不按发送就不会发送任何内容。
• 我的饮食卡:把不能吃或不吃的东西选一次。店员看大字韩文并点回答,你用中文看。也列出包装上要找的韩文字。可用链接发到同行者的手机。
• 被拒绝?点三下:餐厅、出租车、地铁和公交、KTX、商店、ATM、App注册、在线付款。现在做的一件事、给对方看的韩文,以及以你的手机和卡来说能不能用,附确认日期。
• 行程日期:输入日期,首页只显示当天要做的事,从到达到离境按顺序(行李托运前先办退税)。加进日历,App关着也会提醒。
• 长按App图标:SOS、被拒绝?、饮食卡、我的行程。

出发前
• Korea Ready检查:不用打字,点几下就有符合你的手机、卡片和行程的准备清单。
• 先给短答案:结论、地点、费用与时间,再来是编号步骤。重要信息附确认日期和来源。
• 护照检查:选护照、年龄和行程,就知道要不要K-ETA、电子入境卡或签证,以及能待多久,依官方名单并附确认日期。
• 输入到达时间,就知道电子入境卡(e-Arrival Card)什么时候可以填。
• 行程遇到春节或中秋,告诉你旅客会受什么影响。2027年的24天假日一次加进手机日历。

在韩国
• 韩语卡:用大字韩文给司机或店员看,也能做酒店名称卡。手机有韩语语音时可以播放。
• 问答卡:出示“可以刷卡吗?”等问题,对方点韩文回答,你用中文看。
• 一键用正确的韩文在Naver Map找便利店、洗手间、地铁站、派出所、药店。
• 保存住宿和想去的地方,全屏给司机看,或用Naver Map、KakaoMap打开。Android可从Google地图或Naver Map直接分享加入。
• 丢手机或护照、错过末班车、刷卡被拒、出租车纠纷。一个画面,按顺序做,附电话按钮和有日期的来源。

主题
入境规定、机场到市区、首尔地铁和公交、T-money与交通票券、地图、出租车、KTX、eSIM与上网、现金与ATM、餐厅订座、点外卖、翻译、购物与退税、寄存行李、插头、釜山、济州、DMZ。

5种语言:英文、日文、繁体中文、简体中文、越南文。

不用注册,没有广告。你的回答、饮食卡、日期、地址都只留在手机里。只有你点的时候才读取位置,在手机里计算,不会发给我们。

EasyModeKorea是独立指南,与介绍的App、公司、政府机关没有合作关系。这不是紧急或医疗服务:紧急时请打119或112,身体问题请问医生或药师。规定常变,使用前请在官方App或网站再确认。

问题或更正:edandco.biz@gmail.com
```

## Vietnamese (Tiếng Việt)

**App name** (25): `EasyMode Du lịch Hàn Quốc`

**Short description** (76): `Cẩm nang du lịch Hàn Quốc không cần mạng: SOS, thẻ món ăn, việc cần làm ngay`

**Full description**

```
Cẩm nang du lịch Hàn Quốc cho đúng lúc bạn bị kẹt, mở được cả khi không có mạng. Thẻ bị từ chối. Ứng dụng đòi số điện thoại Hàn. Nhà bếp không hiểu bạn dị ứng gì. Bạn không nói được mình đang ở đâu. EasyModeKorea chỉ ra việc cần làm tiếp theo chỉ sau vài lần chạm.

KHI CÓ CHUYỆN
• SOS: gọi 119 (cấp cứu, cứu hỏa), 112 (cảnh sát) hoặc 1330 (phiên dịch 24 giờ). Chạm "Tôi đang ở đâu?" và điện thoại tự tính mã vị trí quốc gia mà đội cứu hộ Hàn Quốc dùng, không cần mạng. Đọc mã, cho xem bằng tiếng Hàn, hoặc mở ứng dụng tin nhắn của bạn với sẵn câu tiếng Hàn. Không bấm Gửi thì không có gì được gửi đi.
• Thẻ ăn uống của tôi: chọn một lần những món bạn không ăn được hoặc không ăn. Nhân viên đọc chữ Hàn lớn và chạm câu trả lời, bạn đọc bằng tiếng Việt. Có cả các từ tiếng Hàn cần tìm trên bao bì. Gửi thẻ sang điện thoại người đi cùng bằng một đường link.
• Bị từ chối? 3 lần chạm: nhà hàng, taxi, tàu điện và xe buýt, KTX, cửa hàng, ATM, đăng ký ứng dụng, thanh toán online. Một việc cần làm ngay, câu tiếng Hàn để cho xem, và tình trạng với điện thoại và thẻ của bạn kèm ngày kiểm tra.
• Ngày đi của bạn: nhập ngày, trang chủ chỉ hiện việc của hôm nay, theo đúng thứ tự từ lúc đến tới lúc về (hoàn thuế trước khi ký gửi hành lý). Thêm vào lịch để được nhắc cả khi ứng dụng đã đóng.
• Nhấn giữ biểu tượng để mở SOS, Bị từ chối?, Thẻ ăn uống và Chuyến đi của tôi.

TRƯỚC KHI BAY
• Kiểm tra Korea Ready: không cần gõ, chỉ vài lần chạm là có danh sách chuẩn bị cho điện thoại, thẻ và lịch trình của bạn.
• Câu trả lời ngắn trước: kết luận, ở đâu, giá và thời gian, rồi các bước. Thông tin quan trọng đều có ngày kiểm tra và nguồn.
• Kiểm tra hộ chiếu: chọn hộ chiếu, độ tuổi và kiểu chuyến đi để biết bạn cần K-ETA, thẻ nhập cảnh điện tử hay thị thực, và được ở bao lâu, theo danh sách chính thức kèm ngày kiểm tra.
• Nhập giờ hạ cánh để biết khi nào nộp được thẻ nhập cảnh điện tử (e-Arrival Card).
• Nếu chuyến đi trùng Tết Hàn hoặc Chuseok, bạn được báo những gì thay đổi. Một chạm để thêm cả 24 ngày lễ năm 2027 vào lịch điện thoại.

KHI Ở HÀN QUỐC
• Thẻ tiếng Hàn: cho tài xế hoặc nhân viên xem câu chữ lớn. Tự tạo thẻ tên khách sạn. Nghe đọc nếu điện thoại có giọng tiếng Hàn.
• Thẻ hỏi: cho xem "Trả bằng thẻ được không?", nhân viên chạm câu trả lời tiếng Hàn, bạn đọc bằng tiếng Việt.
• Một chạm để mở Naver Map với đúng từ tiếng Hàn: cửa hàng tiện lợi, nhà vệ sinh, ga tàu điện, đồn cảnh sát, nhà thuốc.
• Lưu chỗ ở và nơi muốn đến, cho tài xế xem hoặc mở bằng Naver Map, KakaoMap. Trên Android, chia sẻ địa điểm từ Google Maps hoặc Naver Map là thêm ngay.
• Mất điện thoại hoặc hộ chiếu, lỡ chuyến tàu cuối, thẻ bị từ chối, rắc rối taxi. Mỗi việc một màn hình, từng bước, có nút gọi và nguồn kèm ngày.

CHỦ ĐỀ
Quy định nhập cảnh, từ sân bay vào thành phố, tàu điện và xe buýt Seoul, T-money và vé đi lại, bản đồ, taxi, tàu KTX, eSIM và dữ liệu, tiền mặt và ATM, đặt bàn, giao đồ ăn, dịch thuật, mua sắm và hoàn thuế, gửi hành lý, ổ cắm điện, Busan, Jeju, DMZ.

5 NGÔN NGỮ
Anh, Nhật, Trung phồn thể, Trung giản thể, Việt.

Không cần tài khoản, không quảng cáo. Câu trả lời, thẻ ăn uống, ngày đi và địa chỉ chỉ nằm trên điện thoại. Vị trí chỉ được đọc khi bạn chạm, tính ngay trên máy và không gửi cho chúng tôi.

EasyModeKorea là cẩm nang độc lập, không liên kết với ứng dụng, công ty hay cơ quan nhà nước nào được nhắc tới. Đây không phải dịch vụ cấp cứu hay y tế: khi khẩn cấp hãy gọi 119 hoặc 112, và hỏi bác sĩ hoặc dược sĩ về sức khỏe. Quy định thay đổi thường xuyên, hãy xác nhận trên ứng dụng hoặc trang chính thức.

Câu hỏi hoặc góp ý: edandco.biz@gmail.com
```

## Why these words (public Play search, read 2026-11-25)

Rank and installs are what the public Play pages show without a login; how many people search is not shown (not confirmed).

| Search | What the first results are | What we do |
|---|---|---|
| korea travel guide (US) | Two official apps (500K+), then two new small apps in 3rd and 4th place (10+ and 0+ installs) | The exact phrase goes into the English name. Ranking is easy; the two small apps show it brings very few installs |
| du lịch hàn quốc (VN) | Three English-named apps first; one app has the phrase in its Vietnamese name (5K+) and is 6th of only 9 results | Vietnamese name with the exact phrase: the widest gap |
| 韓國旅遊 / 韓國自由行 (TW) | Creatrip (100K+), map, subway and taxi apps, most with Chinese names; an app with 10+ installs is 6th for 韓國旅遊 because the phrase is in its name | Traditional Chinese name with both words and 離線 |
| 韩国旅游 / 韩国自由行 (SG) | The same apps with Chinese names | Simplified Chinese name with both words; Google Play is not in mainland China, so expect little |
| 韓国旅行 ガイド (JP) | Konest map and subway (100K+) and a 10K+ trip app, all with Japanese names | Japanese name, but expect little |
| korean food card, korea offline guide (US) | Recipes, language courses | Not used as main words |

Not used: "allergy" in a name (a food card is not a health app, and the health form says none), other companies' names in a name, "best", "free", "No. 1", lists of words.

## App content forms (draft answers)

Check each answer against the form in front of you: Google rewords these forms from time to time.

| Form | Answer |
|---|---|
| App access | All functionality is available without special access (no login). |
| Ads | No, the app does not contain ads. |
| Target audience | 18 and over. The app is not designed for children. |
| News app | No. |
| Government app | No. |
| Financial features | None. |
| Health | "My app doesn't provide any health features" (read the note below first) |

### Health question: why the health card was taken out (read 2026-11-25)

- Google asks for an **organization** account for "Health apps, such as medical apps and human subjects research apps" ([Choose a developer account type](https://support.google.com/googleplay/android-developer/answer/13634885), [Play Console Requirements](https://support.google.com/googleplay/android-developer/answer/10788890)). This developer account is personal.
- Every app must answer the [Health apps declaration](https://support.google.com/googleplay/android-developer/answer/14738291), closed tests included, and the answer must match what the app does.
- So the first version has no card for illnesses, medicines or blood type. What is left: a restaurant card for foods (a translated phrase), emergency phone numbers, the location code and a Korean sentence to show, and the pharmacy phrases that were there before. No diagnosis, no first-aid instructions, no health records, no sensor or health permission.
- Not confirmed: whether a reviewer counts the SOS screen as "Emergency and First Aid" (Google's wording: emergency preparedness, first aid instructions, disaster response information) or the food card as "Nutrition" (apps focused on specific dietary needs). If a review says an organization account is needed, stop and ask; do not change the answer just to pass.
- The long description keeps one plain line: not an emergency or medical service, ask a doctor or pharmacist.

### Data safety

| Question | Answer |
|---|---|
| Does the app collect or share any required user data types? | Yes |
| Is all collected data encrypted in transit? | Yes (HTTPS only) |
| Can users request that data be deleted? | Yes. By email; method described at https://easymodekorea.com/privacy.html |

| Data type | Collected | Shared | Optional? | Purpose | Why |
|---|---|---|---|---|---|
| App activity: App interactions | Yes | No | Required | Analytics | Page views and button taps are counted with GoatCounter (no cookies, no IP addresses stored, no user profile). |
| Location: Approximate location | Yes | No | Required | Analytics | The analytics service keeps the visitor's country, worked out from the IP address. Declared to be safe. It can be switched off in GoatCounter's settings; then answer No. |
| Personal info: Email address | Yes | No | Optional | App functionality | Only if the user types it into the question or feedback form, to get a reply. |
| App activity: Other user-generated content | Yes | No | Optional | App functionality | The text of a question or feedback the user sends. |

Not collected: name, phone number, precise location, health info, contacts, photos, files, payment info, device IDs, messages.

- **Precise location**: read only when the user taps "Where am I?", turned into a code in the page, kept in memory, never stored or sent. Google says data that is processed only on the device need not be declared ([Data safety help](https://support.google.com/googleplay/android-developer/answer/10787469), read 2026-11-25). The app itself asks for no location permission; the browser inside it asks (the build fails if a location permission appears).
- **Food card, trip dates, ticks, stay address, saved guides, Korean cards**: stored on the phone only, so they are not "collected".
- **Text 119 / Text 112**: opens the user's own messages app with the words filled in. The user presses Send, so the app does not send or collect messages.

"Shared" stays No: GoatCounter, Google Forms and the hosts only process data for the site, which Google does not count as sharing.

### Content rating (IARC questionnaire)

- Category: Reference, News, or Educational.
- Violence, sexual content, profanity, drugs, alcohol, tobacco, gambling: No to all.
- Users can communicate with each other or share content publicly: No (questions go to the developer by form, nothing is shown to other users).
- Shares the user's location with other users: No (the SOS screen fills a text to 119 or 112 in the user's own messages app; the user sends it). Digital purchases: No.
- Expected result: Everyone / PEGI 3 / 전체이용가.

## Notes for later

- The home-screen name is `EasyMode` (the short name in the web manifest). To change it, edit `launcherName` in `android/twa-manifest.json` and `short_name` in `src/app_shell.py`.
- Screenshots show the app in the light theme, in the listing's own language (English set in `store/screenshots/`, the others in a folder per language).
