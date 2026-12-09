"""Entry rules by passport, and Korea's public holidays 2027 (33차: four-week test from the day they go live; stop dates in 확장안3).

Rules for this file:
- Every answer comes from the official K-ETA list, the K-ETA and e-Arrival Card FAQs and notices, or the official 2027 calendar,
  all read on CHK. Sources live in trouble.SRC, the one table for dated outside sources.
- A passport that is not on the official K-ETA list gets only "visa needed, ask the embassy". No guesses about other rules.
- The next change is 31 Dec 2027 (the K-ETA exemption ends or is extended again). Compare KETA with the official list once a month.
- The answer logic exists once, in answer(). The picker ships its results as data; the page script only looks them up.
- zh-cn is written by hand. Nothing typed or picked here leaves the phone.
"""
import datetime
import json
import os

import app_shell as A
import trouble as TR
from trouble import t5

CHK = TR.C12
SLUG = "korea-entry-by-passport"
HOL_SLUG = "korea-public-holidays-2027"
js_json = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")

# Official K-ETA list (k-eta.go.kr "Eligible Countries / Applicants", read CHK): passport -> how long you can stay without a visa.
# GBX = the five other British nationality types (BOTC, BNO, BOC, BPP, BS), 30 days each on the list.
KETA = dict(x.split(":") for x in """AL:30d AD:30d AG:90d AR:90d AU:90d AT:90d BS:90d BH:30d BB:90d BE:3m BA:30d BW:90d BR:90d BN:30d BG:90d CA:6m CL:90d
HK:90d MO:90d CO:90d DM:90d CR:90d HR:90d CY:30d CZ:90d DK:90d DO:90d EC:90d SV:90d EE:90d SZ:30d FJ:30d FI:90d FR:90d DE:90d GR:3m GD:90d
GT:90d GY:30d HT:90d VA:30d HN:30d HU:90d IS:90d IE:90d IL:90d IT:90d JM:90d JP:90d KZ:kz KI:30d KW:90d LV:90d LS:60d LI:3m LT:90d LU:3m
MY:3m MT:90d MH:30d MU:30d MX:3m FM:30d MC:30d ME:30d MA:90d NR:30d NL:3m NC:30d NZ:3m NI:90d NO:90d OM:30d PW:30d PA:90d PY:30d PE:90d
PL:90d PT:pt QA:90d RS:90d RO:90d RU:ru WS:30d SM:30d SA:30d SC:30d SG:90d SK:90d SI:90d SB:30d ZA:30d ES:90d KN:90d LC:90d VC:90d SR:3m
SE:90d CH:3m TW:90d TH:90d TO:30d TT:90d TN:30d TR:90d TV:30d AE:90d GB:90d GBX:30d US:90d UY:90d VE:90d""".split())
# The 22 countries and regions exempt from K-ETA until 31 Dec 2027 (K-ETA notice of 23 Nov 2026, VISITKOREA list of 24 Nov 2026).
EXEMPT = "AU AT BE CA DK FI FR DE HK IT JP MO NL NZ NO PL SG ES SE TW GB US".split()
# Every other passport in the picker (UN members, observers and a few places with their own passports). Not on KETA = visa needed.
ALL = sorted(set("""AF AL DZ AD AO AG AR AM AU AT AZ BS BH BD BB BY BE BZ BJ BT BO BA BW BR BN BG BF BI CV KH CM CA CF TD CL CN CO KM CG CD CR CI
HR CU CY CZ DK DJ DM DO EC EG SV GQ ER EE SZ ET FJ FI FR GA GM GE DE GH GR GD GT GN GW GY HT HN HU IS IN ID IR IQ IE IL IT JM JP JO KZ KE KI
KP KW KG LA LV LB LS LR LY LI LT LU MG MW MY MV ML MT MH MR MU MX FM MD MC MN ME MA MZ MM NA NR NP NL NZ NI NE NG MK NO OM PK PW PA PG PY
PE PH PL PT QA RO RU RW KN LC VC WS SM ST SA SN RS SC SL SG SK SI SB SO ZA SS ES LK SD SR SE CH SY TJ TZ TH TL TG TO TT TN TR TM TV UG UA
AE GB US UY UZ VU VE VN YE ZM ZW VA PS TW HK MO XK NC""".split()) | set(KETA) - {"GBX"})
assert len(KETA) == 112 and set(EXEMPT) <= set(KETA) and len(EXEMPT) == 22 and "KR" not in ALL

STAY = {
    "30d": t5("30 days", "30日", "30天", "30天", "30 ngày"),
    "60d": t5("60 days", "60日", "60天", "60天", "60 ngày"),
    "90d": t5("90 days", "90日", "90天", "90天", "90 ngày"),
    "3m": t5("3 months", "3か月", "3個月", "3个月", "3 tháng"),
    "6m": t5("6 months", "6か月", "6個月", "6个月", "6 tháng"),
    "kz": t5("30 days in a row, and no more than 60 days within 180 days", "連続30日、かつ180日間で合計60日", "連續30天,且180天內合計不超過60天", "连续30天,且180天内合计不超过60天", "30 ngày liên tục, và không quá 60 ngày trong 180 ngày"),
    "pt": t5("90 days in a row, and no more than 90 days within 180 days", "連続90日、かつ180日間で合計90日", "連續90天,且180天內合計不超過90天", "连续90天,且180天内合计不超过90天", "90 ngày liên tục, và không quá 90 ngày trong 180 ngày"),
    "ru": t5("60 days in a row, and no more than 90 days within 180 days", "連続60日、かつ180日間で合計90日", "連續60天,且180天內合計不超過90天", "连续60天,且180天内合计不超过90天", "60 ngày liên tục, và không quá 90 ngày trong 180 ngày"),
}

NAME = {  # only where a page prints a country's name without the browser's help
    "AU": t5("Australia", "オーストラリア", "澳洲", "澳大利亚", "Úc"), "AT": t5("Austria", "オーストリア", "奧地利", "奥地利", "Áo"),
    "BE": t5("Belgium", "ベルギー", "比利時", "比利时", "Bỉ"), "CA": t5("Canada", "カナダ", "加拿大", "加拿大", "Canada"),
    "DK": t5("Denmark", "デンマーク", "丹麥", "丹麦", "Đan Mạch"), "FI": t5("Finland", "フィンランド", "芬蘭", "芬兰", "Phần Lan"),
    "FR": t5("France", "フランス", "法國", "法国", "Pháp"), "DE": t5("Germany", "ドイツ", "德國", "德国", "Đức"),
    "HK": t5("Hong Kong", "香港", "香港", "香港", "Hồng Kông"), "IT": t5("Italy", "イタリア", "義大利", "意大利", "Ý"),
    "JP": t5("Japan", "日本", "日本", "日本", "Nhật Bản"), "MO": t5("Macao", "マカオ", "澳門", "澳门", "Ma Cao"),
    "NL": t5("Netherlands", "オランダ", "荷蘭", "荷兰", "Hà Lan"), "NZ": t5("New Zealand", "ニュージーランド", "紐西蘭", "新西兰", "New Zealand"),
    "NO": t5("Norway", "ノルウェー", "挪威", "挪威", "Na Uy"), "PL": t5("Poland", "ポーランド", "波蘭", "波兰", "Ba Lan"),
    "SG": t5("Singapore", "シンガポール", "新加坡", "新加坡", "Singapore"), "ES": t5("Spain", "スペイン", "西班牙", "西班牙", "Tây Ban Nha"),
    "SE": t5("Sweden", "スウェーデン", "瑞典", "瑞典", "Thụy Điển"), "TW": t5("Taiwan", "台湾", "台灣", "台湾", "Đài Loan"),
    "GB": t5("United Kingdom", "イギリス", "英國", "英国", "Anh"), "US": t5("United States", "アメリカ", "美國", "美国", "Hoa Kỳ"),
    "MY": t5("Malaysia", "マレーシア", "馬來西亞", "马来西亚", "Malaysia"), "PH": t5("Philippines", "フィリピン", "菲律賓", "菲律宾", "Philippines"),
    "IN": t5("India", "インド", "印度", "印度", "Ấn Độ"), "VN": t5("Vietnam", "ベトナム", "越南", "越南", "Việt Nam"),
    "CN": t5("China", "中国", "中國大陸", "中国", "Trung Quốc"),
    "TH": t5("Thailand", "タイ", "泰國", "泰国", "Thái Lan"), "ID": t5("Indonesia", "インドネシア", "印尼", "印度尼西亚", "Indonesia"),
    "RU": t5("Russia", "ロシア", "俄羅斯", "俄罗斯", "Nga"), "KZ": t5("Kazakhstan", "カザフスタン", "哈薩克", "哈萨克斯坦", "Kazakhstan"),
    "MX": t5("Mexico", "メキシコ", "墨西哥", "墨西哥", "Mexico"), "BR": t5("Brazil", "ブラジル", "巴西", "巴西", "Brazil"),
    "TR": t5("Turkey", "トルコ", "土耳其", "土耳其", "Thổ Nhĩ Kỳ"), "ZA": t5("South Africa", "南アフリカ", "南非", "南非", "Nam Phi"),
}
# Search pages: the passports people type into a search box (Google autocomplete, read 2026-12-01; HK-FR 2026-12-05; RU-ZA 2026-12-08, "korea visa for <people>" 8-10 suggestions each).
TOP = [("US", "us"), ("GB", "uk"), ("CA", "canada"), ("AU", "australia"), ("SG", "singapore"), ("MY", "malaysia"),
       ("PH", "philippines"), ("IN", "india"), ("VN", "vietnam"), ("CN", "china"), ("JP", "japan"), ("TW", "taiwan"),
       ("HK", "hong-kong"), ("TH", "thailand"), ("ID", "indonesia"), ("DE", "germany"), ("FR", "france"),
       ("RU", "russia"), ("KZ", "kazakhstan"), ("NZ", "new-zealand"), ("IT", "italy"), ("ES", "spain"), ("MX", "mexico"), ("BR", "brazil"),
       ("TR", "turkey"), ("ZA", "south-africa")]
page_of = lambda key: f"korea-entry-{key}-passport"

