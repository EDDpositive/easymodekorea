"""Short-first layout content: home situation cards, the at-a-glance answer box on each guide,
and Korean names a visitor can copy. Long text stays in data.py and deep*.py; this file only
holds the short layer that sits on top of it.

AT rows are [label key, text, ISO date the fact was last checked]. Keep each under ~12 words.
COPY entries are [Korean text, {lang: what it is}].
Text for each language sits next to the English; zh-cn is converted from zh-tw at import.
"""
from t2s import t2s

UI = {
    "en": {"where": "Where", "cost": "Cost", "time": "Time", "note": "Good to know",
           "stamp": "Checked {date} · {src}", "say_h": "Show this to staff", "full": "Show full screen",
           "copy": "Copy", "copied": "Copied", "names_h": "Korean names to copy",
           "all": "All guides", "intro_h": "About this answer",
           "addr_h": "Your stay's address in Korean", "addr_ph": "Paste the Korean address from your booking", "addr_save": "Save on this phone", "addr_note": "🔒 Only on this phone", "src_short": "Source", "addr_edit": "Change",
           "cards_h": "What do you need right now?", "tool_h": "What works with your phone setup?",
           "offline": "Pages you open keep working offline. Add this site to your home screen for the trip.",
           "lede": "Short answers for visitors in Korea, each checked against an official source, with Korean you can show or copy."},
}

# Guides that show the saved stay address (taxi rides, deliveries, bag delivery, directions, emergencies).
ADDR_GUIDES = {"taxi", "airport", "gimpo", "delivery", "luggage", "maps", "health", "busan", "jeju"}

# Home page: situations a visitor is in, each linking to the guides that answer it.
CARDS = [
    ("landed", "entry", ["entry", "airport", "gimpo", "power", "residence"],
     {"en": ["Just landed", "Entry forms, getting from the airport into the city, plugs."]}),
    ("move", "transit", ["transit", "maps", "taxi", "ktx", "transitpass", "driving", "lost", "accident"],
     {"en": ["Getting around", "Subway and bus, maps that work, taxis, trains."]}),
    ("pay", "cash", ["cash", "bank", "transit", "transitpass", "pension"],
     {"en": ["Paying and cash", "ATMs that take foreign cards, topping up T-money."]}),
    ("phone", "data", ["data", "idcheck", "bank", "translate", "maps"],
     {"en": ["Phone and internet", "eSIM or SIM, Korean SMS codes, translation."]}),
    ("eat", "food-booking", ["food-booking", "delivery", "translate"],
     {"en": ["Eating", "Restaurant bookings and waitlists, food delivery."]}),
    ("shop", "shopping", ["shopping", "luggage"],
     {"en": ["Shopping and tax refund", "Tax-free at the till, storing or sending bags."]}),
    ("sick", "health", ["health", "insurance"],
     {"en": ["Sick or hurt", "Who to call, pharmacies, hospitals with English."]}),
    ("trips", "busan", ["busan", "jeju", "dmz", "krpass", "ktx"],
     {"en": ["Day trips", "Busan, Jeju, the DMZ, rail passes."]}),
    ("live", "residence", ["residence", "arclost", "mobilearc", "extend", "status", "reentry", "rent", "jeonse", "workchange", "wages", "injury", "pension", "trash", "parttime", "kiip", "minwage", "visitbook", "lendacct", "returnins", "phishing", "unemploy", "helplines", "dormfee", "topik27", "babystay"],
     {"en": ["Living in Korea", "Residence card, visa, housing deposit, work and pay."]}),
]

D17, D20, D30 = "2026-11-17", "2026-11-20", "2026-11-30"

