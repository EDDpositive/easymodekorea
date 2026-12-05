"""Makes the app icons, the phone screenshots and the Play feature graphic.

Run from the repo root after a build:  python tools/make_store_assets.py  [en ja zh-tw zh-cn vi]  (default: all five)
Needs Pillow and Microsoft Edge or Chrome (driven headless by tools/cdp.py; it starts its own local server).
Icons are drawn here, so they can be rebuilt without any design tool.
"""
import os, shutil, sys, time, urllib.parse
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(__file__))
import cdp  # noqa: E402

ROOT = os.path.join(os.path.dirname(__file__), "..")
BLUE, RED, AMBER, TEAL, WHITE = "#2336e8", "#c62828", "#b45309", "#0f766e", "#ffffff"

def out(rel):
    p = os.path.abspath(os.path.join(ROOT, rel)); os.makedirs(os.path.dirname(p), exist_ok=True); return p


def shortcut(name, bg, draw_glyph):
    """96px launcher shortcut icon: a coloured disc with a white glyph, drawn at 4x and scaled down."""
    s = 384; im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([0, 0, s - 1, s - 1], fill=bg); draw_glyph(d, s)
    im.resize((96, 96), Image.LANCZOS).save(out(name), optimize=True)


def glyph_sos(d, s):
    """A siren: dome, base and three rays."""
    d.pieslice([110, 120, 274, 320], 180, 360, fill=WHITE); d.rectangle([110, 218, 274, 244], fill=WHITE)
    d.rounded_rectangle([84, 252, 300, 292], 12, fill=WHITE)
    for x0, y0, x1, y1 in ((192, 62, 192, 98), (98, 98, 124, 124), (286, 98, 260, 124)): d.line([x0, y0, x1, y1], fill=WHITE, width=18)


def glyph_refused(d, s):
    """A bank card with a cross on it."""
    d.rounded_rectangle([76, 112, 308, 272], 26, fill=WHITE); d.rectangle([76, 144, 308, 172], fill=AMBER)
    d.line([160, 194, 224, 252], fill=AMBER, width=18); d.line([224, 194, 160, 252], fill=AMBER, width=18)


def glyph_card(d, s):
    """A fork and a knife."""
    for x in (108, 138, 168): d.rounded_rectangle([x, 80, x + 16, 176], 8, fill=WHITE)
    d.rounded_rectangle([108, 152, 184, 190], 18, fill=WHITE); d.rounded_rectangle([135, 176, 157, 304], 11, fill=WHITE)
    d.pieslice([220, 80, 300, 276], 180, 270, fill=WHITE); d.rectangle([238, 86, 260, 304], fill=WHITE); d.rounded_rectangle([238, 280, 260, 310], 11, fill=WHITE)


def glyph_trip(d, s):
    d.polygon([(124, 88), (260, 88), (260, 300), (192, 250), (124, 300)], fill=WHITE)


def icons():
    shutil.copyfile(os.path.join(ROOT, "icon-512.png"), out("icon-maskable-512.png"))  # the mark already sits inside the safe zone
    shortcut("shortcut-sos.png", RED, glyph_sos); shortcut("shortcut-refused.png", AMBER, glyph_refused); shortcut("shortcut-card.png", TEAL, glyph_card); shortcut("shortcut-trip.png", BLUE, glyph_trip)


# Captions for the framed Play screenshots (store/screenshots/). *words* are drawn in yellow. Each claim is something
# the app really does; keep them in step with store/listing.md.
FRAMES = [("sos", "No data? *Say where you are*", "The rescue code, worked out on your phone"),
          ("food", "Staff *tap the answer*, you read it", "My food card: make it once, use it offline"),
          ("refused", "Refused? *Three taps* to the next step", "Restaurant, taxi, KTX, ATM, app sign-up and more"),
          ("trip", "Each day, *only what matters*", "Tax refund before the bag goes, with reminders"),
          ("list", "Which Korean apps *work with your phone*", "A status for your phone on every guide"),
          ("ready", "Your plan *before the flight*, in one minute", "Taps only. Saved on your phone"),
          ("guide", "Short answers, *checked and dated*", "Each fact shows the day it was checked"),
          ("show", "Show a driver *in big Korean*", "Full screen, even offline")]