T = {
    "title": t5("Korea entry rules by passport (2027)", "パスポート別・韓国の入国ルール(2027年)", "依護照查韓國入境規定(2027)", "按护照查韩国入境规定(2027)", "Quy định nhập cảnh Hàn Quốc theo hộ chiếu (2027)"),
    "lede": t5("Pick your passport, age and trip to see if you need K-ETA, the arrival card or a visa, and how long you can stay.",
               "パスポート・年齢・旅の形を選ぶと、K-ETA・到着カード・ビザが要るか、どれだけいられるかが分かります。",
               "選護照、年齡和行程,就知道要不要K-ETA、入境卡或簽證,以及能待多久。",
               "选护照、年龄和行程,就知道要不要K-ETA、入境卡或签证,以及能待多久。",
               "Chọn hộ chiếu, độ tuổi và kiểu chuyến đi để biết bạn có cần K-ETA, tờ khai nhập cảnh hay thị thực, và được ở bao lâu."),
    "seo": t5("K-ETA exempt countries 2027: the 22 passports, and entry rules for yours", "K-ETA免除国2027年一覧(22か国)とパスポート別の入国ルール", "K-ETA免除國家2027(22國)與依護照查入境規定", "K-ETA豁免国家2027(22国)与按护照查入境规定", "Có cần K-ETA không? Quy định nhập cảnh Hàn Quốc 2027 theo hộ chiếu"),
    "desc": t5("Tap your passport: K-ETA, arrival card or visa, and how long you can stay, from the official K-ETA list read on 1 Dec 2026.",
               "パスポートを選ぶだけ。K-ETA・到着カード・ビザの要否と滞在できる期間を、2026年12月1日に読んだ公式K-ETAリストから。",
               "點選護照:要不要K-ETA、入境卡或簽證,能待多久,依2026年12月1日查閱的K-ETA官方名單。",
               "点选护照:要不要K-ETA、入境卡或签证,能待多久,依2026年12月1日查阅的K-ETA官方名单。",
               "Chọn hộ chiếu: cần K-ETA, tờ khai hay thị thực, và được ở bao lâu, theo danh sách K-ETA chính thức đọc ngày 1/12/2026."),
    "q_pass": t5("Your passport", "パスポートの国", "你的護照", "你的护照", "Hộ chiếu của bạn"),
    "choose": t5("Choose a country", "国を選ぶ", "選擇國家", "选择国家", "Chọn quốc gia"),
    "q_age": t5("Your age on the day you arrive", "入国日の年齢", "入境當天的年齡", "入境当天的年龄", "Tuổi của bạn vào ngày đến"),
    "u18": t5("17 or younger", "17歳以下", "17歲以下", "17岁以下", "17 tuổi trở xuống"),
    "mid": t5("18 to 64", "18〜64歳", "18到64歲", "18到64岁", "18 đến 64"),
    "o65": t5("65 or older", "65歳以上", "65歲以上", "65岁以上", "65 tuổi trở lên"),
    "q_trip": t5("Your trip", "旅の形", "你的行程", "你的行程", "Chuyến đi của bạn"),
    "visit": t5("Visiting Korea", "韓国に入国する", "入境韓國", "入境韩国", "Nhập cảnh Hàn Quốc"),
    "air": t5("Changing planes, staying inside the airport", "乗り継ぎだけ(空港の外に出ない)", "只轉機,不出機場", "只转机,不出机场", "Chỉ đổi máy bay, ở trong sân bay"),
    "out": t5("Changing planes, but going through immigration", "乗り継ぎだが入国審査を通る", "轉機,但要過入境審查", "转机,但要过入境检查", "Đổi máy bay nhưng phải qua cửa nhập cảnh"),
    "l_keta": t5("K-ETA", "K-ETA", "K-ETA", "K-ETA", "K-ETA"),
    "l_card": t5("Arrival card", "到着カード", "入境卡", "入境卡", "Tờ khai nhập cảnh"),
    "l_stay": t5("How long you can stay", "滞在できる期間", "可停留多久", "可停留多久", "Được ở bao lâu"),
    "l_visa": t5("Visa", "ビザ", "簽證", "签证", "Thị thực"),
    "l_more": t5("Good to know", "知っておくこと", "要知道的事", "要知道的事", "Nên biết"),
    "v_exempt": t5("No K-ETA needed until 31 Dec 2027. Hand in the arrival card.", "2027年12月31日までK-ETAは不要。到着カードを出します。", "到2027年12月31日免K-ETA。要填入境卡。", "到2027年12月31日免K-ETA。要填入境卡。", "Không cần K-ETA đến 31/12/2027. Hãy nộp tờ khai nhập cảnh."),
    "v_keta": t5("Apply for K-ETA before you fly.", "出発前にK-ETAを申請します。", "出發前要申請K-ETA。", "出发前要申请K-ETA。", "Hãy xin K-ETA trước khi bay."),
    "v_age": t5("No K-ETA needed at your age. Hand in the arrival card.", "この年齢ならK-ETAは不要。到着カードを出します。", "這個年齡免K-ETA。要填入境卡。", "这个年龄免K-ETA。要填入境卡。", "Ở độ tuổi này không cần K-ETA. Hãy nộp tờ khai nhập cảnh."),
    "v_check": t5("Check your passport type on k-eta.go.kr before you fly.", "出発前に、自分のパスポートの種類をk-eta.go.krで確認します。", "出發前到k-eta.go.kr確認你的護照類別。", "出发前到k-eta.go.kr确认你的护照类别。", "Kiểm tra loại hộ chiếu của bạn trên k-eta.go.kr trước khi bay."),
    "v_visa": t5("You need a visa.", "ビザが必要です。", "需要簽證。", "需要签证。", "Bạn cần thị thực."),
    "v_air": t5("Nothing to apply for if you stay inside the airport.", "空港の外に出なければ、申請するものはありません。", "不出機場就什麼都不用申請。", "不出机场就什么都不用申请。", "Không cần xin gì nếu bạn ở trong sân bay."),
    "v_air_visa": t5("Ask your airline before you book.", "予約の前に航空会社に確認します。", "訂票前先問航空公司。", "订票前先问航空公司。", "Hỏi hãng bay trước khi đặt vé."),
    "keta_exempt": t5("Your passport is on the official list of 22 countries and regions exempt until 31 Dec 2027. You may still apply (10,000 won) to skip the arrival card.",
                      "あなたのパスポートは、2027年12月31日まで免除される22の国・地域の公式リストに入っています。到着カードを省きたいなら、K-ETA(10,000ウォン)を申請することもできます。",
                      "你的護照在官方公布、到2027年12月31日免K-ETA的22個國家和地區名單上。想省掉入境卡,也可以申請K-ETA(10,000韓元)。",
                      "你的护照在官方公布、到2027年12月31日免K-ETA的22个国家和地区名单上。想省掉入境卡,也可以申请K-ETA(10,000韩元)。",
                      "Hộ chiếu của bạn nằm trong danh sách chính thức 22 quốc gia và vùng lãnh thổ được miễn đến 31/12/2027. Bạn vẫn có thể xin K-ETA (10.000 won) để khỏi nộp tờ khai."),
    "keta_end": t5("The exemption is temporary and ends after 31 Dec 2027 unless it is extended again.", "この免除は一時的なもので、再延長がなければ2027年12月31日で終わります。", "這是暫時免除,若沒再延長,2027年12月31日後就結束。", "这是暂时免除,如果没再延长,2027年12月31日后就结束。", "Việc miễn này là tạm thời và kết thúc sau 31/12/2027 nếu không được gia hạn tiếp."),
    "keta_need": t5("Apply only on k-eta.go.kr or the K-ETA app: 10,000 won, results usually within 72 hours. It lasts 3 years, or until your passport expires.",
                    "申請はk-eta.go.krかK-ETAアプリだけで。10,000ウォン、結果はふつう72時間以内。有効期間は3年(またはパスポートの期限まで)。",
                    "只在k-eta.go.kr或K-ETA App申請:10,000韓元,結果通常72小時內。效期3年,或到護照到期。",
                    "只在k-eta.go.kr或K-ETA App申请:10,000韩元,结果通常72小时内。有效期3年,或到护照到期。",
                    "Chỉ xin trên k-eta.go.kr hoặc ứng dụng K-ETA: 10.000 won, kết quả thường trong 72 giờ. Có hiệu lực 3 năm, hoặc đến khi hộ chiếu hết hạn."),
    "keta_age": t5("Visa-free visitors aged 17 or younger, or 65 or older, on the day they arrive don't apply. Turning 18 on the arrival day means you do.",
                   "入国日に17歳以下か65歳以上のビザ免除の旅行者は申請しません。入国日に18歳になる人は必要です。",
                   "入境當天17歲以下或65歲以上的免簽旅客不用申請。入境當天剛滿18歲就要申請。",
                   "入境当天17岁以下或65岁以上的免签旅客不用申请。入境当天刚满18岁就要申请。",
                   "Khách miễn thị thực từ 17 tuổi trở xuống hoặc từ 65 tuổi trở lên vào ngày đến thì không cần xin. Tròn 18 tuổi đúng ngày đến thì phải xin."),
    "keta_air": t5("Not needed if you don't go through immigration.", "入国審査を通らなければ不要です。", "不過入境審查就不需要。", "不过入境检查就不需要。", "Không cần nếu bạn không qua cửa nhập cảnh."),
    "keta_out": t5("Going through immigration, even only to collect bags and check in again, counts as entering, so the rules here apply.",
                   "荷物を受け取って再チェックインするためだけでも、入国審査を通るなら入国と同じなので、ここのルールがかかります。",
                   "就算只是領行李再報到,過入境審查就算入境,所以適用這裡的規定。",
                   "就算只是取行李再值机,过入境检查就算入境,所以适用这里的规定。",
                   "Qua cửa nhập cảnh, kể cả chỉ để lấy hành lý và làm thủ tục lại, được tính là nhập cảnh, nên áp dụng quy định ở đây."),
    "keta_visa": t5("Not for your passport: K-ETA is only for passports that can enter without a visa.", "あなたのパスポートは対象外です。K-ETAはビザなしで入国できるパスポートだけのものです。", "你的護照不適用:K-ETA只給免簽護照。", "你的护照不适用:K-ETA只给免签护照。", "Không áp dụng cho hộ chiếu của bạn: K-ETA chỉ dành cho hộ chiếu được miễn thị thực."),
    "gbx": t5("Other British nationality types (BOTC, BNO, BOC, BPP, BS) can stay 30 days with K-ETA. The exemption list says 'United Kingdom' without naming the type, so check on k-eta.go.kr whether it covers yours.",
              "その他の英国籍(BOTC・BNO・BOC・BPP・BS)はK-ETAで30日滞在できます。免除リストは種類を書かずに「イギリス」とだけあるので、自分の種類が入るかk-eta.go.krで確認します。",
              "其他英國國籍(BOTC、BNO、BOC、BPP、BS)持K-ETA可停留30天。免除名單只寫「英國」沒寫類別,請到k-eta.go.kr確認是否包括你的護照。",
              "其他英国国籍(BOTC、BNO、BOC、BPP、BS)持K-ETA可停留30天。免除名单只写“英国”没写类别,请到k-eta.go.kr确认是否包括你的护照。",
              "Các loại quốc tịch Anh khác (BOTC, BNO, BOC, BPP, BS) được ở 30 ngày với K-ETA. Danh sách miễn chỉ ghi 'Anh' mà không nêu loại, nên hãy kiểm tra trên k-eta.go.kr xem có gồm loại của bạn không."),
    "visa_how": t5("Apply at the nearest Korean embassy or consulate, or see the official Korea Visa Portal, visa.go.kr.", "最寄りの韓国大使館・総領事館で申請するか、公式の韓国ビザポータル visa.go.kr を見ます。", "到最近的韓國大使館或領事館申請,或看官方的韓國簽證入口網 visa.go.kr。", "到最近的韩国大使馆或领事馆申请,或看官方的韩国签证门户 visa.go.kr。", "Xin tại đại sứ quán hoặc lãnh sự quán Hàn Quốc gần nhất, hoặc xem Cổng thị thực Hàn Quốc chính thức visa.go.kr."),
    "visa_air": t5("A visa is for entering Korea. What your passport needs to change planes inside the airport is not on the official pages we read, so ask your airline.",
                   "ビザは韓国に入国するためのものです。空港内の乗り継ぎにあなたのパスポートで何が必要かは、私たちが読んだ公式ページには書かれていないので、航空会社に確認します。",
                   "簽證是入境韓國用的。你的護照在機場內轉機需要什麼,我們讀過的官方頁面沒寫,請問航空公司。",
                   "签证是入境韩国用的。你的护照在机场内转机需要什么,我们读过的官方页面没写,请问航空公司。",
                   "Thị thực là để nhập cảnh Hàn Quốc. Hộ chiếu của bạn cần gì để đổi máy bay trong sân bay thì các trang chính thức chúng tôi đọc không ghi, nên hãy hỏi hãng bay."),
    "card_need": t5("Needed unless you hold a valid K-ETA: free online at e-arrivalcard.go.kr from 3 days before you land, or on paper before immigration.",
                    "有効なK-ETAがなければ必要です。e-arrivalcard.go.krで到着3日前から無料で出せます。入国審査の前に紙で書くこともできます。",
                    "沒有有效K-ETA就要填:抵達前3天起可在e-arrivalcard.go.kr免費填寫,也可以在入境審查前填紙本。",
                    "没有有效K-ETA就要填:抵达前3天起可在e-arrivalcard.go.kr免费填写,也可以在入境检查前填纸质的。",
                    "Cần nộp nếu bạn không có K-ETA còn hạn: miễn phí trên e-arrivalcard.go.kr từ 3 ngày trước khi đến, hoặc điền giấy trước khi làm thủ tục nhập cảnh."),
    "card_keta": t5("Not needed once your K-ETA is approved.", "K-ETAが承認されれば不要です。", "K-ETA核准後就不用填。", "K-ETA批准后就不用填。", "Không cần khi K-ETA đã được duyệt."),
    "card_air": t5("Not needed if you only change planes.", "乗り継ぎだけなら不要です。", "只轉機就不用填。", "只转机就不用填。", "Không cần nếu bạn chỉ đổi máy bay."),
    "card_visa": t5("Needed: free online at e-arrivalcard.go.kr from 3 days before you land, or on paper before immigration. Group tourist e-visa holders don't need it.",
                    "必要です。e-arrivalcard.go.krで到着3日前から無料で出せます。入国審査の前に紙で書くこともできます。団体観光の電子ビザなら不要です。",
                    "要填:抵達前3天起可在e-arrivalcard.go.kr免費填寫,也可以在入境審查前填紙本。持團體觀光電子簽證就不用。",
                    "要填:抵达前3天起可在e-arrivalcard.go.kr免费填写,也可以在入境检查前填纸质的。持团体旅游电子签证就不用。",
                    "Cần nộp: miễn phí trên e-arrivalcard.go.kr từ 3 ngày trước khi đến, hoặc điền giấy trước khi làm thủ tục nhập cảnh. Người có thị thực điện tử du lịch theo đoàn thì không cần."),
    "stay": t5("Up to {x} without a visa.", "ビザなしで最長{x}。", "免簽最多{x}。", "免签最多{x}。", "Tối đa {x} không cần thị thực."),
    "stay_visa": t5("Set by your visa.", "ビザで決まります。", "依簽證而定。", "依签证而定。", "Tùy theo thị thực."),
    "cn": t5("Two exceptions: a tour group of 3 or more booked through a designated travel agency can enter visa-free for up to 15 days until 31 Dec 2027, and Jeju Island lets Chinese citizens stay there visa-free for up to 30 days.",
             "例外は2つ。指定旅行会社が集める3人以上の団体ツアーは2027年12月31日までビザなしで最長15日入国でき、済州島には中国国民がビザなしで最長30日滞在できます。",
             "例外有兩個:指定旅行社招募的3人以上團體,到2027年12月31日可免簽入境最長15天;濟州島則讓中國公民免簽停留最長30天。",
             "例外有两个:指定旅行社招募的3人以上团体,到2027年12月31日可免签入境最长15天;济州岛则让中国公民免签停留最长30天。",
             "Có hai ngoại lệ: đoàn du lịch từ 3 người trở lên đặt qua công ty lữ hành được chỉ định có thể nhập cảnh miễn thị thực tối đa 15 ngày đến 31/12/2027, và đảo Jeju cho công dân Trung Quốc ở miễn thị thực tối đa 30 ngày."),
    "ses_h": t5("Faster immigration: Smart Entry gates", "入国審査を早く: 自動化ゲート(SES)", "更快入境:自動通關閘門(SES)", "更快入境:自动通关闸机(SES)", "Nhập cảnh nhanh hơn: cổng tự động (SES)"),
    "ses": t5("{c} passports can use Korea's automated immigration gates (Smart Entry Service) at Incheon Airport, in the Terminal 1 and 2 arrival halls, and at Jeju Airport. Register once at the registration desk in the arrival hall, then go through a gate instead of the queue.",
              "{c}のパスポートは、仁川空港(第1・第2ターミナルの入国審査場)と済州空港で、韓国の自動入国審査ゲート(SES)を使えます。入国審査場の登録カウンターで一度登録すれば、列に並ばずにゲートを通れます。",
              "持{c}護照可在仁川機場(第一、第二航廈入境審查區)和濟州機場使用韓國自動通關閘門(SES)。在入境審查區的登記櫃台登記一次,就能不排隊直接走閘門。",
              "持{c}护照可在仁川机场(第一、第二航站楼入境审查区)和济州机场使用韩国自动通关闸机(SES)。在入境审查区的登记柜台登记一次,就能不排队直接走闸机。",
              "Hộ chiếu {c} được dùng cổng nhập cảnh tự động của Hàn Quốc (SES) tại sân bay Incheon, khu nhập cảnh nhà ga 1 và 2, và sân bay Jeju. Đăng ký một lần tại quầy đăng ký trong khu nhập cảnh, rồi đi qua cổng thay vì xếp hàng."),
    "jeju": t5("Jeju exception: fly straight to Jeju from abroad, with no stop elsewhere in Korea, and you can visit Jeju for tourism for up to 30 days without a visa. You stay on Jeju; the rest of Korea still needs a visa.",
               "済州島の例外: 海外から済州へ直行し(韓国のほかの場所を経由しない)、観光なら最長30日ビザなしで済州島に滞在できます。済州島から出られず、韓国のほかの地域にはビザが必要です。",
               "濟州島例外:從海外直飛濟州(不經韓國其他地方),觀光可免簽在濟州島停留最長30天。只能待在濟州島,去韓國其他地方仍要簽證。",
               "济州岛例外:从海外直飞济州(不经韩国其他地方),观光可免签在济州岛停留最长30天。只能待在济州岛,去韩国其他地方仍要签证。",
               "Ngoại lệ Jeju: bay thẳng từ nước ngoài đến Jeju, không dừng ở nơi khác của Hàn Quốc, bạn được du lịch Jeju tối đa 30 ngày không cần thị thực. Bạn chỉ ở trên đảo Jeju; đi nơi khác ở Hàn Quốc vẫn cần thị thực."),
    "others": t5("Also exempt from applying for K-ETA: holders of a valid Korean visa or residence card, diplomatic, official and UN passports, US forces under SOFA, airline crew and seafarers, APEC card holders with Korea on the card, cruise passengers, and transit passengers who stay inside the airport.",
                 "ほかにK-ETAを申請しない人: 有効な韓国ビザや外国人登録証を持つ人、外交・公用・国連のパスポート、SOFAによる在韓米軍、航空機の乗員と船員、韓国が記載されたAPECカードを持つ人、クルーズ旅行者、空港の外に出ない乗り継ぎ客。",
                 "其他不用申請K-ETA的人:持有效韓國簽證或居留證者、外交、公務和聯合國護照、依SOFA的駐韓美軍、機組員和船員、卡上有韓國的APEC卡持有人、郵輪旅客,以及不出機場的轉機旅客。",
                 "其他不用申请K-ETA的人:持有效韩国签证或居留证者、外交、公务和联合国护照、依SOFA的驻韩美军、机组人员和船员、卡上有韩国的APEC卡持有人、邮轮旅客,以及不出机场的转机旅客。",
                 "Những người khác cũng không cần xin K-ETA: người có thị thực Hàn Quốc hoặc thẻ cư trú còn hạn, hộ chiếu ngoại giao, công vụ và Liên Hợp Quốc, quân đội Mỹ theo SOFA, tổ bay và thuyền viên, người có thẻ APEC ghi Hàn Quốc, khách du thuyền, và khách quá cảnh ở trong sân bay."),
    "note": t5("From the official K-ETA list of eligible countries and the exemption notice, read on 1 Dec 2026. A passport that is not on the list needs a visa, apart from the exceptions shown.",
               "公式のK-ETA対象国リストと免除の告知(2026年12月1日に確認)によります。リストにないパスポートは、ここに出る例外を除きビザが必要です。",
               "依K-ETA官方的適用國家名單與免除公告(2026年12月1日查閱)。不在名單上的護照,除這裡列出的例外,都需要簽證。",
               "依K-ETA官方的适用国家名单与免除公告(2026年12月1日查阅)。不在名单上的护照,除这里列出的例外,都需要签证。",
               "Theo danh sách quốc gia K-ETA chính thức và thông báo miễn (đọc ngày 1/12/2026). Hộ chiếu không có trong danh sách cần thị thực, trừ các ngoại lệ đã nêu."),
    "top_h": t5("Most asked passports", "よく調べられるパスポート", "常被查的護照", "常被查的护照", "Hộ chiếu hay được hỏi"),
    "exempt_h": t5("No K-ETA until 31 Dec 2027", "2027年12月31日までK-ETA不要", "到2027年12月31日免K-ETA", "到2027年12月31日免K-ETA", "Miễn K-ETA đến 31/12/2027"),
    "nojs": t5("Without JavaScript: the 22 passports below skip K-ETA until 31 Dec 2027, other passports on the official K-ETA list apply for K-ETA, and all other passports need a visa.",
               "JavaScriptが使えない場合: 下の22のパスポートは2027年12月31日までK-ETA不要、そのほかの公式K-ETAリストのパスポートはK-ETAを申請、それ以外はビザが必要です。",
               "沒有JavaScript時:下面22個護照到2027年12月31日免K-ETA,其他在K-ETA官方名單上的護照要申請K-ETA,其餘都需要簽證。",
               "没有JavaScript时:下面22个护照到2027年12月31日免K-ETA,其他在K-ETA官方名单上的护照要申请K-ETA,其余都需要签证。",
               "Nếu không có JavaScript: 22 hộ chiếu dưới đây được miễn K-ETA đến 31/12/2027, các hộ chiếu khác trong danh sách K-ETA chính thức phải xin K-ETA, và mọi hộ chiếu còn lại cần thị thực."),
    "trouble_h": t5("If something goes wrong", "うまくいかないとき", "遇到問題時", "遇到问题时", "Khi gặp trục trặc"),
    "gb_c": t5("United Kingdom (British citizen)", "イギリス(英国市民)", "英國(英國公民)", "英国(英国公民)", "Anh (công dân Anh)"),
    "gb_x": t5("United Kingdom (other British nationality: BOTC, BNO, BOC, BPP, BS)", "イギリス(その他の英国籍: BOTC・BNO・BOC・BPP・BS)", "英國(其他英國國籍:BOTC、BNO、BOC、BPP、BS)", "英国(其他英国国籍:BOTC、BNO、BOC、BPP、BS)", "Anh (quốc tịch Anh khác: BOTC, BNO, BOC, BPP, BS)"),
    "c_h1": t5("Korea entry rules for {c} passports (2027)", "{c}のパスポートで韓国へ: 入国ルール(2027年)", "{c}護照入境韓國規定(2027)", "{c}护照入境韩国规定(2027)", "Quy định nhập cảnh Hàn Quốc cho hộ chiếu {c} (2027)"),
    "c_seo_k": t5("Do {c} passport holders need a visa or K-ETA for Korea in 2027?", "{c}のパスポートで韓国旅行、ビザ・K-ETAは必要?(2027年)", "{c}護照去韓國免簽嗎?要K-ETA嗎?(2027)", "{c}护照去韩国免签吗?要K-ETA吗?(2027)", "Hộ chiếu {c} đi Hàn Quốc có cần visa hay K-ETA không? (2027)"),
    "c_seo_v": t5("Do {c} passport holders need a visa for Korea in 2027?", "{c}のパスポートで韓国旅行、ビザは必要?(2027年)", "{c}護照去韓國要簽證嗎?(2027)", "{c}护照去韩国要签证吗?(2027)", "Hộ chiếu {c} đi Hàn Quốc có cần visa không? (2027)"),
    "c_seo_j": t5("Do {c} passport holders need a visa for Korea and Jeju in 2027?", "{c}のパスポートで韓国・済州島、ビザは必要?(2027年)", "{c}護照去韓國、濟州島要簽證嗎?(2027)", "{c}护照去韩国、济州岛要签证吗?(2027)", "Hộ chiếu {c} đi Hàn Quốc, đảo Jeju có cần visa không? (2027)"),
    "c_seo_x": t5("Do {c} passport holders need K-ETA or the e-Arrival Card for Korea in 2027?", "{c}のパスポートで韓国旅行、K-ETA・入国カードは必要?(2027年)", "{c}護照去韓國要K-ETA或電子入境卡嗎?(2027)", "{c}护照去韩国要K-ETA或电子入境卡吗?(2027)", "Hộ chiếu {c} đi Hàn Quốc có cần K-ETA hay e-Arrival Card không? (2027)"),
    "c_seo_cn": t5("Korea visa-free for Chinese citizens? Group tours 15 days and Jeju 30 days (2027)", "中国のパスポートで韓国旅行、ビザは必要?団体15日・済州島30日の免除(2027年)", "中國大陸護照去韓國免簽嗎?團體15天、濟州島30天(2027)", "韩国免签吗?中国护照:团体免签15天、济州岛免签30天(2027)", "Hộ chiếu Trung Quốc đi Hàn Quốc có cần visa không? Đoàn 15 ngày, Jeju 30 ngày (2027)"),
    "c_lede": t5("For a visitor aged 18 to 64. Younger, older or only changing planes? See below.", "18〜64歳の旅行者の場合です。年齢が違うときや乗り継ぎだけのときは下を見てください。", "以18到64歲的旅客為準。年齡不同或只轉機,請看下方。", "以18到64岁的旅客为准。年龄不同或只转机,请看下方。", "Áp dụng cho khách từ 18 đến 64 tuổi. Nhỏ hơn, lớn hơn hoặc chỉ đổi máy bay? Xem bên dưới."),
    "c_age_h": t5("Aged 17 or younger, or 65 or older", "17歳以下か65歳以上なら", "17歲以下或65歲以上", "17岁以下或65岁以上", "Từ 17 tuổi trở xuống hoặc từ 65 tuổi trở lên"),
    "c_air_h": t5("Only changing planes", "乗り継ぎだけなら", "只轉機", "只转机", "Chỉ đổi máy bay"),
    "c_pick": t5("Check another passport, age or trip", "ほかのパスポート・年齢・旅の形で調べる", "查其他護照、年齡或行程", "查其他护照、年龄或行程", "Kiểm tra hộ chiếu, độ tuổi hoặc chuyến đi khác"),
    "c_q_card": t5("Do {c} passport holders need the e-Arrival Card?", "{c}のパスポートで電子到着カードは必要?", "{c}護照要填電子入境卡嗎?", "{c}护照要填电子入境卡吗?", "Hộ chiếu {c} có cần e-Arrival Card không?"),
    "c_q_stay": t5("How long can {c} passport holders stay in Korea?", "{c}のパスポートで韓国にどれだけ滞在できる?", "{c}護照可在韓國停留多久?", "{c}护照可在韩国停留多久?", "Hộ chiếu {c} được ở Hàn Quốc bao lâu?"),
}

