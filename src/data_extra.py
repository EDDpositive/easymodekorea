"""EasyModeKorea: hero, trust, phrase cards, first-24-hours, changelog and host-stay strings.
Facts here follow data.py's sources. The changelog is the public record of what we updated.
"""

BRAND = "EasyModeKorea"

X = {
    "en": {
        "hook": "Korea's apps on Hard Mode? Switch to Easy Mode.",
        "lede": "Most Korean apps ask for a Korean phone number. Pick your setup once, and every answer here shows what works for you, with the date we last checked it.",
        "trust": "Made in Seoul. Every answer is checked against official notices and traveler reports, and every check is dated. No app pays to be listed.",
        "glance": "At a glance",
        "staff": "Show this to staff", "means": "Means",
        "others": "Other setups", "related": "Related guides",
        "your_mode": "Your setup",
        "change_mode": "Change",
        "nav_first": "First 24 hours", "nav_changes": "What changed",
        "first_title": "Your first 24 hours in Korea, in order",
        "first_lead": "The trip goes wrong in the first few hours: at the airport, in the taxi, at check-in. Do these in order.",
        "first": [
            ["Before you fly", "Submit the e-Arrival Card online in the 3 days before you land (e-arrivalcard.go.kr). Check whether your nationality needs a K-ETA (k-eta.go.kr)."],
            ["Before you fly", "Install the apps on your checklist and set them up on home Wi-Fi."],
            ["On landing", "Switch on your eSIM data before you leave the plane, so maps and messages work at immigration."],
            ["At the airport", "Buy a T-money card at an airport convenience store and top it up with cash. On iPhone, Mobile T-money is an option."],
            ["Into the city", "Take the airport railroad (AREX) or an airport bus, or call a taxi with k.ride or Uber."],
            ["At your stay", "Show your host's address card to the driver. If your host sent you a link, it's at the top of this page."],
            ["First evening", "Verify Naver with your passport and set up CatchTable Global, so dinner bookings work."],
        ],
        "changes_title": "What changed in 2026",
        "changes_lead": "Korean apps change often, and old guides don't update. This is our public log of changes we've applied.",
        "changes": [
            ["2026-11-13", "Google's map-data export got final approval. Google driving and walking directions are expected from 2027 at the earliest."],
            ["2026-11-24", "Chinese tour groups of 3 or more can keep entering visa-free for up to 15 days until 31 Dec 2027."],
            ["2026-11-23", "The temporary K-ETA exemption was extended to 31 Dec 2027 for the countries exempt now."],
            ["2026-11-23", "AREX: the T-money machines at the Incheon Airport stations sell a card with 10,000 won loaded for 15,000 won, and take foreign credit cards."],
            ["2026-10-01", "KTX tickets now open two months ahead."],
            ["2026-10-01", "Climate Card short passes now cover Seoul only. Stations in Gimpo city, Goyang, Gwacheon, Guri, Seongnam, Hanam and Namyangju were dropped."],
            ["2026-09-01", "SRT was folded into KORAIL. All high-speed trains are now sold as KTX."],
            ["2026-09-01", "The 30-day Climate Card was replaced by K-Pass. The 1 to 7-day tourist passes are still sold."],
            ["2026-08", "The KORAIL+ app replaced Korail Talk."],
            ["2026-07", "Baemin: visitors can order with a foreign phone number. Seoul added delivery zones at Han River parks."],
            ["2026-06-04", "Naver added passport verification, so visitors can book and pay on Naver Map."],
            ["2026-06-02", "Baemin: Apple Pay now accepts foreign cards."],
            ["2026-03", "Mobile T-money on iPhone started accepting some foreign cards for top-up."],
            ["2026-02-04", "Baemin added English, Japanese and Chinese."],
            ["2026-02", "The government conditionally approved Google's map-data export. Better Google routing is not confirmed yet."],
            ["2025-01-08", "Official notice (no start date given). Visitors without a valid K-ETA, including those exempt from it, hand in an arrival card: the free e-Arrival Card online from 72 hours before landing, or a paper card before immigration (e-Arrival Card notice and FAQ, read 1 Dec 2026)."],
        ],
        "stay_title": "Your stay", "stay_from": "Prepared by {h}",
        "taxi_card": "Show this to your taxi driver", "taxi_ko": "기사님, 이 주소로 가 주세요.", "taxi_means": "Please take me to this address.",
        "deliv_card": "Your delivery address", "deliv_ko": "문 앞에 두고 가 주세요.", "deliv_means": "Please leave it at the door.",
        "station": "Nearest station", "checkin": "Check-in", "contact": "Contact your host", "note": "Note from your host",
        "map": "Open in Naver Map",
    },
    "ja": {
        "hook": "韓国のアプリはハードモード? イージーモードに切り替えよう。",
        "lede": "韓国のアプリの多くは韓国の電話番号を求めます。状況を一度選ぶだけで、このサイトのすべての回答があなた向けになり、最後に確認した日付もわかります。",
        "trust": "ソウルで制作。各回答は公式発表と旅行者の報告で確認し、確認日を記録しています。掲載料は受け取っていません。",
        "glance": "ひと目で",
        "staff": "スタッフに見せる", "means": "意味",
        "others": "ほかの状況", "related": "関連ガイド",
        "your_mode": "あなたの状況", "change_mode": "変更",
        "nav_first": "最初の24時間", "nav_changes": "変更履歴",
        "first_title": "韓国での最初の24時間、この順番で",
        "first_lead": "旅のつまずきは最初の数時間に集中します。空港、タクシー、チェックイン。この順番で進めましょう。",
        "first": [
            ["出発前", "到着前3日以内にe-Arrival Cardをオンラインで提出(e-arrivalcard.go.kr)。自分の国籍にK-ETAが必要か確認(k-eta.go.kr)。"],
            ["出発前", "チェックリストのアプリを入れ、自宅のWi-Fiで設定しておく。"],
            ["着陸したら", "機内でeSIMのデータをオンにして、入国審査のときから地図やメッセージを使えるようにする。"],
            ["空港で", "空港のコンビニでT-moneyカードを買い、現金でチャージ。iPhoneならモバイルT-moneyも使えます。"],
            ["市内へ", "空港鉄道(AREX)か空港バスに乗るか、k.ride・Uberでタクシーを呼ぶ。"],
            ["宿に着いたら", "宿の住所カードを運転手に見せる。宿からリンクが届いていれば、このページの一番上にあります。"],
            ["最初の夜", "Naverをパスポートで認証し、CatchTable Globalを設定して夕食の予約に備える。"],
        ],
        "changes_title": "2026年の変更点",
        "changes_lead": "韓国のアプリはよく変わり、古いガイドは更新されません。私たちが反映した変更を公開しています。",
        "changes": [
            ["2026-11-13", "Googleの地図データ持ち出しが最終承認。車・徒歩の経路案内は早くて2027年から。"],
            ["2026-11-24", "中国人の3人以上の団体ツアーは、2027年12月31日までビザなしで最長15日入国できることに。"],
            ["2026-11-23", "K-ETAの一時免除が、今免除されている国について2027年12月31日まで延長。"],
            ["2026-11-23", "AREX: 仁川空港の駅のT-money販売機で、1万ウォン入りのカードを1万5千ウォンで販売。海外のクレジットカードも使える。"],
            ["2026-10-01", "KTXの予約が2か月前から可能に。"],
            ["2026-10-01", "クライメートカード短期券はソウルだけで使えるように。金浦市、高陽、果川、九里、城南、河南、南楊州の駅は対象外に。"],
            ["2026-09-01", "SRTがKORAILに統合され、高速列車はすべてKTXとして販売。"],
            ["2026-09-01", "30日券のクライメートカードがK-Passに移行。1〜7日の観光客向けパスは引き続き販売。"],
            ["2026-08", "KORAIL+アプリがKorail Talkに代わる。"],
            ["2026-07", "Baemin: 海外の電話番号で注文可能に。ソウル市は漢江公園に配達ゾーンを案内。"],
            ["2026-06-04", "Naverがパスポート認証を導入し、旅行者もNaver Mapで予約・決済が可能に。"],
            ["2026-06-02", "Baemin: Apple Payで海外カードが使えるように。"],
            ["2026-03", "iPhoneのモバイルT-moneyで一部の海外カードからチャージが可能に。"],
            ["2026-02-04", "Baeminが英語・日本語・中国語に対応。"],
            ["2026-02", "政府がGoogleの地図データ持ち出しを条件付きで承認。経路案内の改善は未確認。"],
            ["2025-01-08", "公式のお知らせ(開始日の記載なし)。有効なK-ETAがない人は、K-ETA免除の人も含め到着カードを出します。無料の電子到着カードは到着72時間前からオンラインで、間に合わなければ入国審査の前に紙のカードで(電子到着カードのお知らせとFAQ、2026年12月1日確認)。"],
        ],
        "stay_title": "あなたの宿", "stay_from": "{h}より",
        "taxi_card": "タクシーの運転手に見せる", "taxi_ko": "기사님, 이 주소로 가 주세요.", "taxi_means": "この住所までお願いします。",
        "deliv_card": "デリバリーの届け先", "deliv_ko": "문 앞에 두고 가 주세요.", "deliv_means": "ドアの前に置いてください。",
        "station": "最寄り駅", "checkin": "チェックイン", "contact": "宿への連絡", "note": "宿からのメモ",
        "map": "Naver Mapで開く",
    },
    "zh-tw": {
        "hook": "韓國App是困難模式?切換成簡單模式。",
        "lede": "大多數韓國App都要韓國電話號碼。選一次你的狀況,這裡每個答案都會顯示你能用的方法,還有我們最後確認的日期。",
        "trust": "在首爾製作。每個答案都對照官方公告與旅客回報確認,並標示確認日期。我們不收任何App的上架費。",
        "glance": "一眼看懂",
        "staff": "給店員看", "means": "意思",
        "others": "其他狀況", "related": "相關指南",
        "your_mode": "你的狀況", "change_mode": "更改",
        "nav_first": "最初24小時", "nav_changes": "更新紀錄",
        "first_title": "到韓國的最初24小時,照這個順序",
        "first_lead": "旅行最容易卡關的就是剛到的幾小時:機場、計程車、入住。照這個順序做。",
        "first": [
            ["出發前", "在抵達前3天內線上填寫e-Arrival Card(e-arrivalcard.go.kr)。確認你的國籍是否需要K-ETA(k-eta.go.kr)。"],
            ["出發前", "安裝清單上的App,在家裡的Wi-Fi先設定好。"],
            ["降落時", "下飛機前先開啟eSIM上網,入境時就能用地圖和訊息。"],
            ["在機場", "在機場便利商店買T-money卡,用現金儲值。iPhone也可以用Mobile T-money。"],
            ["進市區", "搭機場鐵路(AREX)或機場巴士,或用k.ride、Uber叫計程車。"],
            ["到住宿", "把住宿地址卡給司機看。如果房東傳了連結給你,就在這一頁最上方。"],
            ["第一晚", "用護照完成Naver認證,設定CatchTable Global,晚餐就能訂位。"],
        ],
        "changes_title": "2026年的變動",
        "changes_lead": "韓國App常常變,舊指南卻不會更新。這是我們已反映的變動公開紀錄。",
        "changes": [
            ["2026-11-13", "Google地圖資料出口獲最終批准,開車和步行路線最快2027年推出。"],
            ["2026-11-24", "中國大陸3人以上團體免簽入境(最長15天)延長到2027年12月31日。"],
            ["2026-11-23", "K-ETA暫時免除延長到2027年12月31日,適用目前免申請的國家。"],
            ["2026-11-23", "AREX:仁川機場車站的T-money售卡機賣內含1萬韓元的卡,一張1萬5千韓元,可以刷國外信用卡。"],
            ["2026-10-01", "KTX改為提前兩個月開放訂票。"],
            ["2026-10-01", "氣候同行卡短期券改為只限首爾使用,金浦市、高陽、果川、九里、城南、河南、南楊州的車站已排除。"],
            ["2026-09-01", "SRT併入KORAIL,所有高鐵列車都以KTX名義販售。"],
            ["2026-09-01", "30日氣候同行卡改由K-Pass取代,1至7日觀光客票券仍在販售。"],
            ["2026-08", "KORAIL+ App取代Korail Talk。"],
            ["2026-07", "Baemin:可用國外電話號碼下單。首爾市在漢江公園設外送區。"],
            ["2026-06-04", "Naver推出護照認證,旅客也能在Naver Map訂位和付款。"],
            ["2026-06-02", "Baemin:Apple Pay開始接受國外卡。"],
            ["2026-03", "iPhone的Mobile T-money開始接受部分國外信用卡儲值。"],
            ["2026-02-04", "Baemin支援英文、日文和中文。"],
            ["2026-02", "政府有條件批准Google地圖資料出口,導航是否改善尚未確認。"],
            ["2025-01-08", "官方公告(未寫開始日期)。沒有有效K-ETA的旅客(包括免K-ETA者)要交入境卡:抵達前72小時起可線上免費填電子入境卡,來不及就在入境審查前填紙本(電子入境卡公告與常見問題,2026年12月1日確認)。"],
        ],
        "stay_title": "你的住宿", "stay_from": "由 {h} 提供",
        "taxi_card": "給計程車司機看", "taxi_ko": "기사님, 이 주소로 가 주세요.", "taxi_means": "請載我到這個地址。",
        "deliv_card": "外送地址", "deliv_ko": "문 앞에 두고 가 주세요.", "deliv_means": "請放在門口。",
        "station": "最近的車站", "checkin": "入住時間", "contact": "聯絡房東", "note": "房東的話",
        "map": "用Naver Map開啟",
    },
}

