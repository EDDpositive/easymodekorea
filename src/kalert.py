"""Korean phone alerts page and the home "Right now" strip.

Every fact on the alert page comes from an official page in SRC and was compared with it on CHK.
The strip uses only data already on the site (trip dates on the phone, the 2027 holiday table), so it works offline."""
import datetime

import app_shell as A
import entry as EN
import moments as M
import trouble as TR
from moments_ui import checked, js_json
from trouble import t5

CHK = "2026-12-02"
SLUG = "korea-emergency-alert"
SK = "https://eng.safekorea.go.kr/safekorea-eng/acts/nacts/action-guide.do?&category={c}&actsHeaderTitle={k}&menuSn=1004"
SRC = {
    "en_alert": ("Korea.kr: alerts show key words in English (28 Feb 2024)", "https://www.korea.kr/news/policyNewsView.do?newsId=148926422"),
    "era22": ("MOIS: Emergency Ready App in 22 languages", "https://www.mois.go.kr/frt/bbs/type010/commonSelectBoardArticle.do?bbsId=BBSMSTR_000000000008&nttId=126836"),
    "sk_list": ("Safe Korea: recent alerts in English", "https://eng.safekorea.go.kr/safekorea-eng/ctim/cmsg/calamitySms.do?smsLang=en&menuSn=1005"),
    "sk_quake": ("Safe Korea: earthquake guide", SK.format(c="earthQuake", k="%EC%A7%80%EC%A7%84")),
    "sk_rain": ("Safe Korea: heavy rain guide", SK.format(c="heavyRain", k="%ED%98%B8%EC%9A%B0")),
    "sk_typhoon": ("Safe Korea: typhoon guide", SK.format(c="typhoon", k="%ED%83%9C%ED%92%8D")),
    "sk_heat": ("Safe Korea: heat wave guide", SK.format(c="heatWave", k="%ED%8F%AD%EC%97%BC")),
    "sk_cold": ("Safe Korea: cold wave guide", SK.format(c="coldWave", k="%ED%95%9C%ED%8C%8C")),
    "raid": ("Korea.kr: civil defence shelters", "https://www.korea.kr/news/policyNewsView.do?newsId=148970287"),
    "missing": ("Korea.kr: missing-person alerts", "https://m.korea.kr/special/policyCurationView.do?newsId=148897041"),
}
PLAY = "https://play.google.com/store/search?q=Emergency%20Ready%20App&c=apps"