# Sources for each kind of line (trouble.SRC keys). Lines that are advice carry none.
SRCS = {"keta_exempt": ["keta_ext", "keta_vk"], "keta_end": ["keta_ext"], "keta_need": ["keta_list", "keta_home", "keta_faq"], "keta_age": ["keta_faq"],
        "keta_air": ["keta_faq"], "keta_out": ["keta_faq"], "keta_visa": ["keta_list", "keta_faq"], "gbx": ["keta_list", "keta_vk"],
        "visa_how": ["keta_faq", "eac_faq"], "visa_air": [], "card_need": ["eac_who", "eac_faq"], "card_keta": ["eac_who", "eac_faq"],
        "card_air": ["eac_faq"], "card_visa": ["eac_who", "eac_faq"], "stay": ["keta_list"], "stay_visa": [], "cn": ["cngroup", "cnplan"], "jeju": ["jeju_my", "jeju_in"],
        "others": ["keta_faq"]}


# Jeju: visa-required passports may fly straight to Jeju without a visa, except these 23 (Ministry of Justice list in the notices above).
JEJU_NO = set("AF BD CM CU EG GM GH IR IQ XK KG MM NG NP PK PS SN SO LK SD SY UZ YE".split())
JEJU_CHK = "2026-12-05"  # day the Jeju notices were read
# Smart Entry gates (automated immigration): 4 passports from 3 Nov 2025, 14 more from 1 Dec 2025, 24 more from 16 Mar 2026 (Ministry of Justice release of 16 Mar 2026). The US is not on it.
SES = set("DE TW HK MO JP SG AE MX CZ GB FI FR HU IT NL PT AU NZ GR DK LV RO LU LT MT BE BG SE ES SK SI IE EE AT HR CY PL NO LI CH IS CA".split())
SES_CHK = "2026-12-08"  # day the releases were read
SES_EN = dict(x.split(":") for x in "AE:United Arab Emirates,BG:Bulgaria,CH:Switzerland,CY:Cyprus,CZ:Czechia,EE:Estonia,GR:Greece,HR:Croatia,HU:Hungary,IE:Ireland,IS:Iceland,LI:Liechtenstein,LT:Lithuania,LU:Luxembourg,LV:Latvia,MT:Malta,MX:Mexico,PT:Portugal,RO:Romania,SI:Slovenia,SK:Slovakia".split(","))  # llms-full only; pages use the browser's names
assert len(SES) == 42 and SES <= set(ALL) and set("AT BE BG HR CY CZ DK EE FI FR DE GR HU IE IT LV LT LU MT NL PL PT RO SK SI ES SE".split()) <= SES  # the SES screen says "all 27 EU countries"
CHK_OF = {"jeju": JEJU_CHK}
assert len(JEJU_NO) == 23 and JEJU_NO <= set(ALL)