# Phrase cards: Korean sentence to show staff, and what it means in each language.
PHRASES = {
    "data": [["와이파이 비밀번호가 뭐예요?", {"en": "What's the Wi-Fi password?", "ja": "Wi-Fiのパスワードは何ですか?", "zh-tw": "Wi-Fi密碼是什麼?"}]],
    "maps": [["여기 어떻게 가요?", {"en": "How do I get here? (show the map)", "ja": "ここへはどう行けばいいですか?(地図を見せる)", "zh-tw": "這裡要怎麼去?(給對方看地圖)"}]],
    "taxi": [["기사님, 이 주소로 가 주세요.", {"en": "Please take me to this address.", "ja": "この住所までお願いします。", "zh-tw": "請載我到這個地址。"}],
             ["기사님께 직접 결제할게요.", {"en": "I'll pay you directly.", "ja": "運転手さんに直接払います。", "zh-tw": "我直接付給司機。"}]],
    "transit": [["티머니 충전해 주세요. 만 원이요.", {"en": "Please top up my T-money. 10,000 won.", "ja": "T-moneyをチャージしてください。1万ウォンです。", "zh-tw": "請幫我儲值T-money,一萬韓元。"}]],
    "ktx": [["이 표 몇 번 타는 곳이에요?", {"en": "Which platform is this ticket for?", "ja": "この切符は何番乗り場ですか?", "zh-tw": "這張票在第幾月台搭車?"}]],
    "food-booking": [["한국 번호가 없는데 대기 명단에 올려 주실 수 있나요?", {"en": "I don't have a Korean number. Could you add me to the waitlist?", "ja": "韓国の番号がないのですが、順番待ちに入れてもらえますか?", "zh-tw": "我沒有韓國號碼,可以幫我登記候位嗎?"}]],
    "delivery": [["배달 주문 좀 도와주실 수 있나요?", {"en": "Could you help me order delivery? (for your host or front desk)", "ja": "デリバリーの注文を手伝ってもらえますか?(宿やフロントに)", "zh-tw": "可以幫我叫外送嗎?(請房東或櫃台幫忙)"}]],
    "airport": [["공항철도 타는 곳이 어디예요?", {"en": "Where do I catch the airport train (AREX)?", "ja": "空港鉄道の乗り場はどこですか?", "zh-tw": "機場鐵路在哪裡搭?"}]],
    "shopping": [["택스 프리 해 주세요. 한 번에 계산할게요.", {"en": "Tax free, please. I'll pay for everything at once.", "ja": "免税でお願いします。まとめて会計します。", "zh-tw": "麻煩幫我退稅,我一次結帳。"}]],
    "luggage": [["여기 짐 맡길 수 있어요?", {"en": "Can I leave my luggage here?", "ja": "ここに荷物を預けられますか?", "zh-tw": "這裡可以寄放行李嗎?"}]],
    "health": [["열이 나요. 약 있어요?", {"en": "I have a fever. Do you have medicine for it?", "ja": "熱があります。薬はありますか?", "zh-tw": "我發燒了,有藥嗎?"}]],
    "entry": [["이 서류 작성하는 것 좀 도와주세요.", {"en": "Could you help me fill in this form?", "ja": "この書類の記入を手伝ってもらえますか?", "zh-tw": "可以幫我填這份表格嗎?"}]],
    "status": [["체류자격 변경을 신청하고 싶어요.", {"en": "I'd like to apply for a change of status of stay.", "ja": "在留資格の変更を申請したいです。", "zh-tw": "我想申請變更居留資格。"}]],
    "pension": [["국민연금 반환일시금을 청구하고 싶어요.", {"en": "I'd like to claim my National Pension lump-sum refund.", "ja": "国民年金の返還一時金を請求したいです。", "zh-tw": "我想申請國民年金返還一次金。"}]],
    "extend": [["체류기간 연장을 신청하러 왔어요.", {"en": "I'm here to apply for an extension of my stay.", "ja": "在留期間の延長を申請しに来ました。", "zh-tw": "我來申請延長居留期間。"}]],
    "residence": [["외국인등록을 하러 왔어요.", {"en": "I'm here to apply for alien registration.", "ja": "外国人登録の申請に来ました。", "zh-tw": "我來申請外國人登錄。"}]],
    "insurance": [["건강보험료 고지서가 안 왔어요. 확인해 주세요.", {"en": "My health insurance bill hasn't arrived. Could you check for me?", "ja": "健康保険料の請求書が届いていません。確認してもらえますか?", "zh-tw": "我沒收到健康保險繳費單,可以幫我查一下嗎?"}]],
    "idcheck": [["외국인등록증으로 제 명의 휴대폰을 개통하고 싶어요.", {"en": "I'd like to open a phone line in my name with my residence card.", "ja": "外国人登録証で、自分名義の携帯を開通したいです。", "zh-tw": "我想用外國人登錄證辦本人名下的手機門號。"}]],
    "bank": [["계좌를 만들고 싶어요. 외국인등록증과 여권을 가져왔어요.", {"en": "I'd like to open an account. I brought my residence card and passport.", "ja": "口座を作りたいです。外国人登録証とパスポートを持ってきました。", "zh-tw": "我想開帳戶。我帶了外國人登錄證和護照。"}]],
    "cash": [["외국 카드 되는 ATM이 어디 있어요?", {"en": "Where is an ATM that takes foreign cards?", "ja": "外国のカードが使えるATMはどこですか?", "zh-tw": "哪裡有能用外國卡的ATM?"}]],
    "power": [["여기 충전할 수 있는 콘센트 있어요?", {"en": "Is there an outlet here where I can charge my phone?", "ja": "ここに充電できるコンセントはありますか?", "zh-tw": "這裡有可以充電的插座嗎?"}]],
    "gimpo": [["9호선 급행 타는 곳이 어디예요?", {"en": "Where do I catch the Line 9 express train?", "ja": "9号線の急行の乗り場はどこですか?", "zh-tw": "9號線急行在哪裡搭?"}]],
    "busan": [["부산 가는 기차표를 사고 싶어요.", {"en": "I'd like to buy a train ticket to Busan.", "ja": "釜山行きの電車の切符を買いたいです。", "zh-tw": "我想買去釜山的火車票。"}]],
    "krpass": [["이 기차표는 지정석이에요?", {"en": "Is this train ticket for a reserved seat?", "ja": "この切符は指定席ですか?", "zh-tw": "這張車票是指定座位嗎?"}]],
    "dmz": [["여권을 가져왔어요. 투어 집합 장소가 어디예요?", {"en": "I brought my passport. Where is the tour meeting point?", "ja": "パスポートを持ってきました。ツアーの集合場所はどこですか?", "zh-tw": "我帶了護照。導覽集合地點在哪裡?"}]],
    "jeju": [["렌터카 반납 장소가 어디예요?", {"en": "Where do I return the rental car?", "ja": "レンタカーの返却場所はどこですか?", "zh-tw": "租來的車要在哪裡還?"}]],
    "transitpass": [["관광객용 교통카드는 어디서 살 수 있어요?", {"en": "Where can I buy the tourist transit pass?", "ja": "観光客向けの交通パスはどこで買えますか?", "zh-tw": "觀光客用的交通票券在哪裡買?"}]],
    "translate": [["영어 메뉴 있어요?", {"en": "Do you have an English menu?", "ja": "英語のメニューはありますか?", "zh-tw": "有英文菜單嗎?"}]],
}