T = {
    "title": t5("My phone screamed a Korean alert", "スマホが韓国語の警報で鳴った", "手機突然響起韓文警報", "手机突然响起韩文警报", "Điện thoại kêu inh ỏi một cảnh báo tiếng Hàn"),
    "lede": t5("Korea sends emergency alerts to every phone in the area, often with a loud alarm. Tap the alert you got to see what it means and what to do.",
               "韓国では緊急警報がその地域のすべてのスマホに届き、大きな警報音が鳴ることがあります。届いた警報をタップすると、意味と取るべき行動がわかります。",
               "韓國會把緊急警報發送到當地每一支手機，常伴隨很大的警報聲。點一下你收到的警報，看看它的意思和該怎麼做。",
               "韩国会把紧急警报发送到当地每一部手机，常伴有很响的警报声。点一下你收到的警报，看看它的意思和该怎么做。",
               "Hàn Quốc gửi cảnh báo khẩn cấp đến mọi điện thoại trong khu vực, thường kèm chuông báo rất to. Chạm vào loại cảnh báo bạn nhận được để biết ý nghĩa và cần làm gì."),
    "seo": t5("Korean emergency alert on your phone: what it means and what to do", "スマホに韓国の緊急警報:意味と取るべき行動", "手機收到韓國緊急警報:意思與該怎麼做",
              "手机收到韩国紧急警报:意思与该怎么做", "Cảnh báo khẩn cấp Hàn Quốc trên điện thoại: ý nghĩa và cần làm gì"),
    "desc": t5("Your phone in Korea blared an emergency alert in Korean. Tap the type (earthquake, heavy rain or typhoon, heat wave, cold wave, air raid, missing person) for what it means and what to do, from the official Safe Korea guides, and get the government app that shows alerts in 22 languages.",
               "韓国でスマホが韓国語の緊急警報で鳴ったら。種類(地震、豪雨・台風、猛暑、寒波、空襲、行方不明者)をタップすると、公式Safe Koreaの案内による意味と行動がわかります。22言語で警報を表示する政府アプリも紹介。",
               "在韓國手機突然響起韓文緊急警報？點選類型(地震、豪雨或颱風、酷暑、寒流、空襲、失蹤者)，依官方 Safe Korea 指南看它的意思與該怎麼做，並取得以 22 種語言顯示警報的政府 App。",
               "在韩国手机突然响起韩文紧急警报？点选类型(地震、暴雨或台风、酷暑、寒潮、空袭、失踪者)，依官方 Safe Korea 指南看它的意思与该怎么做，并获取以 22 种语言显示警报的政府 App。",
               "Điện thoại ở Hàn Quốc bỗng kêu một cảnh báo khẩn cấp bằng tiếng Hàn? Chạm vào loại (động đất, mưa lớn hoặc bão, nắng nóng, rét đậm, không kích, người mất tích) để biết ý nghĩa và cần làm gì theo hướng dẫn chính thức của Safe Korea, và tải ứng dụng của chính phủ hiển thị cảnh báo bằng 22 ngôn ngữ."),
    "type_h": t5("Which alert did you get?", "どの警報が届きましたか?", "你收到哪一種警報？", "你收到哪一种警报？", "Bạn nhận được cảnh báo nào?"),
    "look": t5("Look for one of these Korean words in the alert.", "警報の中にこの韓国語があるか見てください。", "在警報裡找找看有沒有這些韓文字。", "在警报里找找看有没有这些韩文字。", "Tìm một trong các từ tiếng Hàn này trong cảnh báo."),
    "kinds_h": t5("Why some alerts are so loud", "警報音が大きい警報があるのはなぜ", "為什麼有些警報特別大聲", "为什么有些警报特别响", "Vì sao có cảnh báo kêu rất to"),
    "app_h": t5("Alerts in your language", "あなたの言語で警報を受け取る", "用你的語言收警報", "用你的语言收警报", "Nhận cảnh báo bằng ngôn ngữ của bạn"),
    "app_t": t5("The Ministry of the Interior and Safety's Emergency Ready App shows disaster alerts, what to do and embassy contacts in 22 languages.",
                "行政安全部の「Emergency Ready App」は、災害警報、取るべき行動、大使館の連絡先を22言語で表示します。",
                "行政安全部的「Emergency Ready App」以 22 種語言顯示災害警報、應對方法和大使館聯絡資訊。",
                "行政安全部的“Emergency Ready App”以 22 种语言显示灾害警报、应对方法和大使馆联系方式。",
                "Ứng dụng Emergency Ready App của Bộ Hành chính và An toàn hiển thị cảnh báo thảm họa, cách xử lý và liên hệ đại sứ quán bằng 22 ngôn ngữ."),
    "play": t5("Get it on Google Play", "Google Playで入手", "在 Google Play 下載", "在 Google Play 下载", "Tải trên Google Play"),
    "ios": t5("iPhone: search “Emergency Ready” in the App Store.", "iPhone: App Storeで「Emergency Ready」を検索。", "iPhone:在 App Store 搜尋「Emergency Ready」。",
              "iPhone:在 App Store 搜索“Emergency Ready”。", "iPhone: tìm “Emergency Ready” trên App Store."),
    "list": t5("Recent alerts in English (Safe Korea)", "最近の警報を英語で見る(Safe Korea)", "用英文看最近的警報(Safe Korea)", "用英文看最近的警报(Safe Korea)",
               "Xem các cảnh báo gần đây bằng tiếng Anh (Safe Korea)"),
}