def kind(iso):
    """exempt / keta / gbx (other British types) / cn / visa."""
    if iso == "GBX": return "gbx"
    if iso in EXEMPT: return "exempt"
    if iso in KETA: return "keta"
    return "cn" if iso == "CN" else "visa"


def answer(k, age, trip):
    """The one place the rules live: verdict, tone and the lines to show, as (label, text key) pairs. Stay text keeps {x}."""
    visa_like = k in ("visa", "cn")
    if trip == "air":
        if visa_like: return "v_air_visa", "warn", [("l_keta", "keta_visa"), ("l_visa", "visa_air"), ("l_card", "card_air")]
        return "v_air", "ok", [("l_keta", "keta_air"), ("l_card", "card_air")]
    rows = [("l_more", "keta_out")] if trip == "out" else []
    if visa_like:
        return "v_visa", "bad", [("l_visa", "visa_how"), ("l_keta", "keta_visa"), ("l_card", "card_visa"), ("l_stay", "stay_visa")] + ([("l_more", "cn")] if k == "cn" else []) + rows
    if k == "exempt": return "v_exempt", "ok", [("l_keta", "keta_exempt"), ("l_card", "card_need"), ("l_stay", "stay"), ("l_more", "keta_end")] + rows
    young_old = age in ("u18", "o65")
    if k == "gbx": return "v_check", "warn", [("l_keta", "gbx")] + ([("l_keta", "keta_age")] if young_old else []) + [("l_card", "card_need"), ("l_stay", "stay")] + rows
    if young_old: return "v_age", "ok", [("l_keta", "keta_age"), ("l_card", "card_need"), ("l_stay", "stay")] + rows
    return "v_keta", "warn", [("l_keta", "keta_need"), ("l_card", "card_keta"), ("l_stay", "stay")] + rows