# Short tile labels, short setup labels and section labels for the compact layout.
SHORT = {
    "en": {"tasks": {"data": "Phone & data", "airport": "Airport to city", "maps": "Maps", "taxi": "Taxi", "transit": "Subway & bus", "ktx": "KTX trains", "food-booking": "Restaurant booking", "delivery": "Food delivery", "translate": "Translation", "shopping": "Shopping & tax refund", "luggage": "Luggage", "health": "Sick or hurt", "entry": "Entry rules", "cash": "Cash & ATMs", "pension": "Pension refund", "status": "Change visa status", "extend": "Visa extension", "residence": "Residence card (ARC)", "insurance": "Health insurance", "idcheck": "ID check (PASS)", "bank": "Bank account", "transitpass": "Transit pass", "jeju": "Jeju transport", "dmz": "DMZ tour", "krpass": "KR Pass", "busan": "Busan trip", "power": "Power plugs", "gimpo": "Gimpo Airport"},
           "prof": {"visitor": "No Korean number", "krsim": "Korean SIM (010)", "arc": "Resident (ARC)"},
           "show": "Show staff", "show_driver": "Show driver", "close": "Close", "guide": "Full guide",
           "tap": "Tap any row to see how", "before": "Before you fly", "details": "Sources and notes", "setup_q": "Your setup"},
    "ja": {"tasks": {"data": "電話・データ", "airport": "空港から市内", "maps": "地図", "taxi": "タクシー", "transit": "地下鉄・バス", "ktx": "KTX", "food-booking": "飲食店の予約", "delivery": "デリバリー", "translate": "翻訳", "shopping": "買い物と免税", "luggage": "荷物の預け", "health": "病気・けが", "entry": "入国ルール", "cash": "現金・ATM", "pension": "年金の返還", "status": "在留資格変更", "extend": "在留延長", "residence": "外国人登録証", "insurance": "健康保険", "idcheck": "本人認証", "bank": "銀行口座", "transitpass": "交通パス", "jeju": "済州の移動", "dmz": "DMZツアー", "krpass": "KRパス", "busan": "釜山旅行", "power": "電源プラグ", "gimpo": "金浦空港"},
           "prof": {"visitor": "韓国の番号なし", "krsim": "韓国SIM(010)", "arc": "在住(登録証あり)"},
           "show": "スタッフに見せる", "show_driver": "運転手に見せる", "close": "閉じる", "guide": "詳しいガイド",
           "tap": "項目をタップすると方法が出ます", "before": "出発前", "details": "出典とメモ", "setup_q": "あなたの状況"},
    "zh-tw": {"tasks": {"data": "電話與上網", "airport": "機場到市區", "maps": "地圖", "taxi": "計程車", "transit": "地鐵與公車", "ktx": "KTX火車", "food-booking": "餐廳訂位", "delivery": "叫外送", "translate": "翻譯", "shopping": "購物與退稅", "luggage": "寄放行李", "health": "生病或受傷", "entry": "入境規定", "cash": "現金與ATM", "pension": "年金返還", "status": "變更居留資格", "extend": "延長居留", "residence": "外國人登錄證", "insurance": "健康保險", "idcheck": "身分認證", "bank": "銀行帳戶", "transitpass": "交通票券", "jeju": "濟州交通", "dmz": "DMZ導覽", "krpass": "KR Pass", "busan": "釜山之旅", "power": "插頭與電壓", "gimpo": "金浦機場"},
              "prof": {"visitor": "沒有韓國號碼", "krsim": "韓國SIM(010)", "arc": "居民(有登錄證)"},
              "show": "給店員看", "show_driver": "給司機看", "close": "關閉", "guide": "完整指南",
              "tap": "點一下就能看做法", "before": "出發前", "details": "資料來源與備註", "setup_q": "你的狀況"},
}