AT = {
    "entry": [["where", {"en": "Official sites only: k-eta.go.kr and e-arrivalcard.go.kr"}, D20],
              ["cost", {"en": "K-ETA 10,000 won. The e-Arrival Card is free."}, D20],
              ["time", {"en": "e-Arrival Card: online from 72 hours before you land, or on paper before immigration"}, "2026-12-01"],
              ["note", {"en": "K-ETA exemption: to 31 Dec 2027 (official notice of 23 Nov 2026)"}, D30]],
    "data": [["where", {"en": "eSIM online before you fly, or a telecom counter at the airport"}, D17],
             ["note", {"en": "A data-only eSIM can't receive Korean SMS codes"}, D17]],
    "airport": [["where", {"en": "AREX train: follow the Train signs from arrivals"}, D17],
                ["time", {"en": "Express to Seoul Station: about 43 min (T1), 51 min (T2)"}, D17],
                ["cost", {"en": "Express 13,000 won; all-stop 4,750 (T1), 5,350 won (T2)"}, "2026-12-11"]],
    "gimpo": [["where", {"en": "Gimpo Airport station, a short walk from both terminals"}, D20],
              ["time", {"en": "AREX to Seoul Station: about 20 to 25 min"}, D20],
              ["note", {"en": "T-money works on AREX, Line 5 and Line 9"}, D20],
              ["cost", {"en": "AREX to Seoul Station: 1,750 won with a transport card"}, "2026-12-11"]],
    "power": [["note", {"en": "Type C and F sockets, 220 V, 60 Hz"}, D17],
              ["where", {"en": "Bring a Type C adapter; shops in Korea sell them too"}, D17]],
    "transit": [["where", {"en": "Buy T-money at convenience stores; top up with cash at stations"}, D17],
                ["cost", {"en": "Subway from 1,550 won by card, 1,650 won by single ticket"}, "2026-12-27"],
                ["note", {"en": "Refunding a small balance at a store costs 500 won"}, D20]],
    "transitpass": [["note", {"en": "Since 1 Oct 2026: Seoul subways and buses only"}, "2026-12-27"],
                    ["cost", {"en": "1 day 5,000 won to 7 days 20,000 won, plus a 3,000 won card"}, "2026-12-27"]],
    "maps": [["where", {"en": "Naver Map app, in English, Japanese or Chinese"}, D17],
             ["cost", {"en": "Free"}, D17]],
    "taxi": [["where", {"en": "k.ride or Uber app, or a taxi rank"}, D17],
             ["cost", {"en": "Seoul: from 4,800 won, plus 20% from 22:00 to 04:00 and 40% from 23:00 to 02:00"}, "2026-12-12"]],
    "ktx": [["where", {"en": "KORAIL's English website, with a foreign card"}, D17],
            ["time", {"en": "Seoul to Busan: from 2.5 hours, 54,400 won standard"}, "2026-12-11"],
            ["note", {"en": "Since 1 Sep 2026, all high-speed trains are sold as KTX"}, D17]],
    "busan": [["time", {"en": "KTX Seoul to Busan: about 2.5 hours, 54,400 won"}, "2026-12-11"],
              ["note", {"en": "K-Tour Pass: 15,000 won, coupons usable until 30 June 2027"}, "2026-12-27"],
              ["cost", {"en": "Express bus Seoul to Busan: about 4 hours, 29,100 to 56,200 won by day"}, "2026-12-27"]],
    "krpass": [["note", {"en": "Covers KORAIL trains, not AREX or the subway"}, D17],
               ["where", {"en": "You still book each seat after buying the pass"}, D17]],
    "dmz": [["where", {"en": "Guided tours only, booked in advance"}, D17],
            ["note", {"en": "Bring your physical passport on the day"}, D17]],
    "jeju": [["note", {"en": "A rental car needs an International Driving Permit"}, D17],
             ["where", {"en": "Most visitors fly in from Gimpo or Busan"}, D17]],
    "food-booking": [["where", {"en": "CatchTable Global app, or Naver with passport check"}, D17],
                     ["note", {"en": "Each restaurant sets its own deposit and cancellation rules"}, D20]],
    "delivery": [["where", {"en": "Baemin app, in English"}, D17],
                 ["note", {"en": "Takes a foreign phone number and foreign cards in Apple Pay"}, D17]],
    "translate": [["where", {"en": "Papago app: camera mode for menus and signs"}, D17],
                  ["cost", {"en": "Free"}, D17]],
    "shopping": [["where", {"en": "Stores with a TAX FREE sign; show your passport at the till"}, D17],
                 ["cost", {"en": "Purchases from 15,000 won qualify"}, "2026-12-12"]],
    "luggage": [["where", {"en": "Station lockers and staffed luggage counters"}, D17],
                ["cost", {"en": "Set by size and hours; shown on the locker screen and in the T-Locker app"}, D20]],
    "health": [["where", {"en": "Call 119 (ambulance, medical advice, nearest ER). 1330 interprets."}, D20],
               ["cost", {"en": "Calling 119 is free"}, D17],
               ["note", {"en": "Pharmacies have a 약 sign"}, D17]],
    "status": [["cost", {"en": "130,000 won in person, 114,000 won online (new card included)"}, "2026-12-18"], ["where", {"en": "HiKorea online, or the immigration office for where you live"}, "2026-12-18"], ["note", {"en": "Get permission before the new activity starts; 3 weeks to 3 months"}, "2026-12-18"]],
    "pension": [["cost", {"en": "What you paid plus interest; airport cash in foreign money only"}, "2026-12-18"], ["where", {"en": "Any National Pension office, within one month of your flight"}, "2026-12-18"], ["note", {"en": "Depends on your country or E-9/H-2 visa; claim within 5 years"}, "2026-12-18"]],
    "workchange": [["cost", {"en": "Job center: free; immigration permit: 99,000 won"}, "2026-12-18"], ["where", {"en": "Your job center first, then immigration or HiKorea"}, "2026-12-18"], ["note", {"en": "Apply within 1 month of leaving; find work within 3 months"}, "2026-12-18"]],
    "wages": [["cost", {"en": "Complaint: free; guarantee insurance pays up to 4 million won"}, "2026-12-18"], ["where", {"en": "Labor Portal online, or the labor office for your workplace"}, "2026-12-18"], ["note", {"en": "Owed wages? The duty to notify immigration is waived (since 6 Nov 2025)"}, "2026-12-18"]],
    "driving": [["time", {"en": "Visitors: International Driving Permit, valid 1 year from entry"}, "2026-12-18"], ["where", {"en": "Licence exchange: a driving licence test center (Korea Road Traffic Authority)"}, "2026-12-18"], ["note", {"en": "Home licence alone is not enough to drive"}, "2026-12-18"]],
    "rent": [["cost", {"en": "Fixed date stamp: 600 won; address report: free"}, "2026-12-18"], ["where", {"en": "The community center for the home"}, "2026-12-18"], ["note", {"en": "Do both on moving day; protection starts the next day"}, "2026-12-18"]],
    "jeonse": [["time", {"en": "Apply before half of the lease term has passed"}, "2026-12-18"], ["where", {"en": "A HUG branch or a partner bank, in person"}, "2026-12-18"], ["note", {"en": "Deposit cap: 700 million won (Seoul area), 500 million elsewhere"}, "2026-12-18"]],
    "arclost": [["cost", {"en": "35,000 won, plus passport and 1 photo"}, "2026-12-18"], ["where", {"en": "The immigration office for your area, by booking"}, "2026-12-18"], ["time", {"en": "About 2 to 3 weeks right now"}, "2026-12-18"]],
    "reentry": [["time", {"en": "Back within 1 year of leaving: no permit (F-5: 2 years)"}, "2026-12-18"], ["where", {"en": "Longer away: permit on HiKorea or at the office, before you leave"}, "2026-12-18"], ["note", {"en": "Not back in time: your registration can be cancelled"}, "2026-12-18"]],
    "mobilearc": [["where", {"en": "The Mobile ID app (Ministry of the Interior and Safety)"}, "2026-12-18"], ["note", {"en": "Phone in your own name; age 14 and over"}, "2026-12-18"], ["time", {"en": "Available since 10 January 2025"}, "2026-12-18"]],
    "injury": [["where", {"en": "KCOMWEL branch for your workplace's area, or online"}, "2026-12-18"], ["time", {"en": "Decision within 7 days of applying"}, "2026-12-18"], ["note", {"en": "Claim within 3 years; quitting doesn't end your right"}, "2026-12-18"]],
    "lost": [["where", {"en": "Subway: the lost & found center for that line"}, "2026-12-18"], ["time", {"en": "Weekdays 9 AM to 6 PM; kept there up to 7 days"}, "2026-12-18"], ["note", {"en": "Not sure where? Call 120 or the police on 182"}, "2026-12-18"]],
    "trash": [["where", {"en": "Standard trash bags: supermarket or convenience store"}, "2026-12-18"], ["time", {"en": "Put out after sunset, before midnight, on your district's day"}, "2026-12-18"], ["note", {"en": "Food waste and recyclables go apart from general trash"}, "2026-12-18"]],
    "parttime": [["where", {"en": "Permit first: your local immigration office"}, "2026-12-18"], ["time", {"en": "10 to 35 hours a week, by course and Korean level"}, "2026-12-18"], ["note", {"en": "No delivery riding, couriers or remote work"}, "2026-12-18"]],
    "kiip": [["where", {"en": "Apply on Socinet (socinet.go.kr)"}, "2026-12-18"], ["time", {"en": "Level test 38,000 won, or start at level 0 with no test"}, "2026-12-18"], ["note", {"en": "For residence card holders and new citizens"}, "2026-12-18"]],
    "accident": [["where", {"en": "Police 112, ambulance 119"}, "2026-12-18"], ["note", {"en": "Warning triangle: 100 m back by day, 200 m at night"}, "2026-12-18"], ["note", {"en": "Only cars damaged and road safe: no police report needed"}, "2026-12-18"]],
    "minwage": [["time", {"en": "From 1 Jan to 31 Dec 2027"}, "2026-12-20"], ["cost", {"en": "10,700 won an hour, 2,236,300 won a month (209 hours)"}, "2026-12-20"], ["note", {"en": "Probation: 90% for up to 3 months, only with a contract of 1 year or more"}, "2026-12-20"]],
    "visitbook": [["where", {"en": "HiKorea website or app, from tomorrow on"}, "2026-12-20"], ["time", {"en": "More than 5 minutes late: booking void"}, "2026-12-20"], ["note", {"en": "Cancel by the day before, not on the day"}, "2026-12-20"]],
    "lendacct": [["note", {"en": "Up to 5 years in prison or 30 million won fine"}, "2026-12-20"], ["note", {"en": "Up to 12 years of loan, card and account limits"}, "2026-12-20"], ["where", {"en": "Report account-trading ads: FSS 1332 (ext. 3)"}, "2026-12-20"]],
    "returnins": [["cost", {"en": "400,000 to 600,000 won, by nationality"}, "2026-12-20"], ["time", {"en": "Claim 1 month to 7 days before your flight"}, "2026-12-20"], ["note", {"en": "Claim within 3 years, even after leaving"}, "2026-12-20"]],
    "phishing": [["where", {"en": "Bank call center, police 112, FSS 1332"}, "2026-12-20"], ["time", {"en": "Damage relief form within 3 business days"}, "2026-12-20"], ["note", {"en": "Refund: 2-month notice, then decided within 14 days"}, "2026-12-20"]],
    "unemploy": [["note", {"en": "F-2, F-5, F-6 automatic; other work visas only if they applied"}, "2026-12-20"], ["time", {"en": "180 insured days in the 18 months before leaving"}, "2026-12-20"], ["where", {"en": "Job center near your home, within 12 months"}, "2026-12-20"]],
    "helplines": [["where", {"en": "1345 immigration, Danuri 1577-1366"}, "2026-12-20"], ["time", {"en": "1345 weekdays 09:00 to 22:00; Danuri 24 hours"}, "2026-12-20"], ["note", {"en": "From abroad: +82-2-1345"}, "2026-12-20"]],
    "dormfee": [["cost", {"en": "Agreed on real local rent; no fixed % cap since 27 Nov 2023"}, "2026-12-20"], ["note", {"en": "Signed consent form; shown on every payslip"}, "2026-12-20"], ["time", {"en": "Illegal temporary buildings banned from June 2027"}, "2026-12-20"]],
    "topik27": [["time", {"en": "Register one week, about 2 months before"}, "2026-12-20"], ["cost", {"en": "40,000 to 95,000 won in Korea"}, "2026-12-20"], ["note", {"en": "Original ID only, no mobile ID"}, "2026-12-20"]],
    "babystay": [["time", {"en": "Within 90 days of birth"}, "2026-12-20"], ["where", {"en": "Local immigration office, HiKorea booking"}, "2026-12-20"], ["cost", {"en": "80,000 won listed for F-2/F-5"}, "2026-12-20"]],
    "extend": [["cost", {"en": "60,000 won in person, 50,000 won online (F-6: 30,000 won)"}, "2026-12-18"], ["where", {"en": "HiKorea online, or the immigration office for where you live"}, "2026-12-18"], ["note", {"en": "Apply from 4 months before your stay ends; about 10 days to process"}, "2026-12-18"]],
    "residence": [["cost", {"en": "Fee 35,000 won. Reporting a new address is free"}, "2026-12-18"], ["where", {"en": "The immigration office for where you live, within 90 days of arrival"}, "2026-12-18"], ["note", {"en": "Moved? Report the new address within 15 days"}, "2026-12-18"]],
    "insurance": [["cost", {"en": "Students (D-2) in 2026: 79,320 won a month. Others: by income and assets, at least the national average"}, "2026-12-18"], ["where", {"en": "Automatic after 6 months in Korea; workers join through their employer"}, "2026-12-18"], ["note", {"en": "Pay by the 25th for next month. Unpaid premiums stop your cover and hurt visa extensions"}, "2026-12-18"]],
    "idcheck": [["note", {"en": "PASS needs a phone line in your own name, opened with a residence card"}, "2026-12-17"], ["where", {"en": "A carrier store with your ARC. KT also sells prepaid lines on a passport"}, "2026-12-17"], ["note", {"en": "KT page: at least 90 days left on your visa; one prepaid and one postpaid line per person. Stores may allow fewer"}, "2026-12-18"]],
    "bank": [["cost", {"en": "Limited account: 1 million won a day by app or ATM, 3 million won at the counter"}, "2026-12-17"], ["where", {"en": "A bank branch with your ARC and passport, or the Toss Bank, KakaoBank and K Bank apps"}, "2026-12-17"], ["note", {"en": "Get a Korean number first: KT prepaid needs only a passport"}, "2026-12-17"]],
    "cash": [["where", {"en": "ATMs marked Global, and convenience stores such as CU, GS25, 7-Eleven"}, D17],
             ["cost", {"en": "A machine fee plus your bank's fee. Choose KRW, not your currency."}, D17]],
}