# What the three kinds mean, and the English key words. Source: en_alert.
KINDS = [
    t5("Korea has three levels. 위급재난문자, the highest, is for national emergencies such as an air raid. 긴급재난문자 is for natural and social disasters such as earthquakes and heavy rain. 안전안내문자 is a notice asking you to take care.",
       "韓国の警報は3段階です。最も高い위급재난문자は空襲など国家の非常事態、긴급재난문자は地震や豪雨などの自然・社会災害、안전안내문자は注意を呼びかけるお知らせです。",
       "韓國的警報分三級。最高的 위급재난문자 用於空襲等國家緊急狀況；긴급재난문자 用於地震、豪雨等自然與社會災害；안전안내문자 是提醒注意的通知。",
       "韩国的警报分三级。最高的 위급재난문자 用于空袭等国家紧急状况；긴급재난문자 用于地震、暴雨等自然与社会灾害；안전안내문자 是提醒注意的通知。",
       "Hàn Quốc có ba mức. 위급재난문자, mức cao nhất, dành cho tình trạng khẩn cấp quốc gia như không kích. 긴급재난문자 dành cho thiên tai và thảm họa xã hội như động đất, mưa lớn. 안전안내문자 là thông báo nhắc bạn cẩn thận."),
    t5("The first two ring with a loud alarm by default. Since an update announced on 28 February 2024, they also show the key facts in English, such as the disaster type ('Earthquake', 'Heavy rain', 'Hazmat') and 'M' for an earthquake's magnitude.",
       "上の2つは初期設定で大きな警報音が鳴ります。2024年2月28日に発表された改善で、災害の種類(「Earthquake」「Heavy rain」「Hazmat」)や地震の規模を示す「M」など、要点が英語でも表示されるようになりました。",
       "前兩種預設會發出很大的警報聲。依 2024 年 2 月 28 日公布的改善，它們也會用英文顯示重點，例如災害類型(「Earthquake」「Heavy rain」「Hazmat」)和表示地震規模的「M」。",
       "前两种默认会发出很响的警报声。依 2024 年 2 月 28 日公布的改进，它们也会用英文显示要点，例如灾害类型(“Earthquake”“Heavy rain”“Hazmat”)和表示地震震级的“M”。",
       "Hai loại đầu mặc định kêu chuông báo rất to. Từ cập nhật công bố ngày 28/2/2024, chúng còn hiện các thông tin chính bằng tiếng Anh, như loại thảm họa ('Earthquake', 'Heavy rain', 'Hazmat') và 'M' chỉ cường độ động đất."),
]