# Simple 24px line icons (stroke uses currentColor).
ICONS = {
    # 28차: My trip rows and Find nearby
    "home": '<path d="M4 11l8-7 8 7"/><path d="M6 10v10h12V10"/><path d="M10 20v-5h4v5"/>',
    "cal": '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M9 3v4M15 3v4"/>',
    "pack": '<path d="M12 4v11M7.5 10.5L12 15l4.5-4.5"/><path d="M5 19h14"/>',
    "gear": '<circle cx="12" cy="12" r="3"/><path d="M12 3v3M12 18v3M3 12h3M18 12h3M5.6 5.6l2.1 2.1M16.3 16.3l2.1 2.1M5.6 18.4l2.1-2.1M16.3 7.7l2.1-2.1"/>',
    "pill": '<rect x="2.5" y="8.5" width="19" height="7" rx="3.5" transform="rotate(-40 12 12)"/><path d="M9.4 8.9l5.2 6.2"/>',
    "er": '<rect x="4" y="4" width="16" height="16" rx="3"/><path d="M12 8v8M8 12h8"/>',
    "police": '<path d="M12 3l7 3v5c0 4.5-3 8-7 10-4-2-7-5.5-7-10V6z"/><path d="M9.5 12l2 2 3.5-4"/>',
    "store": '<path d="M4 9l1.5-5h13L20 9"/><path d="M4 9h16v1.5a2.7 2.7 0 0 1-5.3 0 2.7 2.7 0 0 1-5.4 0 2.7 2.7 0 0 1-5.3 0z"/><path d="M5.5 13v7h13v-7"/>',
    "wc": '<circle cx="7.5" cy="5" r="1.6"/><circle cx="16.5" cy="5" r="1.6"/><path d="M5.5 9h4v6H8.5v5h-2v-5h-1zM16.5 9l3 7h-2v4h-2v-4h-2z"/>',
    "data": '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M10.5 18.5h3"/>',
    "maps": '<path d="M12 21s-6.5-6.2-6.5-11a6.5 6.5 0 0 1 13 0c0 4.8-6.5 11-6.5 11z"/><circle cx="12" cy="10" r="2.3"/>',
    "taxi": '<path d="M4 16v-3.5L6 8h12l2 4.5V16"/><path d="M3.5 16h17v2.5h-17z"/><circle cx="7.5" cy="18.5" r="1.4"/><circle cx="16.5" cy="18.5" r="1.4"/><path d="M10 5.5h4"/>',
    "transit": '<rect x="5" y="3" width="14" height="14" rx="3"/><path d="M5 11h14"/><circle cx="8.5" cy="14" r="1"/><circle cx="15.5" cy="14" r="1"/><path d="M8 20l2-3M16 20l-2-3"/>',
    "ktx": '<path d="M5 15V9a5 5 0 0 1 5-5h4a5 5 0 0 1 5 5v6a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2z"/><path d="M5 11h14"/><path d="M8 21l2-4M16 21l-2-4"/>',
    "food-booking": '<path d="M7 3v8a2 2 0 0 0 2 2v8M11 3v6M7 3v6"/><path d="M17 21V3c-2 1.5-3 4-3 7v3h3"/>',
    "delivery": '<path d="M4 7h12v10H4z"/><path d="M16 10h3l2 3v4h-5"/><circle cx="7.5" cy="18" r="1.6"/><circle cx="17.5" cy="18" r="1.6"/>',
    "airport": '<path d="M2.5 19h19"/><path d="M3 13.5l3.5 1 3-1.5-5-6 2-.8 7.5 4.6 4.6-2.3a1.8 1.8 0 0 1 1.6 3.2L8 18"/>',
    "shopping": '<path d="M5 8h14l-1.2 11.2a2 2 0 0 1-2 1.8H8.2a2 2 0 0 1-2-1.8z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
    "luggage": '<rect x="6" y="7" width="12" height="13" rx="2"/><path d="M9 7V4h6v3M9 11v6M15 11v6"/>',
    "health": '<path d="M12 21s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 11c0 5.6-7 10-7 10z"/><path d="M12 10v5M9.5 12.5h5"/>',
    "entry": '<rect x="6" y="3" width="12" height="18" rx="2"/><circle cx="12" cy="10" r="3"/><path d="M9 16h6"/>',
    "status": '<path d="M4 8h13l-3-3M20 16H7l3 3"/>',
    "pension": '<circle cx="12" cy="12" r="8"/><path d="M12 8v8M9 11l3-3 3 3"/>',
    "extend": '<rect x="3" y="5" width="18" height="16" rx="2"/><path d="M3 10h18M8 3v4M16 3v4M12 13v5M9.5 15.5h5"/>',
    "residence": '<rect x="3" y="5" width="18" height="14" rx="2"/><circle cx="9" cy="11" r="2"/><path d="M6 16c1-1.5 5-1.5 6 0M14 10h4M14 13h4"/>',
    "insurance": '<path d="M12 3l8 3v6c0 5-3.5 8-8 9-4.5-1-8-4-8-9V6z"/><path d="M12 9v6M9 12h6"/>',
    "idcheck": '<rect x="6" y="2" width="12" height="20" rx="2"/><path d="M9 12l2 2 4-4"/>',
    "bank": '<path d="M3 10l9-6 9 6"/><path d="M5 10v8M9.5 10v8M14.5 10v8M19 10v8"/><path d="M3 20h18"/>',
    "cash": '<rect x="3" y="6" width="18" height="12" rx="2"/><circle cx="12" cy="12" r="2.5"/><path d="M6 9v.01M18 15v.01"/>',
    "power": '<path d="M9 3v5M15 3v5M7 8h10v3a5 5 0 0 1-10 0z"/><path d="M12 16v5"/>',
    "gimpo": '<path d="M3 15l18-6-3 6H8l-3 3H3z"/><path d="M4 21h16"/>',
    "busan": '<path d="M3 17c3-3 6 3 9 0s6 3 9 0"/><path d="M3 12c3-3 6 3 9 0s6 3 9 0"/><path d="M12 3v6"/>',
    "krpass": '<rect x="4" y="3" width="16" height="14" rx="3"/><path d="M4 11h16M8 21l2-4M16 21l-2-4"/>',
    "dmz": '<path d="M3 20h18"/><path d="M5 20V9l7-5 7 5v11"/><path d="M9 20v-6h6v6"/>',
    "jeju": '<path d="M5 16l1.5-5h11L19 16"/><rect x="3" y="16" width="18" height="4" rx="1.5"/><circle cx="7.5" cy="18" r=".6"/><circle cx="16.5" cy="18" r=".6"/>',
    "transitpass": '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 10h18M7 15h4"/>',
    "translate": '<path d="M3 5h9M7.5 3v2M5 5c.8 3 2.8 5.3 6 6.5M10 5c-.8 3-2.8 5.3-6 6.5"/><path d="M13 21l4-9 4 9M14.5 18h5"/>',
}