# The same eight captions for the other Play listings, in FRAMES order, shot from that language's pages (site folder = key).
# Play language tags: ja-JP, zh-TW, zh-CN, vi. Wording follows each listing in store/listing.md.
FRAMES_I18N = {
    "ja": [("通信なしでも*居場所を伝える*", "救助用の地点番号をスマホの中で計算"),
           ("スタッフが*答えを押す*、あなたは読むだけ", "食事カード:一度作ればオフラインでも"),
           ("断られたら*3タップ*で次の一手", "飲食店、タクシー、KTX、ATM、アプリ登録など"),
           ("その日に*やることだけ*", "荷物を預ける前に免税手続き、通知つき"),
           ("*あなたのスマホで使える*韓国アプリ", "どのガイドにもスマホ別の状況"),
           ("出発前の準備を*1分で*", "タップだけ。スマホの中に保存"),
           ("短い答えを*確認日つきで*", "事実ごとに確認した日を表示"),
           ("運転手さんに*大きな韓国語*で見せる", "全画面、オフラインでも")],
    "zh-tw": [("沒有網路?*也能說出你在哪*", "救援用的位置編號,在手機裡算出"),
              ("店員*點一下回答*,你直接看懂", "我的飲食卡:做一次,離線也能用"),
              ("被拒絕?*點三下*知道下一步", "餐廳、計程車、KTX、ATM、App註冊等"),
              ("每一天,*只看當天要做的事*", "託運行李前先辦退稅,還有提醒"),
              ("韓國App,*你的手機能用嗎?*", "每篇指南都標出你手機的狀況"),
              ("出發前的準備,*一分鐘*搞定", "只要點選,存在你的手機裡"),
              ("簡短的答案,*附確認日期*", "每項資訊都標出確認的日子"),
              ("給司機看*大字韓文*", "全螢幕,離線也能用")],
    "zh-cn": [("没有网络?*也能说出你在哪*", "救援用的位置编号,在手机里算出"),
              ("店员*点一下回答*,你直接看懂", "我的饮食卡:做一次,离线也能用"),
              ("被拒绝?*点三下*知道下一步", "餐厅、出租车、KTX、ATM、App注册等"),
              ("每一天,*只看当天要做的事*", "托运行李前先办退税,还有提醒"),
              ("韩国App,*你的手机能用吗?*", "每篇指南都标出你手机的情况"),
              ("出发前的准备,*一分钟*搞定", "只需点选,存在你的手机里"),
              ("简短的答案,*附确认日期*", "每项信息都标出确认的日子"),
              ("给司机看*大字韩文*", "全屏,离线也能用")],
    "vi": [("Không có mạng? *Vẫn báo được vị trí*", "Mã cứu hộ, tính ngay trên điện thoại"),
           ("Nhân viên *chạm câu trả lời*, bạn chỉ cần đọc", "Thẻ ăn uống: làm một lần, dùng không cần mạng"),
           ("Bị từ chối? *3 lần chạm* ra bước tiếp theo", "Nhà hàng, taxi, KTX, ATM, đăng ký ứng dụng…"),
           ("Mỗi ngày, *chỉ việc cần làm*", "Hoàn thuế trước khi ký gửi hành lý, có nhắc nhở"),
           ("Ứng dụng Hàn nào *dùng được trên điện thoại bạn*", "Mỗi cẩm nang ghi tình trạng cho điện thoại của bạn"),
           ("Chuẩn bị *trước chuyến bay* trong một phút", "Chỉ cần chạm. Lưu trên điện thoại"),
           ("Trả lời ngắn, *có ngày kiểm tra*", "Mỗi thông tin ghi ngày đã kiểm tra"),
           ("Cho tài xế xem *chữ Hàn cỡ lớn*", "Toàn màn hình, cả khi không có mạng")]}
assert all(len(v) == len(FRAMES) for v in FRAMES_I18N.values())

# Feature graphic words per listing: heading (| = line break), line under it, card label, "staff tap, you read", the staff answer as the app shows it.
FEATURE_I18N = {
    "ja": ("韓国旅行を、|イージーモードで。", "断られた、迷った、おなかが空いた?SOS、食事カード、次の一手。オフラインで使えます。", "スタッフに見せる", "スタッフが押した答え:", "抜くことができます"),
    "zh-tw": ("韓國旅行,|切換簡單模式。", "被拒絕、迷路、肚子餓?SOS、飲食卡和下一步。離線也能用。", "給店員看", "店員點選,你看懂:", "可以不放"),
    "zh-cn": ("韩国旅行,|切换简单模式。", "被拒绝、迷路、肚子饿?SOS、饮食卡和下一步。离线也能用。", "给店员看", "店员点选,你看懂:", "可以不放"),
    "vi": ("Du lịch Hàn Quốc|ở chế độ Easy Mode.", "Bị từ chối, lạc đường hay đói bụng? SOS, thẻ ăn uống và bước tiếp theo. Dùng không cần mạng.", "Cho nhân viên xem", "Nhân viên chạm. Bạn đọc:", "Có thể bỏ ra")}