def src_html(B, lang, keys, chk=CHK):
    if not keys: return ""
    links = ", ".join(f'<a href="{B.e(TR.SRC[k][1])}" rel="noopener" target="_blank">{B.e(TR.SRC[k][0])}</a>' for k in keys)
    return f'<p class="fact-src"><time class="ck" datetime="{chk}">✓ {B.e(B.fmt_date(chk, lang))}</time> {links}</p>'


def rows_html(B, lang, rows, stay=""):
    out = []
    for lbl, key in rows:
        text = T[key][lang].replace("{x}", stay)
        out.append(f'<div class="en-row"><dt>{B.e(T[lbl][lang])}</dt><dd><p>{B.e(text)}</p>{src_html(B, lang, SRCS[key], CHK_OF.get(key, CHK))}</dd></div>')
    return f'<dl class="en-rows">{"".join(out)}</dl>'


def links_html(B, lang):
    """Trouble screens and the K-ETA guide, as rows."""
    slug = next(sl for tid, sl, _ in B.TASK_META if tid == "entry")
    rows = [(f["slug"], f["title"][lang]) for f in TR.FLOWS if f["id"] in ("keta", "ketaweb", "ses")] + [(slug, B.SHORT[lang]["tasks"]["entry"])]
    li = "".join(f'<li><a href="{s}.html"><span class="ic">{B.icon("entry")}</span><span>{B.e(t)}</span></a></li>' for s, t in rows)
    return f'<section class="sec"><h2 class="mc-h">{B.e(T["trouble_h"][lang])}</h2><ul class="glist">{li}</ul></section>'


def top_list(B, lang, skip=None):
    li = "".join(f'<li><a href="{page_of(k)}.html"><span>{B.e(NAME[iso][lang])}</span></a></li>' for iso, k in TOP if iso != skip)
    return f'<section class="sec"><h2 class="mc-h">{B.e(T["top_h"][lang])}</h2><ul class="glist en-top">{li}</ul></section>'


PICK_JS = r"""
(function () {
  /* Passport, age and trip in; the matching answer out. All answers ship with the page; nothing is sent. */
  const D = JSON.parse(document.getElementById("en-data").textContent), sel = document.getElementById("en-pass"), out = document.getElementById("en-out");
  const loc = document.documentElement.lang || "en";
  let dn = null; try { dn = new Intl.DisplayNames([loc], { type: "region" }); } catch (e) {}
  const name = c => { if (D.names[c]) return D.names[c]; try { return (dn && dn.of(c)) || c; } catch (e) { return c; } };
  const opts = D.all.map(c => [c, name(c)]).sort((a, b) => a[1].localeCompare(b[1], loc));
  for (const [c, n] of opts) sel.append(new Option(n, c));
  const st = { age: "mid", trip: "visit" };
  const groups = document.querySelectorAll(".en-tg");
  const press = () => groups.forEach(g => g.querySelectorAll(".tg").forEach(b => b.setAttribute("aria-pressed", String(st[g.dataset.k] === b.dataset.v))));
  const el = (t, a, kids) => { const n = document.createElement(t); for (const k in a || {}) { if (k === "text") n.textContent = a[k]; else n.setAttribute(k, a[k]); } (kids || []).forEach(x => n.append(x)); return n; };
  const show = () => {
    const c = sel.value; out.replaceChildren(); out.hidden = !c; if (!c) return;
    store("emk-passport", c);
    const k = D.kind[c] || (c === "CN" ? "cn" : "visa"), a = D.ans[k][st.age][st.trip], stay = D.stay[D.keta[c]] || "";
    out.append(el("div", { class: "rf-now en-now " + a.s }, [el("p", { class: "rf-lbl", text: name(c) }), el("p", { text: a.v })]));
    const dl = el("dl", { class: "en-rows" });
    for (const r of a.r.concat(k === "visa" && st.trip !== "air" && !D.jno.includes(c) ? [D.jeju] : [], st.trip !== "air" && D.ses.includes(c) ? [D.sesr] : [])) {
      const dd = el("dd", {}, [el("p", { text: r.t.replace("{x}", stay).replace("{c}", name(c)) })]);
      if (r.s.length) { const p = el("p", { class: "fact-src" }, [el("time", { class: "ck", datetime: r.d || D.chk, text: "✓ " + (r.dt || D.chkt) + " " })]); r.s.forEach(([n, u], i) => { if (i) p.append(", "); p.append(el("a", { href: u, rel: "noopener", target: "_blank", text: n })); }); dd.append(p); }
      dl.append(el("div", { class: "en-row" }, [el("dt", { text: r.l }), dd]));
    }
    out.append(dl);
    const pg = D.pages[c]; if (pg) out.append(el("p", {}, [el("a", { class: "btn ghost", href: pg[0], text: pg[1] })]));
  };
  let used = false;  // the reader's own pick counts once as help done; the stored pick shown on load does not
  const pick = () => { show(); if (sel.value && !used) { used = true; count("entry/answer", "entry rules: answer shown"); } };
  groups.forEach(g => g.addEventListener("click", ev => { const b = ev.target.closest(".tg"); if (!b) return; st[g.dataset.k] = b.dataset.v; press(); pick(); }));
  sel.addEventListener("change", pick);
  const last = store("emk-passport"); if (last && D.all.includes(last)) sel.value = last;
  press(); show();
})();
"""


def build_picker(B, lang):
    e = B.e; L = B.LANGS[lang]; t = {k: v[lang] for k, v in T.items()}
    ans = {}
    for k in ("exempt", "keta", "gbx", "cn", "visa"):
        for age in ("u18", "mid", "o65"):
            for trip in ("visit", "air", "out"):
                v, s, rows = answer(k, age, trip)
                ans.setdefault(k, {}).setdefault(age, {})[trip] = {"v": t[v], "s": s, "r": [{"l": t[lbl], "t": t[key], "s": [list(TR.SRC[x]) for x in SRCS[key]]} for lbl, key in rows]}
    codes = ALL + ["GBX"]
    data = {"all": codes, "names": {"GB": t["gb_c"], "GBX": t["gb_x"]}, "kind": {c: kind(c) for c in codes if kind(c) != "visa"}, "keta": KETA,
            "stay": {k: v[lang] for k, v in STAY.items()}, "ans": ans, "chk": CHK, "chkt": B.fmt_date(CHK, lang),
            "pages": {iso: [page_of(k) + ".html", T["c_h1"][lang].replace("{c}", NAME[iso][lang])] for iso, k in TOP}}
    data.update(jno=sorted(JEJU_NO), jeju={"l": t["l_more"], "t": t["jeju"], "s": [list(TR.SRC[x]) for x in SRCS["jeju"]], "d": JEJU_CHK, "dt": B.fmt_date(JEJU_CHK, lang)})
    data.update(ses=sorted(SES), sesr={"l": t["ses_h"], "t": t["ses"], "s": [list(TR.SRC[x]) for x in ("ses42", "ses_air")], "d": SES_CHK, "dt": B.fmt_date(SES_CHK, lang)})
    tg = lambda key, vals: f'<div class="tgs en-tg" data-k="{key}" role="group" aria-label="{e(t["q_" + key])}">' + "".join(f'<button class="tg" type="button" data-v="{v}" aria-pressed="false">{e(t[v])}</button>' for v in vals) + "</div>"
    exempt = ", ".join(NAME[c][lang] for c in sorted(EXEMPT, key=lambda c: NAME[c]["en"]))
    inner = f"""<div class="lp en">
<label class="mc-h" for="en-pass">{e(t['q_pass'])}</label><select id="en-pass" class="en-sel"><option value="">{e(t['choose'])}</option></select>
<p class="mc-h">{e(t['q_age'])}</p>{tg('age', ('u18', 'mid', 'o65'))}
<p class="mc-h">{e(t['q_trip'])}</p>{tg('trip', ('visit', 'air', 'out'))}
<div id="en-out" class="en-out" aria-live="polite" hidden></div>
<noscript><p class="hint">{e(t['nojs'])}</p></noscript>
<section class="sec"><h2 class="mc-h">{e(t['exempt_h'])}</h2><p>{e(exempt)}</p>{src_html(B, lang, ['keta_ext', 'keta_vk'])}</section>
<section class="sec"><h2 class="mc-h">{e(t['l_more'])}</h2><p>{e(t['others'])}</p>{src_html(B, lang, SRCS['others'])}<p class="hint">{e(t['note'])}</p>{src_html(B, lang, ['keta_list'])}</section>
{top_list(B, lang)}
{holiday_row(B, lang)}
{links_html(B, lang)}
</div>
<script type="application/json" id="en-data">{js_json(data)}</script>"""
    path = L["dir"] + SLUG + ".html"
    ld = {"@context": "https://schema.org", "@type": "WebPage", "@id": B.SITE + path, "url": B.SITE + path, "name": t["title"], "inLanguage": L["html_lang"], "lastReviewed": CHK,
          "citation": [{"@type": "WebPage", "name": TR.SRC[k][0], "url": TR.SRC[k][1]} for k in ("keta_list", "keta_ext", "keta_vk", "keta_faq", "eac_who", "eac_faq")]}
    return B.app_page(lang, SLUG, (t["title"], t["lede"]), t["seo"], t["desc"], inner, "help", PICK_JS, ld=ld, back_to="help.html")


