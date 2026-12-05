# Release notes ("What's new" in Play Console)

Play limit: 500 characters per language (keep each under 480 in case line breaks count twice). Paste the whole block below into the release's "Release notes" box; Play reads the language tags.
The tags are the five store listing languages (see [listing.md](listing.md)), so every tag has a listing to belong to. There is no Korean tag because there is no Korean listing; Korean testers get the Korean message in [closed-test-plan.md](../docs/closed-test-plan.md) and see the English notes on Play.

## 1.1.0 (version code 2): next upload

Run the *Android app bundle* workflow with version code `2` and version name `1.1.0`. This build matters for two lines: sharing a place from a map app needs the new `shareTarget` (#35), and the food card shortcut moved (#36). Each line below belongs to one pull request. Before you paste, delete any line whose pull request is not merged yet:

| Line | Pull request |
|---|---|
| Share a place … into My trip | #35 |
| Send your food card | #32 |
| Food card, one tap from home | #36 |
| Korean cards: the last three | #37 |
| Search finds the right screen | #34 |
| Offline updates | #33 |
| Opens in the phone's language (not in English, which needs no line) | #42 |

```
<en-US>
New in this version:
• Share a place from Google Maps, Naver Map or KakaoMap into My trip, ready to show a taxi driver
• Send your food card to a friend's phone
• My food card, one tap from the home screen
• Korean cards: the last three you showed, one tap to show again
• Search finds the right screen from everyday words
• Offline updates download only the files that changed
Something wrong? Tap 'Send feedback' on any guide.
</en-US>
<ja-JP>
このバージョンの新機能:
• Googleマップ・NAVER Map・KakaoMapから場所を共有すると「マイページ」に入り、そのままタクシーで見せられます
• 食事カードを友だちのスマホに送れます
• ホーム画面から食事カードを1タップで
• 韓国語カード:最近見せた3枚を1タップでもう一度
• ふだんの言葉で検索しても、目的の画面が見つかります
• オフライン用の更新は、変わったファイルだけをダウンロード
• 初めて開いたときから、スマホの言語で表示
おかしな点は各ガイドの「ご意見を送る」から。
</ja-JP>
<zh-TW>
這個版本的新功能:
• 從Google地圖、NAVER Map或KakaoMap分享地點,就會存進「我的旅程」,可直接給計程車司機看
• 把飲食卡傳到朋友的手機
• 從首頁點一下就能出示飲食卡
• 韓文卡:最近出示的三張,點一下再出示
• 用日常用語搜尋,也能找到要的畫面
• 離線更新只下載有變動的檔案
• 第一次打開就用手機的語言顯示
有問題請按指南下方的「提供意見」。
</zh-TW>
<zh-CN>
这个版本的新功能:
• 从Google地图、NAVER Map或KakaoMap分享地点,就会存进“我的行程”,可直接给出租车司机看
• 把饮食卡发到朋友的手机
• 从首页点一下就能出示饮食卡
• 韩文卡:最近出示的三张,点一下再出示
• 用日常用语搜索,也能找到要的页面
• 离线更新只下载有变动的文件
• 第一次打开就用手机的语言显示
有问题请点指南下方的“提供意见”。
</zh-CN>
<vi>
Có gì mới:
• Chia sẻ địa điểm từ Google Maps, NAVER Map, KakaoMap vào mục Của tôi để cho tài xế taxi xem
• Gửi thẻ ăn uống sang điện thoại người đi cùng
• Mở thẻ ăn uống bằng một lần chạm từ màn hình chính
• Thẻ tiếng Hàn: ba thẻ vừa cho xem, chạm để cho xem lại
• Tìm kiếm bằng từ ngữ hằng ngày vẫn ra đúng màn hình
• Cập nhật ngoại tuyến chỉ tải các tệp đã thay đổi
• Mở bằng ngôn ngữ của điện thoại ngay từ lần đầu
Có gì sai? Chạm "Gửi góp ý" dưới mỗi cẩm nang.
</vi>
```

Release name (only you see it): `1.1.0 (2)`

## 1.0.0 (version code 1): first closed test

```
<en-US>
First test version.
• SOS: your location code without data, with Korean to show or text
• My food card: staff tap the answer, you read it in your language
• Refused? 3 taps to the next step
• Trip days: today's steps, calendar reminders
• Korea Ready check and dated guides for your phone
• Korean cards to show, full screen
• Works offline once opened
Please do not call or text 119 or 112 to test.
Something wrong? Tap 'Send feedback' on any guide.
</en-US>
<ja-JP>
最初のテスト版です。
• SOS:通信なしで位置番号、見せる・送る韓国語つき
• 食事カード:スタッフが答えを押し、あなたは日本語で読む
• 断られたら3タップで次の一手
• 旅行日程:その日にやること、カレンダーで通知
• Korea Readyチェックと確認日つきのガイド
• 見せる韓国語カード(全画面)
• 一度開けばオフラインでも使える
テストで119や112に電話・メッセージをしないでください。
おかしな点は各ガイドの「ご意見を送る」から。
</ja-JP>
<zh-TW>
第一個測試版本。
• SOS:不用網路也有位置編號,附可出示或傳送的韓文
• 我的飲食卡:店員點回答,你用中文看
• 被拒絕?點三下知道下一步
• 旅程日期:當天要做的事,行事曆提醒
• Korea Ready檢查與附確認日期的指南
• 給人看的韓文卡(全螢幕)
• 打開一次後離線也能用
測試時請不要真的撥打或傳簡訊給119、112。
有問題請按指南下方的「提供意見」。
</zh-TW>
<zh-CN>
第一个测试版本。
• SOS:不用网络也有位置编号,附可出示或发送的韩文
• 我的饮食卡:店员点回答,你用中文看
• 被拒绝?点三下知道下一步
• 行程日期:当天要做的事,日历提醒
• Korea Ready检查与附确认日期的指南
• 给人看的韩语卡(全屏)
• 打开一次后离线也能用
测试时请不要真的拨打或发短信给119、112。
有问题请点指南下方的“提供意见”。
</zh-CN>
<vi>
Bản thử nghiệm đầu tiên.
• SOS: mã vị trí không cần mạng, câu tiếng Hàn để cho xem hoặc nhắn
• Thẻ ăn uống: nhân viên chạm câu trả lời, bạn đọc bằng tiếng Việt
• Bị từ chối? 3 lần chạm ra bước tiếp theo
• Ngày đi: việc của hôm nay, nhắc bằng lịch
• Kiểm tra Korea Ready và cẩm nang có ngày kiểm tra
• Thẻ tiếng Hàn toàn màn hình
• Mở một lần là dùng được không cần mạng
Khi thử, đừng gọi hay nhắn tin thật tới 119, 112.
Có gì sai? Chạm "Gửi góp ý" dưới mỗi cẩm nang.
</vi>
```

Release name (only you see it): `1.0.0 (1) closed test`