def screenshots(langs):
    """Phone screenshots at 360x640 drawn at 3x (1080x1920, the 9:16 size Play recommends), light theme.
    English plain screens go to shots/ (the web install prompt uses them); other languages' plain screens to _raw/ (not committed)."""
    srv = cdp.Server(os.path.abspath(ROOT)); b = cdp.Browser(360, 640, 3, "light")
    try:
        b.cmd("Browser.grantPermissions", origin=srv.url.rstrip("/"), permissions=["geolocation"])
        b.cmd("Emulation.setGeolocationOverride", latitude=35.33697, longitude=127.73053, accuracy=8)
        for lang in langs: shoot(b, srv, lang)
        b.cmd("Emulation.setDeviceMetricsOverride", width=1024, height=500, deviceScaleFactor=1, mobile=False)
        for lang in langs:  # store/feature-graphic.png for English, store/feature-graphic-<lang>.png for the other listings
            q, rel = ("", "store/feature-graphic.png") if lang == "en" else ("?" + urllib.parse.urlencode({**dict(zip("hpsrb", FEATURE_I18N[lang])), "lang": lang}), f"store/feature-graphic-{lang}.png")
            b.go(srv.url + "store/feature.html" + q, wait=2.5); b.shot(out(rel)); flatten(rel)
        # Play listing screenshots: the same screens in a phone frame under a one-line benefit, as top travel apps do.
        b.cmd("Emulation.setDeviceMetricsOverride", width=1080, height=1920, deviceScaleFactor=1, mobile=False)
        for lang in langs:
            caps = FRAMES if lang == "en" else [(n, *c) for (n, _t, _s), c in zip(FRAMES, FRAMES_I18N[lang])]
            raw, dest = ("../shots", "store/screenshots") if lang == "en" else (f"../_raw/{lang}", f"store/screenshots/{lang}")
            for n, (name, t, s) in enumerate(caps, 1):
                b.go(srv.url + "store/frame.html?" + urllib.parse.urlencode({"img": f"{raw}/{name}.png", "t": t, "s": s, "lang": lang}), wait=2.0)
                rel = f"{dest}/{n}-{name}.png"; b.shot(out(rel)); flatten(rel)
    finally:
        b.close(); srv.stop()


def shoot(b, srv, lang):
    """The nine plain screens in one language."""
    pre, raw = ("", "shots") if lang == "en" else (lang + "/", f"_raw/{lang}")
    plan = f"wik-plan-{lang}-visitor-ios"
    day = "(n => { const t = new Date(Date.now() + n * 864e5); return t.getFullYear() + '-' + String(t.getMonth() + 1).padStart(2, '0') + '-' + String(t.getDate()).padStart(2, '0'); })"
    for page, name, after in (("", "home", ""), ("ready.html", "ready", ""), ("taxi.html", "guide", ""), ("taxi.html", "show", "document.querySelector('[data-show]').click()"),
                              ("sos.html", "sos", "document.getElementById('sos-find').click()"),
                              ("my-card.html", "food", "['peanut', 'shrimp'].forEach(i => document.querySelector('[data-id=' + i + ']').click()); document.getElementById('mc-food').click(); document.querySelectorAll('#ans-btns .ans')[2].click()"),
                              ("refused.html#eat/card", "refused", ""), ("saved.html", "trip", ""),
                              ("", "list", "document.querySelector('#jump [data-go=move]').click()")):
        url = srv.url + pre + page
        if name == "trip": b.js(f"localStorage.setItem('emk-trip', JSON.stringify({{from: {day}(-7), to: {day}(0)}}))")
        b.go(url)
        if not page:  # keep the install prompt out of the pictures
            b.js("localStorage.setItem('emk-install-no', String(Date.now())); localStorage.setItem('emk-ready', '1')"); b.go(url)
        if name == "ready":  # a finished check with some steps ticked, as a traveler would see it a week before the flight
            b.js("localStorage.setItem('emk-rc', JSON.stringify({p: 'visitor', dev: 'ios', pay: 'card', air: 'icn', city: ['busan'], food: 'no', from: '', to: ''}));"
                 f"localStorage.setItem('wik-setup', 'visitor|ios'); localStorage.setItem('{plan}', '[0,1,2,3,4]'); localStorage.setItem('emk-rc-x', JSON.stringify(['checked', 'pay-card']))")
            b.go(url, wait=1.2)
        if after: b.js(after); time.sleep(1.2 if name == "sos" else 0.4)
        b.shot(out(f"{raw}/{name}.png")); flatten(f"{raw}/{name}.png")
        if name in ("food", "trip"): b.js("['emk-food', 'emk-trip'].forEach(k => localStorage.removeItem(k))")
        if name == "ready": b.js(f"['emk-rc', 'emk-rc-x', 'emk-rc-score', 'wik-setup', '{plan}', 'emk-saved'].forEach(k => localStorage.removeItem(k))")


def flatten(rel):
    im = Image.open(out(rel)).convert("RGB"); im.save(out(rel), optimize=True)  # 24-bit, no alpha, as Play asks
    print(rel, im.size)


if __name__ == "__main__":
    icons()
    # python tools/make_store_assets.py ja vi  -> only those listings' screenshots
    if "--icons-only" not in sys.argv: screenshots([a for a in sys.argv[1:] if not a.startswith("-")] or ["en", *FRAMES_I18N])