# (id, Korean word in the alert, name, what to do, source keys, call)
TYPES = [
    ("quake", "지진", t5("Earthquake", "地震", "地震", "地震", "Động đất"), [
        t5("While it shakes, get under a table and hold on to a leg.", "揺れている間はテーブルの下に入り、脚をしっかり持ちます。", "搖晃時躲到桌子底下，抓緊桌腳。", "摇晃时躲到桌子底下，抓紧桌腿。",
           "Khi đang rung, chui xuống gầm bàn và giữ chặt chân bàn."),
        t5("When it stops, turn off the gas and power, open the door to keep a way out, and leave by the stairs, not the lift. In a lift, press every floor and get off at the first one that opens.",
           "揺れが止まったらガスと電気を切り、ドアを開けて出口を確保し、エレベーターではなく階段で外へ。エレベーターの中なら全階のボタンを押し、最初に開いた階で降ります。",
           "停止搖晃後，關掉瓦斯和電源，打開門確保出口，走樓梯離開，不要搭電梯。若在電梯裡，按下所有樓層，在第一個開門的樓層下。",
           "停止摇晃后，关掉燃气和电源，打开门确保出口，走楼梯离开，不要坐电梯。若在电梯里，按下所有楼层，在第一个开门的楼层下。",
           "Khi hết rung, khóa ga và ngắt điện, mở cửa để giữ lối ra, rồi đi cầu thang bộ, không đi thang máy. Nếu đang trong thang máy, bấm hết các tầng và ra ở tầng đầu tiên cửa mở."),
        t5("Outside, cover your head with a bag or your hands, keep away from buildings and go to an open space such as a park. On the subway, hold a handle or pole and follow the instructions when the train stops. On the coast, go to high ground if a tsunami alert comes.",
           "屋外ではかばんや手で頭を守り、建物から離れて公園など広い場所へ。地下鉄では手すりやつり革につかまり、停車したら案内に従います。海辺では津波警報が出たら高い所へ。",
           "在戶外用包包或雙手護住頭，遠離建築物，到公園等空曠處。在地鐵上抓好拉環或扶桿，列車停下後依指示移動。在海邊若發布海嘯警報，就往高處去。",
           "在户外用包或双手护住头，远离建筑物，到公园等空旷处。在地铁上抓好拉环或扶杆，列车停下后按指示移动。在海边若发布海啸警报，就往高处去。",
           "Ở ngoài trời, che đầu bằng túi hoặc tay, tránh xa tòa nhà và đến nơi trống như công viên. Trên tàu điện ngầm, bám tay nắm hoặc cột và làm theo hướng dẫn khi tàu dừng. Ở bờ biển, lên chỗ cao khi có cảnh báo sóng thần."),
    ], ["sk_quake"], None),
    ("rain", "호우 · 태풍", t5("Heavy rain or typhoon", "豪雨・台風", "豪雨或颱風", "暴雨或台风", "Mưa lớn hoặc bão"), [
        t5("Stay off flooded roads, underpasses and bridges. Leave valleys, riversides, the coast, low ground and underground spaces.",
           "冠水した道路、地下車道、橋は通らないでください。渓谷、川辺、海辺、低地、地下空間からは離れます。",
           "不要走淹水的道路、地下道和橋。離開溪谷、河邊、海邊、低窪地和地下空間。", "不要走积水的道路、地下通道和桥。离开山谷、河边、海边、低洼地和地下空间。",
           "Tránh đường ngập, hầm chui và cầu. Rời khỏi thung lũng, bờ sông, bờ biển, vùng trũng và không gian dưới lòng đất."),
        t5("In a typhoon, stop hiking, camping, swimming and fishing and move to a safe place. Keep up with the news and the Emergency Ready App.",
           "台風のときは登山、キャンプ、海水浴、釣りをやめて安全な場所へ。ニュースやEmergency Ready Appで情報を確認します。",
           "颱風時停止登山、露營、游泳和釣魚，移到安全的地方。留意新聞和 Emergency Ready App 的消息。", "台风时停止登山、露营、游泳和钓鱼，转移到安全的地方。留意新闻和 Emergency Ready App 的消息。",
           "Khi có bão, dừng leo núi, cắm trại, bơi và câu cá, rồi đến nơi an toàn. Theo dõi tin tức và Emergency Ready App."),
    ], ["sk_rain", "sk_typhoon"], None),
    ("heat", "폭염", t5("Heat wave", "猛暑", "酷暑(熱浪)", "酷暑(热浪)", "Nắng nóng"), [
        t5("Avoid outdoor activities. If you must go out, wear a wide-brimmed hat and light clothes and carry water.", "屋外での活動は控えます。外出するならつばの広い帽子と軽い服で、水を持ちます。",
           "避免戶外活動。必須外出時戴寬簷帽、穿輕薄衣服並帶水。", "避免户外活动。必须外出时戴宽檐帽、穿轻薄衣服并带水。",
           "Hạn chế hoạt động ngoài trời. Nếu phải ra ngoài, đội mũ rộng vành, mặc đồ nhẹ và mang theo nước."),
        t5("Drink plenty of water and avoid caffeine and alcohol. Safe Korea's heat-wave page can find a cooling centre near you (Cooling Center).",
           "水をたくさん飲み、カフェインとアルコールは避けます。Safe Koreaの猛暑ページで近くのクーリングセンター(Cooling Center)を探せます。",
           "多喝水，避免咖啡因和酒精。Safe Korea 的酷暑頁面可以找附近的避暑中心(Cooling Center)。", "多喝水，避免咖啡因和酒精。Safe Korea 的酷暑页面可以找附近的避暑中心(Cooling Center)。",
           "Uống nhiều nước, tránh cà phê và rượu bia. Trang nắng nóng của Safe Korea có mục tìm điểm tránh nóng gần bạn (Cooling Center)."),
    ], ["sk_heat"], None),
    ("cold", "한파", t5("Cold wave", "寒波", "寒流", "寒潮", "Rét đậm (đợt lạnh)"), [
        t5("Avoid outdoor activities. Keep warm with a scarf, hat and gloves.", "屋外での活動は控えます。マフラー、帽子、手袋で暖かくします。", "避免戶外活動。用圍巾、帽子和手套保暖。",
           "避免户外活动。用围巾、帽子和手套保暖。", "Hạn chế hoạt động ngoài trời. Giữ ấm bằng khăn quàng, mũ và găng tay."),
    ], ["sk_cold"], None),
    ("raid", "민방공 · 공습", t5("Air raid or civil defence", "空襲・民間防衛", "空襲或民防", "空袭或民防", "Không kích hoặc phòng thủ dân sự"), [
        t5("Go to the nearest civil defence shelter or underground space, such as a subway station, an underground shopping area or an apartment's underground car park. Korea has about 17,000 of them.",
           "最寄りの民防衛待避所か地下空間へ。地下鉄駅、地下街、マンションの地下駐車場などです。韓国には約1万7000か所あります。",
           "前往最近的民防避難所或地下空間，例如地鐵站、地下街或公寓的地下停車場。韓國約有 1 萬 7000 處。",
           "前往最近的民防避难所或地下空间，例如地铁站、地下商业街或公寓的地下停车场。韩国约有 1.7 万处。",
           "Đến hầm trú ẩn phòng thủ dân sự hoặc không gian ngầm gần nhất, như ga tàu điện ngầm, khu mua sắm ngầm hay bãi đỗ xe ngầm của chung cư. Hàn Quốc có khoảng 17.000 nơi như vậy."),
        t5("Naver Map, KakaoMap and the Emergency Ready App show the shelters near you.", "Naver Map、KakaoMap、Emergency Ready Appで近くの待避所がわかります。",
           "Naver Map、KakaoMap 和 Emergency Ready App 會顯示附近的避難所。", "Naver Map、KakaoMap 和 Emergency Ready App 会显示附近的避难所。",
           "Naver Map, KakaoMap và Emergency Ready App hiển thị các hầm trú ẩn gần bạn."),
    ], ["raid"], None),
    ("missing", "실종", t5("Missing person", "行方不明者", "失蹤者", "失踪者", "Người mất tích"), [
        t5("Police send it to phones nearby to find a missing child under 18, a person with an intellectual, autistic or mental disability, or a person with dementia. It has a link with a photo.",
           "警察が、行方不明になった18歳未満の子ども、知的・自閉性・精神障害のある人、認知症の人を探すため、近くのスマホに送ります。写真のリンクが付いています。",
           "警方為尋找失蹤的未滿 18 歲兒童、智能、自閉或精神障礙者以及失智者，發送給附近的手機，並附有照片連結。",
           "警方为寻找失踪的未满 18 岁儿童、智力、自闭或精神障碍者以及失智者，发送给附近的手机，并附有照片链接。",
           "Cảnh sát gửi đến điện thoại ở gần để tìm trẻ dưới 18 tuổi, người khuyết tật trí tuệ, tự kỷ hoặc tâm thần, hay người mắc chứng sa sút trí tuệ bị mất tích. Có kèm đường dẫn có ảnh."),
        t5("If you saw the person, call 112.", "見かけたら112に電話してください。", "如果看到這個人，請撥 112。", "如果看到这个人，请拨 112。", "Nếu bạn thấy người này, hãy gọi 112."),
    ], ["missing"], "112"),
]