COPY = {
    "airport": [["인천국제공항 제1여객터미널", {"en": "Incheon Airport Terminal 1"}], ["인천국제공항 제2여객터미널", {"en": "Incheon Airport Terminal 2"}], ["서울역", {"en": "Seoul Station"}]],
    "gimpo": [["김포공항역", {"en": "Gimpo Airport station"}], ["김포공항 국제선", {"en": "Gimpo international terminal"}]],
    "taxi": [["택시 승차장", {"en": "Taxi rank"}]],
    "transit": [["티머니", {"en": "T-money"}], ["교통카드 충전", {"en": "Transit card top-up"}]],
    "transitpass": [["기후동행카드", {"en": "Climate Card"}]],
    "maps": [["네이버 지도", {"en": "Naver Map"}]],
    "entry": [["전자도착카드", {"en": "e-Arrival Card"}]],
    "data": [["유심", {"en": "SIM card"}], ["데이터 로밍", {"en": "Data roaming"}]],
    "status": [["체류자격 변경허가", {"en": "Change of status of stay"}], ["체류자격", {"en": "Status of stay"}], ["외국인종합안내센터", {"en": "Immigration Contact Center"}], ["외국인등록증 재발급", {"en": "Residence card reissue"}]],
    "pension": [["반환일시금", {"en": "Lump-sum refund"}], ["국민연금공단", {"en": "National Pension Service"}], ["공항지급 서비스", {"en": "Airport payment service"}], ["1개월 이내 출국예정 증명", {"en": "Proof of departure within one month"}]],
    "workchange": [["사업장 변경신청", {"en": "Workplace change application"}], ["고용센터", {"en": "Job center"}], ["근무처변경허가", {"en": "Workplace change permit"}], ["임금체불", {"en": "Unpaid wages"}]],
    "wages": [["임금체불 진정", {"en": "Unpaid wage complaint"}], ["체불임금등·사업주 확인서", {"en": "Confirmation of unpaid wages"}], ["임금체불 보증보험", {"en": "Wage guarantee insurance"}], ["출국만기보험", {"en": "Departure guarantee insurance"}]],
    "driving": [["외국면허 교환발급", {"en": "Foreign licence exchange"}], ["국제운전면허증", {"en": "International Driving Permit"}], ["운전면허시험장", {"en": "Driving licence test center"}], ["적성검사", {"en": "Physical check (aptitude test)"}]],
    "rent": [["확정일자", {"en": "Fixed date stamp"}], ["체류지 변경신고", {"en": "Change of address report"}], ["등기사항증명서", {"en": "Registry certificate"}], ["보증금", {"en": "Deposit"}]],
    "jeonse": [["전세보증금반환보증", {"en": "Jeonse deposit return guarantee"}], ["주택도시보증공사(HUG)", {"en": "Housing and Urban Guarantee Corporation"}], ["전입세대확인서", {"en": "Certificate of residents at the address"}], ["선순위채권", {"en": "Earlier mortgage"}]],
    "arclost": [["분실", {"en": "Lost"}], ["훼손", {"en": "Damaged"}], ["방문 예약", {"en": "Visit booking"}], ["천연색 사진(3.5×4.5cm)", {"en": "Color photo (3.5 x 4.5 cm)"}]],
    "reentry": [["재입국허가", {"en": "Re-entry permit"}], ["재입국허가 면제", {"en": "Re-entry permit exemption"}], ["잔여 체류기간", {"en": "Remaining period of stay"}], ["외국인등록 말소", {"en": "Cancellation of foreigner registration"}]],
    "mobilearc": [["모바일 외국인등록증", {"en": "Mobile residence card"}], ["모바일 신분증 앱", {"en": "Mobile ID app"}], ["IC 외국인등록증", {"en": "Residence card with an IC chip"}], ["본인 명의 스마트폰", {"en": "Smartphone in your own name"}]],
    "injury": [["산재보험", {"en": "Industrial accident insurance"}], ["근로복지공단", {"en": "Korea Workers' Compensation and Welfare Service"}], ["요양급여신청서", {"en": "Medical care benefit application"}], ["초진소견서", {"en": "First-visit medical opinion"}]],
    "lost": [["유실물센터", {"en": "Lost & found center"}], ["분실물", {"en": "Lost item"}], ["호선", {"en": "Subway line"}], ["열차 번호", {"en": "Train number"}]],
    "trash": [["종량제 봉투", {"en": "Standard trash bag"}], ["음식물 쓰레기", {"en": "Food waste"}], ["재활용품", {"en": "Recyclables"}], ["분리수거", {"en": "Sorting recyclables"}]],
    "parttime": [["시간제 취업", {"en": "Part-time work"}], ["체류자격 외 활동허가", {"en": "Permit for activities outside your status"}], ["유학생 담당자", {"en": "International student officer"}], ["한국어능력시험", {"en": "TOPIK (Korean test)"}]],
    "kiip": [["사회통합프로그램", {"en": "Korea Immigration and Integration Program (KIIP)"}], ["사전평가", {"en": "Level test"}], ["단계배정", {"en": "Level placement"}], ["한국사회이해", {"en": "Understanding Korean Society"}]],
    "accident": [["교통사고", {"en": "Traffic accident"}], ["경찰 신고", {"en": "Police report"}], ["구급차", {"en": "Ambulance"}], ["목격자", {"en": "Witness"}]],
    "minwage": [["최저임금", {"en": "Minimum wage"}], ["시급", {"en": "Hourly wage"}], ["월급", {"en": "Monthly pay"}], ["수습", {"en": "Probation"}]],
    "visitbook": [["방문 예약", {"en": "Visit reservation"}], ["예약 접수증", {"en": "Reservation slip"}], ["출입국·외국인청", {"en": "Immigration office"}], ["하이코리아", {"en": "HiKorea"}]],
    "lendacct": [["통장 양도", {"en": "Account handover"}], ["대포통장", {"en": "Mule account"}], ["보안카드", {"en": "Security card"}], ["비밀번호", {"en": "Password"}]],
    "returnins": [["귀국비용보험", {"en": "Return cost insurance"}], ["출국만기보험", {"en": "Departure guarantee insurance"}], ["출국예정신고", {"en": "Departure notice"}], ["고용센터", {"en": "Job center"}]],
    "phishing": [["보이스피싱", {"en": "Voice phishing"}], ["지급정지", {"en": "Payment stop"}], ["피해구제신청", {"en": "Damage relief request"}], ["사건사고사실확인원", {"en": "Incident report"}]],
    "unemploy": [["고용보험", {"en": "Employment insurance"}], ["실업급여", {"en": "Unemployment benefit"}], ["구직급여", {"en": "Job-seeking benefit"}], ["고용센터", {"en": "Job center"}]],
    "helplines": [["외국인종합안내센터", {"en": "Immigration Contact Center"}], ["다누리콜센터", {"en": "Danuri Call Center"}], ["통역", {"en": "Interpreter"}], ["상담", {"en": "Counseling"}]],
    "dormfee": [["숙소비", {"en": "Housing fee"}], ["공제 동의서", {"en": "Deduction consent form"}], ["임대차계약서", {"en": "Lease contract"}], ["급여명세서", {"en": "Payslip"}]],
    "topik27": [["한국어능력시험", {"en": "Korean language proficiency test"}], ["원서 접수기간", {"en": "Registration period"}], ["시험일", {"en": "Test date"}], ["성적 발표", {"en": "Result announcement"}]],
    "babystay": [["체류자격 부여", {"en": "Grant of stay status"}], ["출생", {"en": "Birth"}], ["방문동거(F-1)", {"en": "Visiting cohabitation (F-1)"}], ["방문 예약", {"en": "Visit reservation"}]],
    "extend": [["체류기간 연장허가", {"en": "Extension of sojourn period"}], ["체류지 입증서류", {"en": "Proof of address"}], ["하이코리아 전자민원", {"en": "HiKorea e-application"}], ["고용계약서", {"en": "Employment contract"}]],
    "residence": [["외국인등록", {"en": "Alien registration"}], ["체류지 변경신고", {"en": "Report of change of address"}], ["통합신청서", {"en": "Integrated application form"}], ["출입국·외국인청", {"en": "Immigration office"}]],
    "insurance": [["국민건강보험", {"en": "National Health Insurance"}], ["지역가입자", {"en": "Self-employed (local) insured"}], ["직장가입자", {"en": "Workplace insured"}], ["보험료", {"en": "Insurance premium"}]],
    "idcheck": [["본인인증", {"en": "Identity verification"}], ["선불폰", {"en": "Prepaid phone"}], ["후불 요금제", {"en": "Postpaid plan"}], ["안면인증", {"en": "Face check"}]],
    "bank": [["외국인등록증", {"en": "Residence card (ARC)"}], ["한도제한계좌", {"en": "Limited account"}], ["재직증명서", {"en": "Employment certificate"}], ["재학증명서", {"en": "Certificate of enrollment"}]],
    "cash": [["글로벌 ATM", {"en": "Global ATM"}], ["환전소", {"en": "Currency exchange"}]],
    "power": [["여행용 어댑터", {"en": "Travel plug adapter"}]],
    "ktx": [["서울역", {"en": "Seoul Station"}], ["부산역", {"en": "Busan Station"}]],
    "busan": [["부산역", {"en": "Busan Station"}], ["해운대", {"en": "Haeundae"}]],
    "krpass": [["코레일", {"en": "KORAIL"}]],
    "dmz": [["임진각", {"en": "Imjingak"}], ["판문점", {"en": "Panmunjom (JSA)"}]],
    "jeju": [["제주국제공항", {"en": "Jeju Airport"}], ["국제운전면허증", {"en": "International Driving Permit"}]],
    "food-booking": [["캐치테이블", {"en": "CatchTable"}], ["웨이팅", {"en": "Waitlist"}]],
    "delivery": [["배달의민족", {"en": "Baemin"}]],
    "translate": [["파파고", {"en": "Papago"}]],
    "shopping": [["택스 리펀드", {"en": "Tax refund"}], ["올리브영", {"en": "Olive Young"}]],
    "luggage": [["물품보관함", {"en": "Lockers"}], ["짐 보관", {"en": "Luggage storage"}]],
    "health": [["약국", {"en": "Pharmacy"}], ["응급실", {"en": "Emergency room"}]],
}

try:
    import layout_i18n  # noqa: F401  (ja, zh-tw, vi text, added after the English layout settled)
except ImportError:
    pass


def _cn(m):
    if "zh-tw" in m and "zh-cn" not in m: m["zh-cn"] = t2s(m["zh-tw"])


if "zh-tw" in UI: UI["zh-cn"] = {k: t2s(v) for k, v in UI["zh-tw"].items()}
for _, _, _, m in CARDS:
    if "zh-tw" in m: m["zh-cn"] = [t2s(s) for s in m["zh-tw"]]
for rows in AT.values():
    for r in rows: _cn(r[1])
for rows in COPY.values():
    for r in rows: _cn(r[1])


def tx(m, lang):
    """Text for lang, falling back to English (the build warns when it falls back)."""
    if lang in m: return m[lang]
    MISSING.add(lang)
    return m["en"]


MISSING = set()