def build_country(B, lang, iso, key):
    e = B.e; L = B.LANGS[lang]; t = {k: v[lang] for k, v in T.items()}; c = NAME[iso][lang]; k = kind(iso)
    stay = STAY[KETA[iso]][lang] if iso in KETA else ""
    v, s, rows = answer(k, "mid", "visit")
    jj = k == "visa" and iso not in JEJU_NO  # searchers ask "jeju visa free for <country>", so these pages name Jeju in the title
    if jj: rows = rows + [("l_more", "jeju")]
    blocks = [f'<div class="rf-now en-now {s}"><p class="rf-lbl">{e(c)}</p><p>{e(t[v])}</p></div>{rows_html(B, lang, rows, stay)}']
    if k == "keta":
        va, sa, ra = answer(k, "u18", "visit")
        blocks.append(f'<section class="sec"><h2 class="mc-h">{e(t["c_age_h"])}</h2><p class="en-v">{e(t[va])}</p>{rows_html(B, lang, ra[:1], stay)}</section>')
    va, sa, ra = answer(k, "mid", "air")
    blocks.append(f'<section class="sec"><h2 class="mc-h">{e(t["c_air_h"])}</h2><p class="en-v">{e(t[va])}</p>{rows_html(B, lang, ra, stay)}<p class="hint">{e(t["keta_out"])}</p></section>')
    if iso in SES:
        blocks.append(f'<section class="sec"><h2 class="mc-h">{e(t["ses_h"])}</h2><p class="en-v">{e(t["ses"].replace("{c}", c))}</p>{src_html(B, lang, ["ses42", "ses_air"], SES_CHK)}<ul class="glist"><li><a href="korea-smart-entry-service.html"><span class="ic">{B.icon("entry")}</span><span>{e(next(f["title"][lang] for f in TR.FLOWS if f["id"] == "ses"))}</span></a></li></ul></section>')
    if iso == "GB":
        blocks.append(f'<section class="sec"><h2 class="mc-h">{e(t["gb_x"])}</h2>{rows_html(B, lang, [("l_keta", "gbx")], stay)}</section>')
    inner = f"""<div class="lp en">{''.join(blocks)}
<p><a class="btn" href="{SLUG}.html">{e(t['c_pick'])}</a></p>
{holiday_row(B, lang)}
{links_html(B, lang)}
{top_list(B, lang, skip=iso)}
<p class="hint">{e(t['note'])}</p></div>"""
    h1 = t["c_h1"].replace("{c}", c)
    seo = t["c_seo_j" if jj else "c_seo_cn" if k == "cn" else "c_seo_v" if k == "visa" else "c_seo_x" if k == "exempt" else "c_seo_k"].replace("{c}", c)
    card_row = next(x for l, x in rows if l == "l_card"); stay_row = next(x for l, x in rows if l == "l_stay")
    stay_txt = T[stay_row][lang].replace("{x}", stay) + " " if stay else ""  # the title asks about a visa too
    desc = f"{t[v]} {stay_txt}{t['jeju'] + ' ' if jj else t['cn'] + ' ' if k == 'cn' else ''}{T[card_row][lang]}"[:300]
    path = L["dir"] + page_of(key) + ".html"
    faq = [(seo, " ".join([t[v]] + [T[x][lang].replace("{x}", stay) for l, x in rows if l in ("l_keta", "l_visa") or (l == "l_stay" and stay) or x in ("jeju", "cn")])),
           (t["c_q_card"].replace("{c}", c), T[card_row][lang]), (t["c_q_stay"].replace("{c}", c), T[stay_row][lang].replace("{x}", stay))]
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "@id": B.SITE + path, "url": B.SITE + path, "name": h1, "inLanguage": L["html_lang"], "lastReviewed": CHK,
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}
    return B.app_page(lang, page_of(key), (h1, t["c_lede"]), seo, desc, inner, "help", ld=ld, back_to=SLUG + ".html")


# ---- Korea's public holidays 2027 (official calendar, Korea AeroSpace Administration, 29 Jun 2026) ----
HN = {
    "new": t5("New Year's Day", "元日", "元旦", "元旦", "Tết Dương lịch"),
    "seollal": t5("Seollal (Lunar New Year)", "ソルラル(旧正月)", "春節(農曆新年)", "春节(农历新年)", "Seollal (Tết âm lịch)"),
    "march1": t5("Independence Movement Day", "三・一節(独立運動記念日)", "三一節", "三一节", "Ngày Phong trào Độc lập"),
    "labor": t5("Labor Day", "労働節(メーデー)", "勞動節", "劳动节", "Ngày Lao động"),
    "children": t5("Children's Day", "こどもの日", "兒童節", "儿童节", "Ngày Thiếu nhi"),
    "buddha": t5("Buddha's Birthday", "釈迦誕生日", "佛誕日", "佛诞日", "Lễ Phật đản"),
    "memorial": t5("Memorial Day", "顕忠日", "顯忠日", "显忠日", "Ngày Tưởng niệm"),
    "const": t5("Constitution Day", "制憲節", "制憲節", "制宪节", "Ngày Hiến pháp"),
    "liberation": t5("Liberation Day", "光復節", "光復節", "光复节", "Ngày Giải phóng"),
    "chuseok": t5("Chuseok", "チュソク(秋夕)", "中秋節", "中秋节", "Chuseok (Trung thu)"),
    "foundation": t5("National Foundation Day", "開天節", "開天節", "开天节", "Ngày Lập quốc"),
    "hangeul": t5("Hangeul Day", "ハングルの日", "韓文日", "韩文日", "Ngày Hangeul"),
    "xmas": t5("Christmas Day", "クリスマス", "聖誕節", "圣诞节", "Lễ Giáng sinh"),
}
SUB = t5("Substitute holiday ({x})", "振替休日({x})", "補假({x})", "补假({x})", "Nghỉ bù ({x})")
# (first day, last day, name key, substitute?) — the 24 public holidays of 2027
HOL = [("2027-01-01", "2027-01-01", "new", False), ("2027-02-06", "2027-02-08", "seollal", False), ("2027-02-09", "2027-02-09", "seollal", True),
       ("2027-03-01", "2027-03-01", "march1", False), ("2027-05-01", "2027-05-01", "labor", False), ("2027-05-03", "2027-05-03", "labor", True),
       ("2027-05-05", "2027-05-05", "children", False), ("2027-05-13", "2027-05-13", "buddha", False), ("2027-06-06", "2027-06-06", "memorial", False),
       ("2027-07-17", "2027-07-17", "const", False), ("2027-07-19", "2027-07-19", "const", True), ("2027-08-15", "2027-08-15", "liberation", False),
       ("2027-08-16", "2027-08-16", "liberation", True), ("2027-09-14", "2027-09-16", "chuseok", False), ("2027-10-03", "2027-10-03", "foundation", False),
       ("2027-10-04", "2027-10-04", "foundation", True), ("2027-10-09", "2027-10-09", "hangeul", False), ("2027-10-11", "2027-10-11", "hangeul", True),
       ("2027-12-25", "2027-12-25", "xmas", False), ("2027-12-27", "2027-12-27", "xmas", True)]
D = datetime.date.fromisoformat
DAYS = sorted({D(a) + datetime.timedelta(i) for a, b, _k, _s in HOL for i in range((D(b) - D(a)).days + 1)})


def long_weekends():
    """Runs of 3 or more days off in a row (public holidays plus Saturdays and Sundays)."""
    off = set(DAYS) | {D("2027-01-01") + datetime.timedelta(i) for i in range(365) if (D("2027-01-01") + datetime.timedelta(i)).weekday() >= 5}
    runs, day = [], D("2026-12-31")
    while day <= D("2027-12-31"):
        day += datetime.timedelta(1)
        if day in off and day - datetime.timedelta(1) not in off:
            end = day
            while end + datetime.timedelta(1) in off: end += datetime.timedelta(1)
            if (end - day).days >= 2 and set(DAYS) & {day + datetime.timedelta(i) for i in range((end - day).days + 1)}: runs.append((day.isoformat(), end.isoformat()))
    return runs


# Checked against the official release: 24 holidays, and these 10 breaks of 3 days or more.
assert len(DAYS) == 24 and long_weekends() == [("2027-01-01", "2027-01-03"), ("2027-02-06", "2027-02-09"), ("2027-02-27", "2027-03-01"), ("2027-05-01", "2027-05-03"),
                                               ("2027-07-17", "2027-07-19"), ("2027-08-14", "2027-08-16"), ("2027-09-14", "2027-09-16"), ("2027-10-02", "2027-10-04"),
                                               ("2027-10-09", "2027-10-11"), ("2027-12-25", "2027-12-27")]

WD = {"en": "Mon Tue Wed Thu Fri Sat Sun".split(), "ja": "月 火 水 木 金 土 日".split(), "zh-tw": "週一 週二 週三 週四 週五 週六 週日".split(),
      "zh-cn": "周一 周二 周三 周四 周五 周六 周日".split(), "vi": "T2 T3 T4 T5 T6 T7 CN".split()}