def links(B, keys):
    return ", ".join(f'<a href="{B.e(SRC[k][1])}" rel="noopener" target="_blank">{B.e(SRC[k][0])}</a>' for k in keys)


def src_line(B, lang, keys):
    return f'<p class="fact-src">{checked(B, lang, CHK)} {links(B, keys)}</p>'


def build_page(B, lang):
    """One tap per alert type: what it means, what to do, then the official app for alerts in the reader's language."""
    e = B.e; t = {k: v[lang] for k, v in T.items()}
    taps = ""
    for _id, ko, name, pts, src, call in TYPES:
        btn = (f'<p><a class="btn call-btn" href="tel:{call}">{A.IC["phone"]}<span>{e(TR.TX["call"][lang])} {call}</span></a></p>' if call else "")
        taps += (f'<details class="tap" id="a-{_id}"><summary>{e(name[lang])} · <span lang="ko">{e(ko)}</span></summary>'
                 + "".join(f"<p>{e(p[lang])}</p>" for p in pts) + btn + src_line(B, lang, src) + "</details>")
    kinds = "".join(f"<p>{e(p[lang])}</p>" for p in KINDS)
    inner = f"""<p class="hint">{e(t['lede'])}</p>
<section aria-labelledby="ka-h"><h2 id="ka-h" class="mc-h">{e(t['type_h'])}</h2><p class="hint">{e(t['look'])}</p>
<div class="sos-more">{taps}</div></section>
<section aria-labelledby="kk-h"><h2 id="kk-h" class="mc-h">{e(t['kinds_h'])}</h2><div class="sos-more ka-box">{kinds}{src_line(B, lang, ['en_alert'])}</div></section>
<section aria-labelledby="kp-h"><h2 id="kp-h" class="mc-h">{e(t['app_h'])}</h2><div class="sos-more ka-box"><p>{e(t['app_t'])}</p>
<p><a class="btn" href="{e(PLAY)}" rel="noopener" target="_blank">{e(t['play'])}</a></p><p>{e(t['ios'])}</p>
<p><a href="{e(SRC['sk_list'][1])}" rel="noopener" target="_blank">{e(t['list'])}</a></p>{src_line(B, lang, ['era22', 'sk_list'])}</div></section>
<ul class="glist"><li><a href="sos.html"><span class="ic">{A.IC['sos']}</span><span>{e(M.SOS['row'][lang])}</span></a></li><li><a href="help.html"><span class="ic">{A.IC['help']}</span><span>{e(A.T[lang]['help_title'])}</span></a></li></ul>"""
    L = B.LANGS[lang]; path = L["dir"] + SLUG + ".html"
    ld = {"@context": "https://schema.org", "@type": "WebPage", "@id": B.SITE + path, "url": B.SITE + path, "name": t["title"], "description": t["desc"], "inLanguage": L["html_lang"], "lastReviewed": CHK}
    return B.app_page(lang, SLUG, (t["title"], t["lede"]), t["seo"], t["desc"], inner, "help", ld=ld, back_to="help.html")