# Toss-style flow: one question at a time, friendly verdict words, search, progress.
UX = {
    "en": {
        "q1": "First, do you have a Korean phone number?",
        "q1_opts": {"visitor": ["No, just my home number or a data eSIM", "Most visitors"], "krsim": ["Yes, a Korean prepaid SIM (010)", "Tourist SIM, no residence card"], "arc": ["Yes, in my own name", "I live here and have a residence card (ARC)"]},
        "q2": "Which phone do you use?", "back": "Back",
        "greet": "Here's Korea in Easy Mode, for your phone.",
        "setup_is": "Your setup", "change": "Change",
        "tone": {"ok": "Good to go", "warn": "One extra step", "mixed": "Reports differ", "bad": "Blocked"},
        "search": "Search: taxi, subway, Wi-Fi", "nores": "Nothing matched. Try another word.",
        "ready": "{d} of {n} done before you fly",
        "suggest": "This page is also in {l}.", "switch": "Switch", "dismiss": "No thanks",
        "install": "Add EasyModeKorea to your home screen. It opens even without data.", "install_btn": "Install",
        "offline": "You're offline. Everything here still works.",
    },
    "ja": {
        "q1": "まず、韓国の電話番号はありますか?",
        "q1_opts": {"visitor": ["ない(自国の番号かデータeSIMだけ)", "ほとんどの旅行者"], "krsim": ["ある(韓国のプリペイドSIM・010)", "旅行者用SIM、登録証なし"], "arc": ["ある(自分名義)", "韓国在住で外国人登録証がある"]},
        "q2": "使っているスマホは?", "back": "戻る",
        "greet": "あなたのスマホ向け、韓国イージーモードです。",
        "setup_is": "あなたの状況", "change": "変更",
        "tone": {"ok": "そのまま使える", "warn": "ひと手間あり", "mixed": "情報が割れている", "bad": "使えない"},
        "search": "検索: タクシー、地下鉄、Wi-Fi", "nores": "見つかりませんでした。別の言葉で試してください。",
        "ready": "出発前の準備 {d}/{n} 完了",
        "suggest": "このページは{l}でも読めます。", "switch": "切り替える", "dismiss": "このままでいい",
        "install": "EasyModeKoreaをホーム画面に追加。データがなくても開けます。", "install_btn": "追加",
        "offline": "オフラインです。このページの内容はそのまま使えます。",
    },
    "zh-tw": {
        "q1": "首先,你有韓國電話號碼嗎?",
        "q1_opts": {"visitor": ["沒有,只有本國號碼或上網eSIM", "大多數旅客"], "krsim": ["有,韓國預付卡(010)", "旅客SIM卡,沒有登錄證"], "arc": ["有,是我名下的", "我住在韓國,有外國人登錄證"]},
        "q2": "你用哪種手機?", "back": "返回",
        "greet": "這是為你的手機準備的韓國簡單模式。",
        "setup_is": "你的狀況", "change": "更改",
        "tone": {"ok": "直接能用", "warn": "多一個步驟", "mixed": "說法不一", "bad": "無法使用"},
        "search": "搜尋:計程車、地鐵、Wi-Fi", "nores": "找不到。換個詞試試。",
        "ready": "出發前準備完成 {d}/{n}",
        "suggest": "這個頁面也有{l}版。", "switch": "切換", "dismiss": "不用了",
        "install": "把EasyModeKorea加到主畫面,沒有網路也能開。", "install_btn": "加入",
        "offline": "目前離線。這頁的內容照樣能用。",
    },
}

# Search words per task (all languages share one list; matching is case-insensitive substring).
KEYWORDS = {
    "data": "esim sim phone number 010 data wifi wi-fi internet roaming 電話 データ 番号 上網 電話號碼 網路 와이파이",
    "maps": "map maps google naver directions navigation route 地図 グーグル 地圖 導航 路線",
    "taxi": "taxi cab uber kakao k.ride tada taba ride タクシー 計程車 叫車",
    "transit": "subway metro bus tmoney t-money transit card top up recharge 地下鉄 バス 交通カード 地鐵 公車 交通卡 儲值",
    "ktx": "ktx train korail srt rail busan station 鉄道 電車 列車 火車 高鐵 釜山",
    "food-booking": "restaurant reservation booking waitlist catchtable naver queue レストラン 予約 順番待ち 餐廳 訂位 候位",
    "delivery": "delivery food baemin coupang eats shuttle order chicken デリバリー 出前 外送 外賣",
    "airport": "airport incheon icn gimpo arex train bus limousine seoul station arrival 空港 仁川 リムジン 機場 仁川 巴士 機場巴士",
    "shopping": "shopping tax free tax refund vat olive young oliveyoung daiso musinsa cosmetics beauty souvenir 買い物 免税 オリーブヤング ダイソー 購物 退稅 免稅 美妝 大創",
    "luggage": "luggage bag suitcase locker storage delivery t-locker t-luggage 荷物 ロッカー コインロッカー 行李 寄放 置物櫃",
    "health": "sick hospital pharmacy doctor medicine er emergency ambulance 119 1339 fever 病院 薬局 薬 救急 醫院 藥局 藥 急診 發燒",
    "entry": "k-eta keta visa entry arrival card e-arrival immigration passport customs 入国 ビザ 到着カード 入境 簽證 入境卡",
    "status": "change visa status of stay switch d-2 d-10 e-7 job hikorea 체류자격 변경 在留資格 変更 居留資格 變更 換簽證",
    "pension": "national pension refund lump sum leaving korea going home nps e-9 h-2 airport 국민연금 반환일시금 年金 返還一時金 返還一次金",
    "extend": "visa extension extend stay sojourn period hikorea 체류기간 연장 expire 4 months overstay 在留期間 延長 居留 延期 簽證延長",
    "residence": "residence card arc alien registration 외국인등록 immigration office hikorea 90 days address change visa register 外国人登録 外國人登錄 居留證 登錄證",
    "insurance": "health insurance nhis national premium 건강보험 foreigner student d-2 6 months bill hospital cover 健康保険 保険料 健康保險 健保 保費",
    "idcheck": "identity verification 본인인증 pass app phone number in my name arc sms code korean number sign up verify 本人認証 身分認證 實名認證 開通 門號",
    "bank": "bank account open arc residence card limited account toss kakaobank kbank k bank salary 口座 銀行 開設 帳戶 開戶",
    "cash": "cash money atm withdraw foreign card debit credit exchange won currency global atm 現金 ATM 両替 提款 換錢",
    "power": "power plug adapter voltage 220v outlet charger socket converter type c type f",
    "gimpo": "gimpo gmp airport seoul arex line 9 express line 5 domestic jeju haneda songshan 金浦 空港 9号線 機場 金浦機場",
    "busan": "busan seoul to busan ktx k-tour pass tourist pass haeundae gamcheon attractions discount 釜山 ソウルから釜山 K-Tour Pass 觀光 釜山 首爾到釜山",
    "krpass": "kr pass korail pass rail pass ktx unlimited foreigners train pass worth it 鉄道パス KRパス 鐵路通票 KR Pass",
    "dmz": "dmz jsa panmunjom tour booking passport imjingak third tunnel north korea border tour DMZ 板門店 ツアー 予約 パスポート 板門店 導覽 預約 護照",
    "jeju": "jeju island car rental international driving permit idp bus taxi getting around airport 済州 レンタカー 国際免許 濟州 租車 國際駕照",
    "transitpass": "climate card seoul tourist pass unlimited subway bus pass k-pass t-money discover seoul pass 1 day pass クライメートカード 交通パス 氣候同行卡 交通卡 一日券",
    "translate": "translate translation papago menu sign korean language 翻訳 メニュー 翻譯 菜單",
}