HT = {
    "title": t5("Korea public holidays 2027", "韓国の祝日 2027年", "2027年韓國國定假日", "2027年韩国公众假日", "Ngày lễ Hàn Quốc 2027"),
    "lede": t5("All 24 days off from the official calendar, the long weekends, and which ones fall on your trip.", "公式の暦による24日の休日、連休、そしてあなたの旅行にかかる日。", "官方曆法公布的24天假日、連假,以及哪幾天碰上你的旅程。", "官方历法公布的24天假日、连休,以及哪几天碰上你的旅程。", "Đủ 24 ngày nghỉ theo lịch chính thức, các kỳ nghỉ dài, và ngày nào rơi vào chuyến đi của bạn."),
    "seo": t5("Korea public holidays 2027: Seollal and Chuseok dates, all 24 days", "韓国の祝日2027年カレンダー: 旧正月・チュソクはいつ?全24日", "2027韓國國定假日與連假:春節、中秋日期,24天全列表", "2027韩国公众假日与连休:春节、中秋日期,24天全列表", "Lịch nghỉ lễ Hàn Quốc 2027: Tết, Chuseok và đủ 24 ngày"),
    "desc": t5("The 24 public holidays of 2027 from Korea's official calendar, 10 long weekends, substitute holidays, and a calendar file for your phone.", "韓国の公式暦による2027年の祝日24日、10回の連休、振替休日、スマホ用カレンダーファイル。", "依韓國官方曆法的2027年24天國定假日、10次連假、補假,以及可加入手機的行事曆檔。", "依韩国官方历法的2027年24天公众假日、10次连休、补假,以及可加入手机的日历文件。", "24 ngày lễ năm 2027 theo lịch chính thức của Hàn Quốc, 10 kỳ nghỉ dài, ngày nghỉ bù và tệp lịch cho điện thoại."),
    "q1": t5("How many public holidays does Korea have in 2027?", "2027年の韓国の祝日は何日?", "2027年韓國有幾天國定假日?", "2027年韩国有几天公众假日?", "Năm 2027 Hàn Quốc có bao nhiêu ngày lễ?"),
    "a1": t5("24 days, from the official calendar of 29 June 2026. With weekends there are 10 breaks of 3 days or more.", "2026年6月29日の公式暦で24日。週末と合わせて3日以上の連休が10回あります。", "依2026年6月29日公布的官方曆法共24天。加上週末,有10次3天以上的連假。", "依2026年6月29日公布的官方历法共24天。加上周末,有10次3天以上的连休。", "24 ngày, theo lịch chính thức công bố ngày 29/6/2026. Tính cả cuối tuần có 10 kỳ nghỉ từ 3 ngày trở lên."),
    "q2": t5("When is Seollal (Lunar New Year) in 2027?", "2027年のソルラル(旧正月)はいつ?", "2027年春節是哪幾天?", "2027年春节是哪几天?", "Seollal (Tết âm lịch) năm 2027 vào ngày nào?"),
    "q3": t5("When is Chuseok in 2027?", "2027年のチュソク(秋夕)はいつ?", "2027年中秋節是哪幾天?", "2027年中秋节是哪几天?", "Chuseok năm 2027 vào ngày nào?"),
    "list_h": t5("The 24 days off", "24日の休日", "24天假日", "24天假日", "24 ngày nghỉ"),
    "long_h": t5("Long weekends (3 days or more)", "3日以上の連休", "3天以上的連假", "3天以上的连休", "Kỳ nghỉ từ 3 ngày trở lên"),
    "trip_h": t5("Your trip", "あなたの旅行", "你的旅程", "你的旅程", "Chuyến đi của bạn"),
    "trip_note": t5("Set your dates to mark the holidays on your trip. Kept on this phone; the same dates are used across this site.", "日程を入れると、旅行中の祝日に印がつきます。日程はこのスマホだけに保存され、このサイトのほかの画面でも使われます。", "輸入日期,旅程中的假日會被標出。日期只存在這支手機,本站其他畫面也會用到。", "输入日期,旅程中的假日会被标出。日期只存在这部手机,本站其他页面也会用到。", "Nhập ngày đi để đánh dấu ngày lễ trong chuyến đi. Ngày chỉ lưu trên điện thoại này và được dùng ở các trang khác của trang web."),
    "in_trip": t5("{n} of these days fall on your trip.", "このうち{n}日があなたの旅行中です。", "其中有{n}天在你的旅程中。", "其中有{n}天在你的旅程中。", "{n} ngày trong số này rơi vào chuyến đi của bạn."),
    "no_trip": t5("None of these days fall on your trip.", "旅行中に祝日はありません。", "你的旅程中沒有假日。", "你的旅程中没有假日。", "Không có ngày lễ nào trong chuyến đi của bạn."),
    "next": t5("Next: {x}, in {n} days", "次の祝日: {x}(あと{n}日)", "下一個:{x},還有{n}天", "下一个:{x},还有{n}天", "Sắp tới: {x}, còn {n} ngày"),
    "today": t5("Today: {x}", "今日は{x}", "今天:{x}", "今天:{x}", "Hôm nay: {x}"),
    "ics": t5("Add all 24 days to your phone calendar", "24日をすべてスマホのカレンダーに追加", "把24天加入手機行事曆", "把24天加入手机日历", "Thêm cả 24 ngày vào lịch điện thoại"),
    "print": t5("Print", "印刷", "列印", "打印", "In"),
    "sub_h": t5("Substitute holiday", "振替休日", "補假", "补假", "Nghỉ bù"),
    "new26": t5("Public holiday since 2026", "2026年から祝日", "2026年起成為國定假日", "2026年起成为公众假日", "Là ngày lễ từ năm 2026"),
    "days": t5("{n} days", "{n}日間", "{n}天", "{n}天", "{n} ngày"),
    "what_h": t5("What it means for a visitor", "旅行者への影響", "對旅客的影響", "对游客的影响", "Ảnh hưởng với du khách"),
    "gov": t5("Government offices close on all 24 days. A holiday that falls on a weekend usually moves to the next weekday, a substitute holiday: 7 times in 2027. Memorial Day, Sunday 6 June, does not move.",
              "官公庁は24日すべて休みです。週末に重なった祝日はたいてい次の平日に振り替えられ(振替休日)、2027年は7回あります。顕忠日(6月6日・日曜)は振り替えられません。",
              "24天政府機關全都休息。碰上週末的假日通常會補到下一個平日(補假),2027年共有7次。顯忠日(6月6日,週日)不補假。",
              "24天政府机关全都休息。碰上周末的假日通常会补到下一个工作日(补假),2027年共有7次。显忠日(6月6日,周日)不补假。",
              "Cơ quan nhà nước nghỉ cả 24 ngày. Ngày lễ rơi vào cuối tuần thường được nghỉ bù vào ngày thường kế tiếp: 7 lần trong năm 2027. Ngày Tưởng niệm, Chủ nhật 6/6, không được nghỉ bù."),
    "new_h": t5("Labor Day (1 May) and Constitution Day (17 July) became public holidays in April 2026, so 2027 has 2 more days off than the old rules gave.",
                "労働節(5月1日)と制憲節(7月17日)は2026年4月に祝日になり、2027年は以前のルールより休日が2日多くなっています。",
                "勞動節(5月1日)和制憲節(7月17日)在2026年4月成為國定假日,所以2027年比舊規定多2天假。",
                "劳动节(5月1日)和制宪节(7月17日)在2026年4月成为公众假日,所以2027年比旧规定多2天假。",
                "Ngày Lao động (1/5) và Ngày Hiến pháp (17/7) trở thành ngày lễ từ tháng 4/2026, nên năm 2027 có thêm 2 ngày nghỉ so với quy định cũ."),
    "local": t5("Only in some places, local government offices also close: 3 April in Jeju (Jeju 4.3 Memorial Day), 11 May in Jeongeup (Donghak Peasant Revolution Day) and 18 May in Gwangju (5.18 Democratic Movement Day).",
                "一部の地域だけ、地方自治体の役所も休みます: 4月3日は済州(4・3犠牲者追念日)、5月11日は井邑(東学農民革命記念日)、5月18日は光州(5・18民主化運動記念日)。",
                "只有部分地方的地方政府機關也會休息:4月3日濟州(4·3犧牲者追念日)、5月11日井邑(東學農民革命紀念日)、5月18日光州(5·18民主化運動紀念日)。",
                "只有部分地方的地方政府机关也会休息:4月3日济州(4·3牺牲者追念日)、5月11日井邑(东学农民革命纪念日)、5月18日光州(5·18民主化运动纪念日)。",
                "Chỉ ở một số nơi, cơ quan chính quyền địa phương cũng nghỉ: 3/4 ở Jeju (Ngày tưởng niệm 4.3 Jeju), 11/5 ở Jeongeup (Ngày Cách mạng Nông dân Donghak) và 18/5 ở Gwangju (Ngày Phong trào Dân chủ 5.18)."),
}