def help_row(B, lang):
    """The alert page as one more row in the help tab's list of situations."""
    return f'<li><a href="{SLUG}.html"><span class="ic">{A.IC["bell"]}</span><span>{B.e(T["title"][lang])}</span></a></li>'


def llms_full(B):
    out = ["", f"## {T['title']['en']}", f"URL: {B.SITE}{SLUG}.html", f"Last checked: {CHK}", "", KINDS[0]["en"], KINDS[1]["en"] + f" (source: {SRC['en_alert'][1]})"]
    for _id, ko, name, pts, src, _c in TYPES:
        out += ["", f"### {name['en']} ({ko})"] + [f"- {p['en']}" for p in pts] + [f"Source: " + "; ".join(SRC[k][1] for k in src)]
    return out + ["", T["app_t"]["en"] + f" (source: {SRC['era22'][1]})", f"{T['list']['en']}: {SRC['sk_list'][1]}"]


# ---- Home "Right now" strip ----
NOW = {
    "h": t5("Right now", "いま", "現在", "现在", "Lúc này"),
    "night": t5("Last trains soon: what to do if you miss it", "まもなく終電:逃したときは", "末班車快到了:錯過怎麼辦", "末班车快到了:错过怎么办", "Sắp hết tàu cuối: lỡ chuyến thì làm gì"),
    "hol": t5("Public holiday today: {x}. Government offices are closed, and some places may be too.", "今日は祝日:{x}。官公庁は休みで、休業する店や施設もあります。",
              "今天是國定假日:{x}。政府機關休息，部分地方也可能不開。", "今天是公共假日:{x}。政府机关休息，部分地方也可能不开门。",
              "Hôm nay là ngày lễ: {x}. Cơ quan nhà nước nghỉ, một số nơi khác cũng có thể đóng cửa."),
    "tm": t5("Leaving today: get your T-money balance back", "今日出国:T-moneyの残高を払い戻す", "今天離境:退還 T-money 餘額", "今天离境:退还 T-money 余额", "Về nước hôm nay: lấy lại tiền dư T-money"),
}