for _l, _t in {"en": "About this guide", "ja": "このガイドについて", "zh-tw": "關於這份指南"}.items():
    X[_l]["about"] = _t

for _l, _t in {"en": ("We'll show which Korean apps work for you.", "Clear"), "ja": ("あなたに使える韓国アプリを表示します。", "クリア"), "zh-tw": ("我們會告訴你哪些韓國App能用。", "清除")}.items():
    UX[_l]["why"], UX[_l]["clear"] = _t

# One plan, in time order, filtered to the reader's setup. Replaces the old
# "before you fly" checklist and "first 24 hours" timeline, which overlapped.
# p: profiles it applies to (default: all); d: devices (default: all).
V, K, A = "visitor", "krsim", "arc"
PLAN = {
    "en": {
        "title": "Your trip plan", "title_arc": "Your setup list",
        "stages": {"before": "Before you fly", "land": "When you land", "city": "Into the city", "eve": "First evening", "setup": "Set up once"},
        "items": [
            {"st": "before", "p": [V, K], "t": "Submit the e-Arrival Card (from 3 days before landing), check K-ETA", "href": "korea-entry-by-passport.html"},
            {"st": "before", "p": [V], "t": "Buy a Korea eSIM (with a 010 number for SMS codes)"},
            {"st": "before", "p": [K], "t": "Korean SIM active, 010 number noted"},
            {"st": "before", "p": [V, K], "t": "Install Naver Map and Papago (Korean offline pack)"},
            {"st": "before", "p": [V, K], "t": "Install k.ride or Uber"},
            {"st": "before", "p": [V, K], "t": "Install CatchTable Global, sign up by email"},
            {"st": "before", "p": [V, K], "d": ["ios"], "t": "Mobile T-money: test a top-up with your card"},
            {"st": "before", "p": [V, K], "t": "Train? Book KTX on KORAIL's English site (2 months ahead)"},
            {"st": "land", "p": [V, K], "t": "Mobile data on before you leave the plane"},
            {"st": "land", "p": [V, K], "d": ["android"], "t": "Buy T-money at an airport convenience store, top up in cash"},
            {"st": "land", "p": [V, K], "d": ["ios"], "t": "Card refused in Mobile T-money? Buy a T-money card"},
            {"st": "city", "p": [V, K], "t": "To the city: AREX, airport bus, or k.ride / Uber"},
            {"st": "city", "p": [V, K], "t": "Show the driver your address card"},
            {"st": "eve", "p": [V, K], "t": "Verify Naver with your passport (restaurant bookings)"},
            {"st": "eve", "p": [V, K], "t": "Install Baemin for delivery, set it to English"},
            {"st": "setup", "p": [A], "t": "Set up PASS verification with your carrier"},
            {"st": "setup", "p": [A], "t": "Install Naver Map, Kakao T and Papago"},
            {"st": "setup", "p": [A], "t": "T-money on your phone, or a transit-enabled Korean card"},
            {"st": "setup", "p": [A], "t": "Install Baemin or Coupang Eats"},
            {"st": "setup", "p": [A], "t": "Book KTX on KORAIL+ or the English site"},
        ],
    },
    "ja": {
        "title": "あなたの旅の準備", "title_arc": "最初にやる設定",
        "stages": {"before": "出発前", "land": "到着したら", "city": "市内へ", "eve": "最初の夜", "setup": "最初に一度"},
        "items": [
            {"st": "before", "p": [V, K], "t": "e-Arrival Cardを提出(到着3日前から)・K-ETAを確認", "href": "korea-entry-by-passport.html"},
            {"st": "before", "p": [V], "t": "韓国eSIMを買う(SMS認証なら010番号付き)"},
            {"st": "before", "p": [K], "t": "韓国SIMの開通と010番号を確認"},
            {"st": "before", "p": [V, K], "t": "Naver MapとPapagoを入れる(韓国語オフラインパック)"},
            {"st": "before", "p": [V, K], "t": "k.rideかUberを入れる"},
            {"st": "before", "p": [V, K], "t": "CatchTable Globalを入れてメール登録"},
            {"st": "before", "p": [V, K], "d": ["ios"], "t": "モバイルT-money:カードでチャージを試す"},
            {"st": "before", "p": [V, K], "t": "列車:KORAIL英語サイトでKTX予約(2か月前から)"},
            {"st": "land", "p": [V, K], "t": "降りる前にモバイルデータをオン"},
            {"st": "land", "p": [V, K], "d": ["android"], "t": "空港のコンビニでT-moneyを買い、現金でチャージ"},
            {"st": "land", "p": [V, K], "d": ["ios"], "t": "モバイルT-moneyでカード不可ならT-moneyカードを買う"},
            {"st": "city", "p": [V, K], "t": "市内へ:AREX、空港バス、k.ride・Uber"},
            {"st": "city", "p": [V, K], "t": "運転手に住所カードを見せる"},
            {"st": "eve", "p": [V, K], "t": "パスポートでNaver認証(店の予約用)"},
            {"st": "eve", "p": [V, K], "t": "Baeminを入れて日本語か英語に"},
            {"st": "setup", "p": [A], "t": "通信会社でPASS認証を設定"},
            {"st": "setup", "p": [A], "t": "Naver Map、Kakao T、Papagoを入れる"},
            {"st": "setup", "p": [A], "t": "スマホにT-money、または交通機能付き韓国カード"},
            {"st": "setup", "p": [A], "t": "配達の民族かCoupang Eatsを入れる"},
            {"st": "setup", "p": [A], "t": "KTXはKORAIL+か英語サイトで予約"},
        ],
    },
    "zh-tw": {
        "title": "你的旅程準備", "title_arc": "第一次要做的設定",
        "stages": {"before": "出發前", "land": "落地時", "city": "進市區", "eve": "第一個晚上", "setup": "一次設定好"},
        "items": [
            {"st": "before", "p": [V, K], "t": "填e-Arrival Card(入境前3天起)·確認K-ETA", "href": "korea-entry-by-passport.html"},
            {"st": "before", "p": [V], "t": "買韓國eSIM(要收簡訊選010號碼)"},
            {"st": "before", "p": [K], "t": "韓國SIM已開通,記下010號碼"},
            {"st": "before", "p": [V, K], "t": "安裝Naver Map和Papago(下載韓語離線包)"},
            {"st": "before", "p": [V, K], "t": "安裝k.ride或Uber"},
            {"st": "before", "p": [V, K], "t": "安裝CatchTable Global,用電子郵件註冊"},
            {"st": "before", "p": [V, K], "d": ["ios"], "t": "行動T-money:用你的卡試儲值"},
            {"st": "before", "p": [V, K], "t": "搭火車:在KORAIL英文網站訂KTX(兩個月前開賣)"},
            {"st": "land", "p": [V, K], "t": "下飛機前打開行動數據"},
            {"st": "land", "p": [V, K], "d": ["android"], "t": "機場便利商店買T-money,用現金儲值"},
            {"st": "land", "p": [V, K], "d": ["ios"], "t": "行動T-money刷不過卡,就買實體T-money卡"},
            {"st": "city", "p": [V, K], "t": "進市區:AREX、機場巴士或k.ride、Uber"},
            {"st": "city", "p": [V, K], "t": "把地址卡給司機看"},
            {"st": "eve", "p": [V, K], "t": "用護照驗證Naver(訂餐廳用)"},
            {"st": "eve", "p": [V, K], "t": "安裝Baemin叫外送,設成中文"},
            {"st": "setup", "p": [A], "t": "向電信公司設定PASS驗證"},
            {"st": "setup", "p": [A], "t": "安裝Naver Map、Kakao T和Papago"},
            {"st": "setup", "p": [A], "t": "手機加T-money,或用有交通功能的韓國卡"},
            {"st": "setup", "p": [A], "t": "安裝外送民族或Coupang Eats"},
            {"st": "setup", "p": [A], "t": "KTX用KORAIL+ App或英文網站訂"},
        ],
    },
}