def build_holidays(B, lang):
    e = B.e; L = B.LANGS[lang]; t = {k: v[lang] for k, v in HT.items()}
    day_l = lambda iso: f"{B.fmt_date(iso, lang)} ({WD[lang][D(iso).weekday()]})"
    span = lambda a, b: day_l(a) if a == b else f"{day_l(a)} – {day_l(b)}"
    alerts = {a["id"].split("-")[0]: a for a in TR.ALERTS}
    rows = []
    for a, b, k, sub in HOL:
        name = SUB[lang].replace("{x}", HN[k][lang]) if sub else HN[k][lang]
        tags = (f'<span class="pill mixed">{e(t["sub_h"])}</span>' if sub else "") + (f'<span class="pill ok">{e(t["new26"])}</span>' if k in ("labor", "const") and not sub else "")
        extra = ""
        if k in alerts and not sub:
            pts = "".join(f'<li>{e(p["t"][lang])} {B.src_links(lang, p["src"])}</li>' for p in alerts[k]["points"][1:])
            extra = f'<details class="tap"><summary>{e(t["what_h"])}</summary><ul>{pts}</ul></details>'
        n = (D(b) - D(a)).days + 1
        rows.append(f'<li class="hd-row{" sub" if sub else ""}" data-from="{a}" data-to="{b}" data-name="{e(name)}"><time datetime="{a}">{e(span(a, b))}</time><b>{e(name)}</b>{f"<small>{e(t["days"].replace("{n}", str(n)))}</small>" if n > 1 else ""}{tags}{extra}</li>')
    lw = "".join(f'<li><time datetime="{a}">{e(span(a, b))}</time> <small>{e(t["days"].replace("{n}", str((D(b) - D(a)).days + 1)))}</small></li>' for a, b in long_weekends())
    stamp = src_html_hol(B, lang)
    inner = f"""<div class="lp hd" id="hd" data-in="{e(t['in_trip'])}" data-none="{e(t['no_trip'])}" data-next="{e(t['next'])}" data-today="{e(t['today'])}">
<p class="hd-next" id="hd-next" hidden></p>
<section class="sec"><h2 class="mc-h">{e(t['trip_h'])}</h2><div class="trip-dates"><label>{e(TR.ALERT_TX['from'][lang])}<input id="hd-from" type="date"></label><label>{e(TR.ALERT_TX['to'][lang])}<input id="hd-to" type="date"></label></div>
<p class="hint" id="hd-trip">{e(t['trip_note'])}</p></section>
<section class="sec"><h2 class="mc-h">{e(t['list_h'])}</h2><ol class="hd-list">{''.join(rows)}</ol>{stamp}</section>
<section class="sec"><h2 class="mc-h">{e(t['long_h'])}</h2><ul class="hd-long">{lw}</ul>{stamp}</section>
<section class="sec"><h2 class="mc-h">{e(t['what_h'])}</h2><p>{e(t['gov'])}</p><p>{e(t['new_h'])}</p><p>{e(t['local'])}</p>{stamp}</section>
<div class="actions hd-acts"><a class="btn" href="{HOL_SLUG}.ics" download>{A.IC['bell']}{e(t['ics'])}</a><button class="btn ghost" type="button" id="hd-print">{e(t['print'])}</button></div>
</div>"""
    path = L["dir"] + HOL_SLUG + ".html"
    sl, ch = next(h for h in HOL if h[2] == "seollal"), next(h for h in HOL if h[2] == "chuseok")
    faq = [(t["q1"], t["a1"]), (t["q2"], span(sl[0], "2027-02-09")), (t["q3"], span(ch[0], ch[1]))]
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "@id": B.SITE + path, "url": B.SITE + path, "name": t["title"], "inLanguage": L["html_lang"], "lastReviewed": CHK,
          "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq],
          "citation": [{"@type": "WebPage", "name": TR.SRC["kasa27"][0], "url": TR.SRC["kasa27"][1]}]}
    # Calendar files need CRLF line ends on every OS; text-mode B.write would double the CR on Windows, so write as is.
    with open(os.path.join(B.ROOT, L["dir"] + HOL_SLUG + ".ics"), "w", encoding="utf-8", newline="") as f: f.write(ics(lang))
    return B.app_page(lang, HOL_SLUG, (t["title"], t["lede"]), t["seo"], t["desc"], inner, "help", HOL_JS, ld=ld, back_to="help.html")


def src_html_hol(B, lang):
    n, u = TR.SRC["kasa27"]
    return f'<p class="fact-src"><time class="ck" datetime="{CHK}">✓ {B.e(B.fmt_date(CHK, lang))}</time> <a href="{B.e(u)}" rel="noopener" target="_blank">{B.e(n)}</a></p>'


def ics(lang):
    """One all-day event per holiday, for the phone's own calendar. Built here; nothing is fetched."""
    out = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//EasyModeKorea//Korea holidays 2027//EN", "CALSCALE:GREGORIAN", "X-WR-CALNAME:" + HT["title"][lang]]
    for a, b, k, sub in HOL:
        name = SUB[lang].replace("{x}", HN[k][lang]) if sub else HN[k][lang]
        end = (D(b) + datetime.timedelta(1)).strftime("%Y%m%d")
        out += ["BEGIN:VEVENT", f"UID:{a}-{k}{'-sub' if sub else ''}-{lang}@easymodekorea.com", "DTSTAMP:20261201T000000Z", f"DTSTART;VALUE=DATE:{a.replace('-', '')}",
                f"DTEND;VALUE=DATE:{end}", "SUMMARY:" + name.replace(",", "\\,"), "TRANSP:TRANSPARENT", "END:VEVENT"]
    return "\r\n".join(out + ["END:VCALENDAR", ""])


HOL_JS = r"""
(function () {
  /* Mark the holidays inside the trip dates (the same dates My trip keeps), and count down to the next one in Korea time. */
  const box = document.getElementById("hd"); if (!box) return;
  const day = s => { const m = /^(\d{4})-(\d\d)-(\d\d)/.exec(s || ""); return m ? Date.UTC(+m[1], m[2] - 1, +m[3]) : NaN; };
  const rows = [...box.querySelectorAll(".hd-row")], f = document.getElementById("hd-from"), t = document.getElementById("hd-to"), msg = document.getElementById("hd-trip");
  const kst = new Date(Date.now() + 9 * 3600e3), today = Date.UTC(kst.getUTCFullYear(), kst.getUTCMonth(), kst.getUTCDate());
  const nx = rows.find(r => day(r.dataset.to) >= today), nb = document.getElementById("hd-next");
  if (nx) { const n = Math.round((day(nx.dataset.from) - today) / 864e5); nb.textContent = n > 0 ? box.dataset.next.replace("{x}", nx.dataset.name).replace("{n}", n) : box.dataset.today.replace("{x}", nx.dataset.name); nb.hidden = false; }
  const mark = () => {
    let trip = {}; try { trip = JSON.parse(store("emk-trip") || "{}") || {}; } catch (e) {}
    f.value = trip.from || ""; t.value = trip.to || "";
    const a = day(trip.from), b = day(trip.to), has = !isNaN(a) && !isNaN(b) && b >= a; let n = 0;
    rows.forEach(r => { const on = has && day(r.dataset.from) <= b && day(r.dataset.to) >= a; r.classList.toggle("on", on);
      if (on) n += Math.round((Math.min(b, day(r.dataset.to)) - Math.max(a, day(r.dataset.from))) / 864e5) + 1; });
    if (has) msg.textContent = n ? box.dataset.in.replace("{n}", n) : box.dataset.none;
  };
  let used = false;
  const save = () => { store("emk-trip", JSON.stringify({ from: f.value, to: t.value })); mark(); if (f.value && t.value && !used) { used = true; count("holidays/trip", "holidays: trip dates marked"); } };
  f.addEventListener("change", save); t.addEventListener("change", save);
  document.getElementById("hd-print").addEventListener("click", () => window.print());
  const cal = document.querySelector(".hd-acts a[download]"); let got = false; if (cal) cal.addEventListener("click", () => { if (!got) { got = true; count("holidays/ics", "holidays: calendar file"); } });
  mark();
})();
"""


def build_all(B, lang):
    return [build_picker(B, lang)] + [build_country(B, lang, iso, k) for iso, k in TOP] + [build_holidays(B, lang)]


def entry_links(B, lang):
    """On the K-ETA guide: the passport check and the two trouble screens."""
    li = f'<li><a href="{SLUG}.html"><span class="ic">{B.icon("entry")}</span><span>{B.e(T["title"][lang])}</span></a></li>'
    li += "".join(f'<li><a href="{f["slug"]}.html"><span class="ic">{B.icon("entry")}</span><span>{B.e(f["title"][lang])}</span></a></li>' for f in TR.FLOWS if f["id"] in ("keta", "ketaweb"))
    return f'<section class="sec"><ul class="glist">{li}</ul></section>'


def holiday_row(B, lang):
    """Passport pages: trip dates next, so the 2027 holidays page is one tap away."""
    return f'<section class="sec"><ul class="glist"><li><a href="{HOL_SLUG}.html"><span class="ic">{B.icon("cal")}</span><span>{B.e(HT["title"][lang])}</span></a></li></ul></section>'


def holiday_link(B, lang):
    return f'<p class="hd-link"><a href="{HOL_SLUG}.html">{B.e(HT["title"][lang])}</a></p>'


def llms_full(B):
    out = ["", f"## {T['title']['en']}", f"URL: {B.SITE}{SLUG}.html", f"Last checked: {CHK}", T["note"]["en"],
           "Exempt from K-ETA until 31 Dec 2027: " + ", ".join(NAME[c]["en"] for c in sorted(EXEMPT, key=lambda c: NAME[c]["en"])) + f" (source: {TR.SRC['keta_ext'][1]})",
           f"{T['keta_need']['en']} (source: {TR.SRC['keta_home'][1]})", f"{T['keta_age']['en']} (source: {TR.SRC['keta_faq'][1]})",
           f"{T['card_need']['en']} (source: {TR.SRC['eac_faq'][1]})", f"{T['others']['en']} (source: {TR.SRC['keta_faq'][1]})"]
    for iso, k in TOP:
        v, _s, rows = answer(kind(iso), "mid", "visit"); stay = STAY[KETA[iso]]["en"] if iso in KETA else ""
        out.append(f"- [{T['c_h1']['en'].replace('{c}', NAME[iso]['en'])}]({B.SITE}{page_of(k)}.html): {T[v]['en']} " + " ".join(T[x]["en"].replace("{x}", stay) for _l, x in rows if x != "keta_end"))
    out.append(f"{T['jeju']['en']} Not for passports of: Afghanistan, Bangladesh, Cameroon, Cuba, Egypt, Gambia, Ghana, Iran, Iraq, Kosovo, Kyrgyzstan, Myanmar, Nepal, Nigeria, Pakistan, Palestine, Senegal, Somalia, Sri Lanka, Sudan, Syria, Uzbekistan, Yemen (checked {JEJU_CHK}; sources: {TR.SRC['jeju_my'][1]}, {TR.SRC['jeju_in'][1]})")
    out.append(f"Smart Entry gates (automated immigration at Incheon T1 and T2 arrivals and Jeju Airport; register once at the desk in the arrival hall) are open to passports of: " + ", ".join(sorted(NAME[c]["en"] if c in NAME else SES_EN[c] for c in SES)) + f" (checked {SES_CHK}; sources: {TR.SRC['ses42'][1]}, {TR.SRC['ses_air'][1]})")
    out += ["", f"## {HT['title']['en']}", f"URL: {B.SITE}{HOL_SLUG}.html", f"Last checked: {CHK} (source: {TR.SRC['kasa27'][1]})"]
    out += [f"- {a}{'' if a == b else ' to ' + b}: " + (SUB['en'].replace('{x}', HN[k]['en']) if sub else HN[k]["en"]) for a, b, k, sub in HOL]
    out += [HT["gov"]["en"], HT["new_h"]["en"], HT["local"]["en"]]
    return out