def holidays(lang):
    """{date: name} for the public holidays in the yearly table. Days inside a holiday alert window are left out:
    the alert box below already covers them with more detail."""
    D = datetime.date.fromisoformat; out = {}
    for a, b, k, sub in EN.HOL:
        name = EN.SUB[lang].replace("{x}", EN.HN[k][lang]) if sub else EN.HN[k][lang]
        for i in range((D(b) - D(a)).days + 1):
            d = (D(a) + datetime.timedelta(i)).isoformat()
            if not any(w["from"] <= d <= w["to"] for w in TR.ALERTS): out[d] = name
    return out



def now_strip(B, lang):
    """Rows for what matters at this hour; the script shows only the ones that apply. Tax refund on the leaving day is
    already in the trip box above, so it is not repeated here."""
    e = B.e; train = next(f for f in TR.FLOWS if f["slug"] == "missed-last-train-seoul")
    row = lambda k, href, ic, inner: f'<li data-now="{k}" hidden><a href="{href}"><span class="ic">{ic}</span>{inner}</a></li>'
    rows = (row("night", train["slug"] + ".html", B.icon("transit"), f"<span>{e(NOW['night'][lang])}</span>")
            + row("late", train["slug"] + ".html", B.icon("transit"), f"<span>{e(train['title'][lang])}</span>")
            + row("hol", EN.HOL_SLUG + ".html", B.icon("cal"), f'<span data-hol="{e(NOW["hol"][lang])}"></span>')
            + row("tm", "tmoney-subway-bus.html", B.icon("transit"), f"<span>{e(NOW['tm'][lang])}</span>"))
    return (f'<section class="now" id="now" aria-labelledby="now-h" hidden><h2 id="now-h" class="now-h">{e(NOW["h"][lang])}</h2><ul class="glist">{rows}</ul>'
            f'<script type="application/json" id="now-data">{js_json(holidays(lang))}</script></section>')


NOW_JS = r"""
(function () {
  /* "Right now": what matters at this hour in Korea, from data on the page, so it works offline.
     With trip dates on this phone it shows only during the trip; without them, only on a phone set to Korean time. */
  const box = document.getElementById("now"), J = document.getElementById("now-data"); if (!box || !J) return;
  const hol = JSON.parse(J.textContent), k = new Date(Date.now() + 9 * 3600e3), iso = k.toISOString().slice(0, 10), h = k.getUTCHours();
  let tr = {}, done = []; try { tr = JSON.parse(store("emk-trip") || "{}") || {}; done = JSON.parse(store("emk-days") || "[]"); } catch (e) {}
  if (!Array.isArray(done)) done = [];
  const ok = s => /^\d{4}-\d\d-\d\d$/.test(s || ""), has = ok(tr.from) && ok(tr.to) && tr.to >= tr.from;
  let tz = ""; try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone; } catch (e) {}
  const here = has ? iso >= tr.from && iso <= tr.to : tz === "Asia/Seoul";
  const on = { night: here && h === 23, late: here && h < 5, hol: here && !!hol[iso], tm: has && iso === tr.to && !done.includes("eve_tm") };
  let n = 0;
  box.querySelectorAll("[data-now]").forEach(li => { const v = on[li.dataset.now]; li.hidden = !v; if (v) n++; });
  if (on.hol) { const s = box.querySelector("[data-hol]"); s.textContent = s.dataset.hol.replace("{x}", hol[iso]); }
  box.hidden = !n;
})();
"""