# The question people actually type, per task. Shown as the topic page's
# first heading and sent as FAQPage data so search and AI answers can quote it.
QUESTION = {
    "en": {"data": "Do I need a Korean phone number in Korea?", "airport": "How do I get from Incheon Airport to Seoul?", "maps": "Does Google Maps work in Korea?", "taxi": "Can I call a taxi in Korea without a Korean number?",
           "transit": "Can I top up T-money with a foreign card?", "ktx": "How do I book a KTX train as a foreigner?", "food-booking": "Can I book restaurants in Korea without a Korean number?",
           "delivery": "Can I order food delivery in Korea as a tourist?", "translate": "What is the best translation app for Korea?", "shopping": "How do I get a tax refund when shopping in Korea?", "luggage": "Where can I store luggage in Seoul?", "health": "What do I do if I get sick in Korea?", "entry": "Do I need K-ETA to visit Korea?", "cash": "Can I withdraw cash in Korea with a foreign card?", "pension": "Can I get my Korean pension back when I leave?", "status": "How do I change my visa status in Korea?", "extend": "How do I extend my stay in Korea?", "residence": "How do I get a residence card (ARC) in Korea?", "insurance": "Do foreigners have to join Korea's national health insurance?", "idcheck": "Can a foreigner pass Korean identity verification (본인인증)?", "bank": "Can a foreigner open a bank account in Korea?", "transitpass": "Is the Seoul Climate Card tourist pass worth buying?", "jeju": "How do I get around Jeju as a tourist?", "dmz": "How do I book a DMZ or JSA tour in Korea?", "krpass": "Is the KR Pass (Korail pass) worth it?", "busan": "How do I get from Seoul to Busan, and what is the K-Tour Pass?", "power": "Do I need a plug adapter in Korea?", "gimpo": "How do I get from Gimpo Airport to Seoul?"},
    "ja": {"data": "韓国で韓国の電話番号は必要?", "airport": "仁川空港からソウル市内への行き方は?", "maps": "韓国でGoogleマップは使える?", "taxi": "韓国の番号なしでタクシーを呼べる?",
           "transit": "T-moneyに海外カードでチャージできる?", "ktx": "外国人がKTXを予約するには?", "food-booking": "韓国の番号なしでレストランを予約できる?",
           "delivery": "旅行者でも韓国でデリバリーを頼める?", "translate": "韓国旅行におすすめの翻訳アプリは?", "shopping": "韓国で買い物の免税(タックスリファンド)を受けるには?", "luggage": "ソウルで荷物を預けられる場所は?", "health": "韓国旅行中に体調を崩したらどうする?", "entry": "韓国旅行にK-ETAは必要?", "cash": "韓国で外国のカードで現金を下ろせる?", "pension": "帰国時に韓国の年金は戻ってくる?", "status": "韓国で在留資格を変更するには?", "extend": "韓国の在留期間を延長するには?", "residence": "韓国で外国人登録証(ARC)を作るには?", "insurance": "外国人も韓国の国民健康保険に入る必要がある?", "idcheck": "外国人は韓国の本人認証(본인인증)を通せる?", "bank": "外国人が韓国で銀行口座を作れる?", "transitpass": "ソウルの気候同行カード(観光客向け)は買う価値がある?", "jeju": "済州島はどうやって回る?", "dmz": "韓国のDMZやJSAツアーはどう予約する?", "krpass": "KRパス(KORAILパス)は買う価値がある?", "busan": "ソウルから釜山への行き方と、K-Tour Passとは?", "power": "韓国旅行で変換プラグは必要?", "gimpo": "金浦空港からソウル市内へはどう行く?"},
    "zh-tw": {"data": "在韓國需要韓國電話號碼嗎?", "airport": "仁川機場怎麼到首爾市區?", "maps": "Google地圖在韓國能用嗎?", "taxi": "沒有韓國號碼能在韓國叫計程車嗎?",
              "transit": "T-money可以用國外信用卡儲值嗎?", "ktx": "外國人怎麼訂KTX?", "food-booking": "沒有韓國號碼能在韓國訂餐廳嗎?",
              "delivery": "觀光客能在韓國叫外送嗎?", "translate": "去韓國用哪個翻譯App最好?", "shopping": "在韓國購物怎麼退稅?", "luggage": "在首爾哪裡可以寄放行李?", "health": "在韓國生病了怎麼辦?", "entry": "去韓國需要申請K-ETA嗎?", "cash": "在韓國能用外國卡領現金嗎?", "pension": "離開韓國時能領回年金嗎?", "status": "在韓國怎麼變更居留資格?", "extend": "怎麼延長在韓國的居留期間?", "residence": "在韓國怎麼辦外國人登錄證(ARC)?", "insurance": "外國人也要加入韓國的國民健康保險嗎?", "idcheck": "外國人能通過韓國的身分認證(본인인증)嗎?", "bank": "外國人能在韓國開銀行帳戶嗎?", "transitpass": "首爾氣候同行卡觀光客票券值得買嗎?", "jeju": "在濟州島怎麼玩比較方便?", "dmz": "怎麼預約韓國的DMZ或JSA導覽?", "krpass": "KR Pass(Korail通票)值得買嗎?", "busan": "從首爾怎麼去釜山?K-Tour Pass是什麼?", "power": "去韓國需要轉接頭嗎?", "gimpo": "從金浦機場怎麼到首爾市區?"},
}


# Help: emergency numbers and survival phrases. Numbers checked against Korea
# Tourism Organization and city sites (1330 is 24h in EN/JA/ZH).
HELP = {
    "en": {"btn": "Help", "title": "Help", "calls": "Call", "phrases": "Show someone",
           "nums": [["112", "Police"], ["119", "Fire, ambulance, medical advice and nearest open ER, 24h"], ["1330", "Travel helpline, 24h in English. From a foreign SIM: +82-2-1330"], ["1339", "Disease-control hotline (KDCA), for infectious diseases"]]},
    "ja": {"btn": "ヘルプ", "title": "ヘルプ", "calls": "電話する", "phrases": "見せて伝える",
           "nums": [["112", "警察"], ["119", "消防・救急・医療相談と救急外来の案内(24時間)"], ["1330", "観光案内ダイヤル(日本語24時間)。海外のSIMからは +82-2-1330"], ["1339", "疾病管理庁の相談窓口(感染症)"]]},
    "zh-tw": {"btn": "求助", "title": "求助", "calls": "打電話", "phrases": "給對方看",
              "nums": [["112", "警察"], ["119", "消防、救護車、醫療諮詢與急診室資訊(24小時)"], ["1330", "觀光諮詢熱線(中文24小時)。用國外SIM請撥 +82-2-1330"], ["1339", "疾病管理廳諮詢專線(傳染病)"]]},
}
HELP_PHRASES = [
    ["도와주세요.", {"en": "Please help me.", "ja": "助けてください。", "zh-tw": "請幫幫我。"}],
    ["병원에 가야 해요.", {"en": "I need to go to a hospital.", "ja": "病院に行かなければなりません。", "zh-tw": "我需要去醫院。"}],
    ["가까운 약국이 어디예요?", {"en": "Where is the nearest pharmacy?", "ja": "近くの薬局はどこですか?", "zh-tw": "最近的藥局在哪裡?"}],
    ["화장실이 어디예요?", {"en": "Where is the restroom?", "ja": "トイレはどこですか?", "zh-tw": "洗手間在哪裡?"}],
    ["견과류 알레르기가 있어요.", {"en": "I'm allergic to nuts.", "ja": "ナッツアレルギーがあります。", "zh-tw": "我對堅果過敏。"}],
    ["매운 음식을 못 먹어요.", {"en": "I can't eat spicy food.", "ja": "辛い料理が食べられません。", "zh-tw": "我不能吃辣。"}],
    ["길을 잃었어요.", {"en": "I'm lost.", "ja": "道に迷いました。", "zh-tw": "我迷路了。"}],
]

# Feedback. FORM is a Google Form (owned by edandco.biz) once it exists:
# {"action": "https://docs.google.com/forms/d/e/<id>/formResponse", "msg": "entry.N", "email": "entry.N", "ctx": "entry.N"}
# Until then, sending opens a prefilled email to the business address.
FEEDBACK_FORM = {"action": "https://docs.google.com/forms/d/e/1FAIpQLSfCghsXyPnhlsgILMa_OWagIrsNzKf6kWCPqErBNAXVXlhNkA/formResponse", "msg": "entry.1067526763", "email": "entry.203830250", "ctx": "entry.1755038916"}
FEEDBACK_TO = "edandco.biz@gmail.com"
FEEDBACK = {
    "en": {"open": "Send feedback", "title": "Tell us anything", "lead": "Something wrong, missing, or confusing? Ideas for us? We read every message.",
           "msg": "Your message", "ph": "What worked, what didn't, what should we add?", "email": "Email (optional, only if you'd like a reply)",
           "send": "Send", "thanks": "Thank you! We read every message.", "fail": "Tell us what happened"},
    "ja": {"open": "ご意見を送る", "title": "なんでも教えてください", "lead": "間違い、足りない情報、わかりにくい所、アイデアなど。すべて読んでいます。",
           "msg": "メッセージ", "ph": "使えたこと、使えなかったこと、追加してほしいこと", "email": "メール(任意。返信が必要な場合のみ)",
           "send": "送信", "thanks": "ありがとうございます。すべて読んでいます。", "fail": "何があったか教えてください"},
    "zh-tw": {"open": "提供意見", "title": "什麼都可以告訴我們", "lead": "有錯誤、缺少的資訊、看不懂的地方或建議嗎?每則訊息我們都會看。",
              "msg": "你的訊息", "ph": "哪些能用、哪些不行、希望我們加什麼?", "email": "電子郵件(選填,需要回覆再填)",
              "send": "送出", "thanks": "謝謝!每則訊息我們都會看。", "fail": "告訴我們發生了什麼"},
}

for _l, _t in {"en": ("Copy address", "Copied"), "ja": ("住所をコピー", "コピーしました"), "zh-tw": ("複製地址", "已複製")}.items():
    UX[_l]["copy_addr"], UX[_l]["copied"] = _t

for _l, _t in {"en": "While you're here", "ja": "滞在中に", "zh-tw": "旅途中"}.items():
    UX[_l]["more"] = _t

# Home page title and description as they appear in search results: plain and specific.
for _l, (_t, _d) in {
    "en": ("Which Korean apps work for visitors (checked monthly)", "Taxi, subway, KTX, restaurant booking, delivery and tax refunds: see what works with a foreign phone number and card, based on your setup. Free, no sign-up."),
    "ja": ("旅行者が使える韓国アプリ早見表(毎月確認)", "タクシー、地下鉄、KTX、レストラン予約、デリバリー、免税。海外の電話番号とカードで使えるものを、あなたの状況別に確認できます。無料・登録不要。"),
    "zh-tw": ("旅客能用的韓國App一覽(每月確認)", "計程車、地鐵、KTX、餐廳訂位、外送、退稅:依你的狀況查看用國外號碼和信用卡能用哪些。免費、免註冊。"),
}.items():
    X[_l]["home_title"], X[_l]["home_desc"] = _t, _d

# "Didn't find it?" question box at the end of pages. Sent to the same Google Form as feedback (no API, no new account).
ASK = {
    "en": {"title": "Didn't find what you need?", "lead": "Ask your question. We answer by adding it to the guides, and by email if you leave one.",
           "ph": "e.g. Can I book a KTX seat with a card from my home country?", "email": "Email (optional, for a reply)", "send": "Send question", "thanks": "Thanks! Your question has been sent."},
    "ja": {"title": "知りたい情報が見つかりませんか?", "lead": "質問をどうぞ。ガイドに追記して回答します。メールを書いていただければ返信もします。",
           "ph": "例: 海外で発行したカードでKTXを予約できますか?", "email": "メール(任意。返信用)", "send": "質問を送る", "thanks": "ありがとうございます。質問を受け付けました。"},
    "zh-tw": {"title": "沒找到需要的資訊嗎?", "lead": "留下你的問題。我們會補充到指南中;若留下電子郵件,也會回信。",
              "ph": "例如:用國外發行的卡可以訂 KTX 嗎?", "email": "電子郵件(選填,用於回覆)", "send": "送出問題", "thanks": "謝謝!已收到你的問題。"},
    "zh-cn": {"title": "没找到需要的信息吗?", "lead": "留下你的问题。我们会补充到指南里;如果留下邮箱,也会回信。",
              "ph": "例如:用国外发行的卡可以订 KTX 吗?", "email": "邮箱(选填,用于回复)", "send": "发送问题", "thanks": "谢谢!已收到你的问题。"},
    "vi": {"title": "Không tìm thấy thông tin bạn cần?", "lead": "Hãy gửi câu hỏi. Chúng tôi sẽ bổ sung vào hướng dẫn, và trả lời qua email nếu bạn để lại.",
           "ph": "VD: Thẻ phát hành ở nước ngoài có đặt vé KTX được không?", "email": "Email (không bắt buộc, để nhận trả lời)", "send": "Gửi câu hỏi", "thanks": "Cảm ơn! Câu hỏi của bạn đã được gửi."},
}
