"""Builds vendor-pack.html and vendor-portal.html, plus their Vietnamese strings (assets/i18n-vendor.js).

Placeholders the team still has to decide are marked with TBC and highlighted on the page.
"""
import html, json, os
from build_pages import HEAD, FOOT, INK, PAPER, PINK, YEL, TURQ, BLUE, OSW, LABEL

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VI = {}


def t(en, vi):
    """Register a Vietnamese translation and return the escaped English text."""
    VI[en] = vi
    return html.escape(en)


TBC = f'<span class="op-tbc" style="background: {PINK}; color: {INK}; padding: 1px 8px; font-weight: 700; white-space: nowrap">{t("TBC", "Sẽ cập nhật")}</span>'
H2 = f"margin: 0 0 24px; font-family: {OSW}; font-weight: 700; font-size: clamp(34px, 4.6vw, 60px); line-height: 1.12; text-transform: uppercase; filter: url(#op-rough)"
H3 = f"margin: 0 0 8px; font-family: {OSW}; font-weight: 700; font-size: 24px; line-height: 1.15; text-transform: uppercase"
CARD = f"background: {PAPER}; border: 3px solid {INK}; padding: 24px 26px"
BTN = f"display: inline-flex; align-items: center; height: 56px; padding: 0 28px; background: {INK}; color: {PAPER}; font-family: {OSW}; font-weight: 700; font-size: 20px; letter-spacing: 3px; text-transform: uppercase; text-decoration: none; transform: rotate(-1deg)"
TAGSTYLE = f"display: inline-block; margin: 0 0 20px; background: {INK}; color: {PAPER}; font-family: {OSW}; font-weight: 600; font-size: 15px; letter-spacing: 3px; padding: 5px 12px; text-transform: uppercase"
EXTRA_CSS = "<style>.op-sec{max-width:1000px;margin:0 auto;padding:72px 5% 0}.op-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px}.op-list{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:12px}.op-list li{padding-left:28px;position:relative}.op-list li:before{content:'';position:absolute;left:0;top:.55em;width:12px;height:12px;background:#161412;transform:rotate(45deg)}@media (max-width:700px){.op-sec{padding-top:56px}}</style>"


def band(color, tag_en, tag_vi, title_en, title_vi, intro_en, intro_vi):
    return (f'<section class="op-band" style="background: {color}; padding: 72px 5% 120px; clip-path: polygon(0 0, 100% 0, 100% 94%, 84% 100%, 61% 96%, 38% 100%, 17% 96%, 0 99%)">\n'
            f'<div style="max-width: 1000px; margin: 0 auto"><p style="{TAGSTYLE}">{t(tag_en, tag_vi)}</p>'
            f'<h1 style="margin: 0; font-family: {OSW}; font-weight: 700; font-size: clamp(44px, 8vw, 104px); line-height: 1.12; text-transform: uppercase; filter: url(#op-rough)">{t(title_en, title_vi)}</h1>'
            f'<p style="margin: 24px 0 0; max-width: 660px; font-size: 21px">{t(intro_en, intro_vi)}</p></div>\n</section>')


def head(title, intro, noindex=False):
    h = HEAD.format(tag=title, intro=html.escape(intro))
    h = h.replace('href="/#involved"', 'href="/#vendors"')
    extra = EXTRA_CSS + ('\n<meta name="robots" content="noindex">' if noindex else "")
    return h.replace("</head>", extra + "\n</head>")


def foot():
    strings = "window.OP_VI_EXTRA = " + json.dumps(VI, ensure_ascii=False, indent=0) + ";"
    assert '<script src="assets/i18n.js?v=2"></script>' in FOOT, "i18n script tag changed: update foot()"
    return FOOT.replace('<script src="assets/i18n.js?v=2"></script>', f'<script>{strings}</script>\n<script src="assets/i18n.js?v=2"></script>')


# ---------------------------------------------------------------- vendor pack
def pack():
    o = [head("Vendor pack", "Everything you need to sell at Open Palms: the booth, the costs, payments, rules and key dates.")]
    t("Vendor pack | Open Palms Festival", "Cẩm nang gian hàng | Lễ hội Open Palms")
    o.append("<main>")
    o.append(band(YEL, "Vendor pack", "Cẩm nang gian hàng", "Everything you need to sell here.", "Mọi điều bạn cần để bán hàng tại đây.",
                  "The booth, the costs, how payments work, the rules and the key dates. Read it once, and you’ll know exactly what happens from your application to your payout.",
                  "Gian hàng, chi phí, cách thanh toán, quy định và các mốc thời gian. Đọc một lần là bạn biết chính xác mọi bước, từ lúc đăng ký đến khi nhận tiền."))

    # at a glance
    glance = [("When", "Khi nào", [t("Summer 2027", "Mùa hè 2027"), "<br>", t("Exact dates:", "Ngày cụ thể:"), " ", TBC]),
              ("Where", "Ở đâu", [t("A beach in Da Nang", "Một bãi biển ở Đà Nẵng"), "<br>", t("Exact site:", "Địa điểm cụ thể:"), " ", TBC]),
              ("How long", "Bao lâu", [t("Three days of trading", "Ba ngày bán hàng")]),
              ("Crowd", "Lượng khách", [t("Expected each day:", "Dự kiến mỗi ngày:"), " ", TBC])]
    o.append(f'<section style="max-width: 1000px; margin: -64px auto 0; padding: 0 5%; position: relative"><div class="op-grid">')
    for i, (en, vi, body) in enumerate(glance):
        rot = ["-.8deg", ".6deg", "-.4deg", ".8deg"][i]
        o.append(f'<div style="{CARD}; transform: rotate({rot})"><p style="{LABEL}; margin: 0 0 6px">{t(en, vi)}</p><p style="margin: 0; font-size: 20px; font-weight: 600">{"".join(body)}</p></div>')
    o.append("</div></section>")

    # how it works
    steps = [("Apply", "Đăng ký", "Fill in the vendor application on our site.", "Điền đơn đăng ký gian hàng trên trang web."),
             ("We review", "Chúng tôi xét duyệt", "We look for quality and a good mix, so the market isn’t ten of the same stall.", "Chúng tôi chọn theo chất lượng và sự đa dạng, để khu chợ không có mười gian hàng giống nhau."),
             ("You’re in", "Bạn được chọn", "You get an email with a private link to your vendor portal.", "Bạn nhận email kèm đường dẫn riêng đến cổng gian hàng của mình."),
             ("Finish your checklist", "Hoàn thành danh sách", "In the portal: sign the terms, send your menu and prices, upload your documents, tell us your booth needs and pay.", "Trong cổng: ký điều khoản, gửi thực đơn và giá, tải giấy tờ, cho biết nhu cầu gian hàng và thanh toán."),
             ("Get your spot", "Nhận vị trí", "About a month before, you get your booth location, load-in time, parking and staff wristbands.", "Khoảng một tháng trước, bạn nhận vị trí gian hàng, giờ vào dựng, chỗ đậu xe và vòng tay cho nhân viên."),
             ("Trade", "Bán hàng", "Check in, a quick safety walk-through, then three days of selling.", "Đăng ký có mặt, kiểm tra an toàn nhanh, rồi ba ngày bán hàng."),
             ("Get paid", "Nhận tiền", "After the festival we settle your sales and pay you out.", "Sau lễ hội, chúng tôi đối soát doanh thu và thanh toán cho bạn.")]
    o.append(f'<section class="op-sec"><h2 style="{H2}">{t("How it works", "Quy trình")}</h2><ol style="margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 14px">')
    colors = [PINK, YEL, TURQ, BLUE]
    for i, (en, vi, ben, bvi) in enumerate(steps):
        o.append(f'<li style="display: flex; gap: 18px; align-items: flex-start"><span style="flex: 0 0 52px; height: 52px; display: flex; align-items: center; justify-content: center; background: {colors[i % 4]}; border: 3px solid {INK}; font-family: {OSW}; font-weight: 700; font-size: 24px; transform: rotate({-2 if i % 2 else 2}deg)">{i + 1}</span>'
                 f'<div><p style="{H3}; margin-bottom: 2px">{t(en, vi)}</p><p style="margin: 0">{t(ben, bvi)}</p></div></li>')
    o.append("</ol></section>")

    # booth
    provided = [("A marked booth space, standard size", "Một khu gian hàng được đánh dấu, kích thước tiêu chuẩn", True),
                ("Power at your booth", "Điện tại gian hàng", True),
                ("Waste and recycling stations", "Điểm thu gom rác và tái chế", False),
                ("Wristbands for your staff", "Vòng tay cho nhân viên của bạn", True),
                ("Your stall listed in the festival guide", "Gian hàng của bạn có trong cẩm nang lễ hội", False)]
    bring = [("Your stall setup: tent, tables, counter", "Dụng cụ dựng gian hàng: lều, bàn, quầy"),
             ("Your equipment and stock", "Thiết bị và hàng hóa của bạn"),
             ("Your own water. There are no taps at the booths.", "Nước của bạn. Không có vòi nước tại gian hàng."),
             ("Your staff", "Nhân viên của bạn"),
             ("Your sign with your name and prices", "Biển hiệu ghi tên và giá"),
             ("A fire extinguisher if you cook on site", "Bình chữa cháy nếu bạn nấu tại chỗ")]
    details = {"A marked booth space, standard size": "Size:", "Power at your booth": "Amps:", "Wristbands for your staff": "How many:"}
    details_vi = {"Size:": "Kích thước:", "Amps:": "Công suất:", "How many:": "Số lượng:"}
    o.append(f'<section class="op-sec"><h2 style="{H2}">{t("Your booth", "Gian hàng của bạn")}</h2><div class="op-grid">')
    li = []
    for en, vi, _ in provided:
        extra = f' <span style="white-space: nowrap">(<span>{t(details[en], details_vi[details[en]])}</span> {TBC})</span>' if en in details else ""
        li.append(f"<li>{t(en, vi)}{extra}</li>")
    o.append(f'<div style="{CARD}; background: {TURQ}"><p style="{H3}">{t("We provide", "Chúng tôi cung cấp")}</p><ul class="op-list">{"".join(li)}</ul></div>')
    o.append(f'<div style="{CARD}"><p style="{H3}">{t("You bring", "Bạn mang theo")}</p><ul class="op-list">{"".join(f"<li>{t(e, v)}</li>" for e, v in bring)}</ul></div>')
    o.append("</div></section>")

    # costs + payments
    costs = [("Booth fee", "Phí gian hàng"), ("Our share of sales", "Phần trăm doanh thu cho ban tổ chức"),
             ("Deposit to hold your spot", "Tiền cọc giữ chỗ"), ("Payment due by", "Hạn thanh toán")]
    o.append(f'<section class="op-sec"><h2 style="{H2}">{t("Costs and payments", "Chi phí và thanh toán")}</h2><div class="op-grid">')
    rows = "".join(f'<div style="display: flex; justify-content: space-between; gap: 16px; padding: 12px 0; border-bottom: 2px dashed {INK}"><span>{t(e, v)}</span>{TBC}</div>' for e, v in costs)
    o.append(f'<div style="{CARD}"><p style="{H3}">{t("What it costs", "Chi phí")}</p>{rows}</div>')
    pay = [("The festival is cashless. Guests pay with their wristband, and every sale runs through the Open Palms system.", "Lễ hội không dùng tiền mặt. Khách thanh toán bằng vòng tay, mọi giao dịch đều qua hệ thống Open Palms."),
           ("We set you up and train your staff before the festival.", "Chúng tôi cài đặt và hướng dẫn nhân viên của bạn trước lễ hội."),
           ("You see your sales as they happen.", "Bạn theo dõi doanh thu theo thời gian thực.")]
    payout = f'<li>{t("Payout after the festival, minus our share, within", "Thanh toán sau lễ hội, đã trừ phần của ban tổ chức, trong vòng")} {TBC} {t("days.", "ngày.")}</li>'
    o.append(f'<div style="{CARD}; background: {BLUE}"><p style="{H3}">{t("How you get paid", "Cách bạn nhận tiền")}</p><ul class="op-list">{"".join(f"<li>{t(e, v)}</li>" for e, v in pay)}{payout}</ul></div>')
    o.append("</div></section>")

    # rules
    rules = [("Your menu and prices are approved before the festival, and prices are shown clearly at your booth.", "Thực đơn và giá được duyệt trước lễ hội, và giá được niêm yết rõ tại gian hàng."),
             ("Offer at least one item at a budget price, so everyone can eat.", "Có ít nhất một món giá bình dân, để ai cũng có thể ăn."),
             ("Label every dish: vegetarian, vegan, halal, kosher, contains pork, contains alcohol. Every guest, of every faith, should be able to eat with confidence.", "Ghi nhãn mọi món: chay, thuần chay, halal, kosher, có thịt heo, có cồn. Mọi vị khách, thuộc mọi đức tin, đều có thể ăn yên tâm."),
             ("No glass and no styrofoam. It’s a beach.", "Không dùng thủy tinh và hộp xốp. Đây là bãi biển."),
             ("Food safety certificate, business licence and insurance are required.", "Bắt buộc có giấy chứng nhận an toàn thực phẩm, giấy phép kinh doanh và bảo hiểm."),
             ("Gas and open-flame cooking need a safety check before you start.", "Nấu bằng gas hoặc lửa trần cần được kiểm tra an toàn trước khi bắt đầu."),
             ("Alcohol only with our approval and the right licence.", "Chỉ bán đồ uống có cồn khi được chúng tôi chấp thuận và có giấy phép phù hợp."),
             ("Leave your space as clean as you found it.", "Trả lại khu vực sạch sẽ như lúc nhận.")]
    o.append(f'<section class="op-sec"><h2 style="{H2}">{t("The rules", "Quy định")}</h2><div style="{CARD}"><ul class="op-list">{"".join(f"<li>{t(e, v)}</li>" for e, v in rules)}</ul></div></section>')

    # dates
    dates = [("Applications open", "Mở đăng ký", t("Now", "Ngay bây giờ")), ("Applications close", "Đóng đăng ký", TBC),
             ("Checklist due", "Hạn hoàn thành danh sách", TBC), ("Booth spots sent", "Gửi vị trí gian hàng", t("About a month before", "Khoảng một tháng trước")),
             ("Load-in", "Vào dựng gian hàng", TBC), ("Festival", "Lễ hội", t("Summer 2027", "Mùa hè 2027"))]
    o.append(f'<section class="op-sec"><h2 style="{H2}">{t("Key dates", "Các mốc thời gian")}</h2><div style="{CARD}">')
    o.append("".join(f'<div style="display: flex; justify-content: space-between; gap: 16px; padding: 12px 0; border-bottom: 2px dashed {INK}"><span style="font-weight: 600">{t(e, v)}</span><span style="text-align: right">{d}</span></div>' for e, v, d in dates))
    o.append("</div></section>")

    # FAQ
    faq = [("Can I share a booth?", "Tôi có thể ở chung gian hàng không?", "Yes, if you tell us in your application. One business runs the booth and handles payment.", "Được, nếu bạn ghi rõ trong đơn. Một đơn vị đứng tên gian hàng và chịu trách nhiệm thanh toán."),
           ("What if it rains?", "Nếu trời mưa thì sao?", "The festival goes ahead in rain. Bring cover for your stall. We’ll tell you early if weather changes the plan.", "Lễ hội vẫn diễn ra khi trời mưa. Hãy chuẩn bị mái che cho gian hàng. Chúng tôi sẽ báo sớm nếu thời tiết làm thay đổi kế hoạch."),
           ("Do I need to speak English?", "Tôi có cần nói tiếng Anh không?", "No. Everything is available in Vietnamese and English, and so is our team.", "Không. Mọi thông tin đều có bằng tiếng Việt và tiếng Anh, đội ngũ của chúng tôi cũng vậy."),
           ("Can I cancel?", "Tôi có thể hủy không?", "Yes. Refund terms for the deposit:", "Được. Điều kiện hoàn tiền cọc:"),
           ("I have a question that’s not here.", "Tôi có câu hỏi không có ở đây.", "Email us and we’ll get back to you.", "Hãy email cho chúng tôi, chúng tôi sẽ phản hồi.")]
    o.append(f'<section class="op-sec"><h2 style="{H2}">{t("Questions", "Câu hỏi thường gặp")}</h2><div style="display: flex; flex-direction: column; gap: 12px">')
    for q, qv, a, av in faq:
        tail = f" {TBC}" if q == "Can I cancel?" else (' <a href="mailto:festival@thetravelingchurch.com">festival@thetravelingchurch.com</a>' if q.startswith("I have") else "")
        o.append(f'<details style="{CARD}; padding: 18px 24px"><summary style="cursor: pointer; font-family: {OSW}; font-weight: 700; font-size: 22px; text-transform: uppercase">{t(q, qv)}</summary><p style="margin: 12px 0 0">{t(a, av)}{tail}</p></details>')
    o.append("</div></section>")

    o.append(f'<section id="op-cta" class="op-sec" style="padding-bottom: 104px; text-align: center"><h2 style="{H2}">{t("Ready to sell?", "Sẵn sàng bán hàng?")}</h2><a href="vendors.html" class="op-btn-ink" style="{BTN}">{t("Apply now", "Đăng ký ngay")}</a></section>')
    o.append(f'<section id="op-cta-portal" class="op-sec" style="display: none; padding-bottom: 104px; text-align: center"><h2 style="{H2}">{t("Got it all?", "Đã nắm hết chưa?")}</h2><a class="op-toportal" href="vendor-portal.html" style="{BTN}">{t("Back to your checklist", "Về danh sách của bạn")}</a></section>')
    o.append("</main>")
    o.append("""<script>
(function(){
  var q=new URLSearchParams(location.search), v=q.get("v"), n=q.get("n");
  if(!v) return;
  var url="vendor-portal.html?v="+encodeURIComponent(v)+(n?"&n="+encodeURIComponent(n):"");
  document.getElementById("op-back").href=url;
  document.querySelector(".op-toportal").href=url;
  document.getElementById("op-cta").style.display="none";
  document.getElementById("op-cta-portal").style.display="block";
})();
</script>""")
    o.append(foot())
    open(os.path.join(ROOT, "vendor-pack.html"), "w").write("\n".join(o))


# ---------------------------------------------------------------- vendor portal
def portal():
    o = [head("Vendor portal", "Your Open Palms vendor checklist.", noindex=True)]
    t("Vendor portal | Open Palms Festival", "Cổng gian hàng | Lễ hội Open Palms")
    o.append("<main>")
    o.append(band(TURQ, "Vendor portal", "Cổng gian hàng", "You’re in. Let’s get you ready.", "Bạn đã được chọn. Cùng chuẩn bị nhé.",
                  "Work through the checklist below, in any order. Each step takes a few minutes. Keep this link: it’s your own page.",
                  "Hoàn thành danh sách bên dưới, theo thứ tự nào cũng được. Mỗi bước chỉ mất vài phút. Hãy giữ đường dẫn này: đây là trang riêng của bạn."))
    o.append(f'<section style="max-width: 1000px; margin: -64px auto 0; padding: 0 5%; position: relative">')
    o.append(f'<div style="{CARD}; display: flex; flex-wrap: wrap; gap: 16px 32px; align-items: center; justify-content: space-between; transform: rotate(-.5deg)">'
             f'<div><p style="{LABEL}; margin: 0 0 4px">{t("Vendor", "Gian hàng")}</p><p id="op-vname" style="margin: 0; font-family: {OSW}; font-weight: 700; font-size: 30px; text-transform: uppercase">{t("Your business", "Doanh nghiệp của bạn")}</p></div>'
             f'<div style="flex: 1 1 260px; max-width: 420px"><p style="{LABEL}; margin: 0 0 8px"><span id="op-done">0</span> {t("of", "trên")} <span id="op-total">6</span> {t("done", "đã xong")}</p>'
             f'<div style="height: 18px; border: 3px solid {INK}; background: {PAPER}"><div id="op-bar" style="height: 100%; width: 0; background: {YEL}; transition: width .4s ease"></div></div></div></div>')
    o.append("</section>")

    steps = [("terms", "Read the vendor pack and sign", "Đọc cẩm nang và ký xác nhận", "Agree to the terms by typing your name.", "Đồng ý với điều khoản bằng cách nhập tên của bạn.", PINK),
             ("menu", "Menu and prices", "Thực đơn và giá", "Upload your menu, with prices and dish labels.", "Tải lên thực đơn, kèm giá và nhãn món ăn.", YEL),
             ("documents", "Documents", "Giấy tờ", "Food safety certificate, business licence, insurance.", "Giấy chứng nhận an toàn thực phẩm, giấy phép kinh doanh, bảo hiểm.", TURQ),
             ("booth", "Booth needs", "Nhu cầu gian hàng", "Size, power, gas, and a photo of your setup.", "Kích thước, điện, gas và ảnh gian hàng của bạn.", BLUE),
             ("payment", "Pay your booth fee", "Thanh toán phí gian hàng", "Pay the deposit or the full fee to lock in your spot.", "Đặt cọc hoặc thanh toán toàn bộ phí để giữ chỗ.", PINK),
             ("wristbands", "Wristband payments", "Thanh toán bằng vòng tay", "Get set up on the cashless system and book staff training.", "Đăng ký hệ thống không tiền mặt và đặt lịch hướng dẫn nhân viên.", YEL)]
    o.append(f'<section class="op-sec"><h2 style="{H2}">{t("Your checklist", "Danh sách của bạn")}</h2><ol style="margin: 0; padding: 0; list-style: none; display: flex; flex-direction: column; gap: 16px">')
    for i, (key, en, vi, den, dvi, c) in enumerate(steps):
        o.append(f'<li class="op-step" data-step="{key}" style="{CARD}; display: flex; flex-wrap: wrap; gap: 16px 22px; align-items: center">'
                 f'<span class="op-check" style="flex: 0 0 52px; height: 52px; display: flex; align-items: center; justify-content: center; background: {c}; border: 3px solid {INK}; font-family: {OSW}; font-weight: 700; font-size: 24px; transform: rotate({-2 if i % 2 else 2}deg)">{i + 1}</span>'
                 f'<div style="flex: 1 1 240px"><p style="{H3}; margin-bottom: 2px">{t(en, vi)}</p><p style="margin: 0">{t(den, dvi)}</p></div>'
                 f'<span class="op-status" style="{LABEL}; padding: 6px 12px; border: 3px solid {INK}">{t("To do", "Cần làm")}</span>'
                 f'<a class="op-start" href="vendor-step.html?step={key}" style="{BTN}; height: 48px; font-size: 17px; padding: 0 22px">{t("Start", "Bắt đầu")}</a></li>')
    o.append("</ol></section>")

    nxt = [("Booth spot and map", "Vị trí gian hàng và sơ đồ", "About a month before the festival."), ("Load-in time and parking", "Giờ vào dựng và chỗ đậu xe", "Sent with your booth spot."),
           ("Staff wristbands", "Vòng tay nhân viên", "Picked up at check-in."), ("Payout", "Thanh toán", "After the festival.")]
    t("About a month before the festival.", "Khoảng một tháng trước lễ hội."); t("Sent with your booth spot.", "Gửi kèm vị trí gian hàng."); t("Picked up at check-in.", "Nhận khi đăng ký có mặt."); t("After the festival.", "Sau lễ hội.")
    o.append(f'<section class="op-sec"><h2 style="{H2}">{t("Coming from us", "Chúng tôi sẽ gửi")}</h2><div class="op-grid">')
    for en, vi, when in nxt:
        o.append(f'<div style="{CARD}"><p style="{H3}">{t(en, vi)}</p><p style="margin: 0">{html.escape(when)}</p></div>')
    o.append("</div></section>")
    o.append(f'<section class="op-sec" style="padding-bottom: 104px; display: flex; flex-wrap: wrap; gap: 18px 28px; align-items: center"><a class="op-pack" href="vendor-pack.html" style="{BTN}; background: {YEL}; color: {INK}; border: 3px solid {INK}">{t("Read the vendor pack", "Đọc cẩm nang gian hàng")}</a>'
             f'<p style="margin: 0">{t("Stuck on anything? Email", "Cần hỗ trợ? Email")} <a href="mailto:festival@thetravelingchurch.com">festival@thetravelingchurch.com</a></p></section>')
    o.append("</main>")
    o.append("""<script>
(function(){
  var q=new URLSearchParams(location.search), v=q.get("v")||"", n=q.get("n");
  if(n) document.getElementById("op-vname").textContent=n;
  var done=[]; try{done=JSON.parse(localStorage.getItem("op-vendor-"+v)||"[]")}catch(e){}
  var nd=q.get("done"); if(nd&&done.indexOf(nd)<0){done.push(nd); try{localStorage.setItem("op-vendor-"+v,JSON.stringify(done))}catch(e){}}
  var steps=document.querySelectorAll(".op-step");
  function render(){
    steps.forEach(function(li){
      var k=li.getAttribute("data-step"), a=li.querySelector(".op-start");
      a.href="vendor-step.html?step="+k+(v?"&v="+encodeURIComponent(v):"")+(n?"&n="+encodeURIComponent(n):"");
      if(done.indexOf(k)>-1 && li.getAttribute("data-done")!=="1"){ li.setAttribute("data-done","1"); var s=li.querySelector(".op-status"); s.style.background="#161412"; s.style.color="#F1EADB"; s.textContent=document.documentElement.lang==="vi"?"Đã xong":"Done"; li.querySelector(".op-check").innerHTML="&#10003;"; a.style.opacity=".55"; }
    });
    var d=document.querySelectorAll('.op-step[data-done="1"]').length;
    document.getElementById("op-done").textContent=d; document.getElementById("op-total").textContent=steps.length;
    document.getElementById("op-bar").style.width=(100*d/steps.length)+"%";
  }
  render();
  document.querySelectorAll(".op-pack").forEach(function(a){a.href="vendor-pack.html"+(v?"?v="+encodeURIComponent(v)+(n?"&n="+encodeURIComponent(n):""):"");});
  if(v){ fetch("https://script.google.com/macros/s/AKfycbyg2j4bFVGlCJl_n3ehdnAGTfOciFARRFby9a60g0WEM_NPLtwaW3TOLReIbJOEGahn/exec?v="+encodeURIComponent(v))
    .then(function(r){return r.json()}).then(function(j){ (j.done||[]).forEach(function(k){ if(done.indexOf(k)<0) done.push(k); }); try{localStorage.setItem("op-vendor-"+v,JSON.stringify(done))}catch(e){} render(); }).catch(function(){}); }
})();
</script>""")
    t("Done", "Đã xong")
    o.append(foot())
    open(os.path.join(ROOT, "vendor-portal.html"), "w").write("\n".join(o))


# ---------------------------------------------------------------- checklist step forms
FIELD = f"box-sizing: border-box; width: 100%; height: 54px; padding: 0 14px; border: 3px solid {INK}; background: {PAPER}; color: {INK}; font: inherit"
OPT = ("(optional)", "(không bắt buộc)")


def F(kind, name, label, req=False, ph=None, opts=None, full=False, hint=None, accept="image/*,.pdf"):
    """One form field. label/ph/hint are (en, vi) pairs; opts is a list of (en, vi)."""
    fid = "f-" + name
    lab = t(*label) + ("" if req or kind == "agree" else f' <span style="font-weight: 400; letter-spacing: 1px; text-transform: none">{t(*OPT)}</span>')
    r = " required" if req else ""
    p = f' placeholder="{t(*ph)}"' if ph else ""
    flex = "1 1 100%" if full or kind in ("textarea", "checks", "agree") else "1 1 240px"
    h = f'<p style="margin: 0; font-size: 15px">{t(*hint)}</p>' if hint else ""
    if kind == "agree":
        return (f'<label style="flex: {flex}; display: flex; gap: 12px; align-items: flex-start; font-weight: 600; cursor: pointer">'
                f'<input type="checkbox" name="{name}" value="yes"{r} style="width: 22px; height: 22px; accent-color: {INK}; margin: 2px 0 0; flex: 0 0 auto"><span>{t(*label)}</span></label>')
    if kind == "checks":
        boxes = "".join(f'<label style="display: flex; gap: 10px; align-items: center; min-height: 44px; padding: 0 14px; border: 3px solid {INK}; cursor: pointer">'
                        f'<input type="checkbox" name="{name}" value="{html.escape(e)}" style="width: 20px; height: 20px; accent-color: {INK}; margin: 0">{t(e, v)}</label>' for e, v in opts)
        return f'<fieldset style="flex: {flex}; display: flex; flex-direction: column; gap: 6px; margin: 0; padding: 0; border: 0"><legend style="{LABEL}; padding: 0; margin-bottom: 6px">{lab}</legend><div style="display: flex; flex-wrap: wrap; gap: 10px">{boxes}</div>{h}</fieldset>'
    if kind == "select":
        o = f'<option value="">{t("Choose one", "Chọn một")}</option>' + "".join(f'<option value="{html.escape(e)}">{t(e, v)}</option>' for e, v in opts)
        ctl = f'<select id="{fid}" name="{name}"{r} style="{FIELD}">{o}</select>'
    elif kind == "textarea":
        ctl = f'<textarea id="{fid}" name="{name}" rows="5"{r}{p} style="box-sizing: border-box; width: 100%; padding: 12px 14px; border: 3px solid {INK}; background: {PAPER}; color: {INK}; font: inherit; resize: vertical"></textarea>'
    elif kind == "file":
        ctl = f'<input id="{fid}" name="{name}" type="file" accept="{accept}"{r} style="{FIELD}; height: auto; padding: 12px 14px">'
    else:
        ctl = f'<input id="{fid}" name="{name}" type="{kind}"{r}{p} style="{FIELD}">'
    return f'<div style="flex: {flex}; display: flex; flex-direction: column; gap: 6px"><label for="{fid}" style="{LABEL}">{lab}</label>{ctl}{h}</div>'


def NOTE(en, vi, color=YEL):
    return f'<div style="flex: 1 1 100%; background: {color}; border: 3px solid {INK}; padding: 16px 20px">{t(en, vi)}</div>'


def SUB(en, vi):
    return f'<p style="flex: 1 1 100%; margin: 12px 0 0; font-family: {OSW}; font-weight: 700; font-size: 24px; text-transform: uppercase; border-top: 3px solid {INK}; padding-top: 18px">{t(en, vi)}</p>'


YES_NO = [("Yes", "Có"), ("No", "Không")]
STEPS = [
    dict(key="terms", color=PINK, title=("Read and sign.", "Đọc và ký."),
         intro=("Read the vendor pack, then confirm each point below and sign with your full name. This is your agreement with Open Palms.",
                "Đọc cẩm nang gian hàng, sau đó xác nhận từng mục bên dưới và ký bằng họ tên đầy đủ. Đây là thỏa thuận của bạn với Open Palms."),
         fields=[
             f'<div style="flex: 1 1 100%; background: {YEL}; border: 3px solid {INK}; padding: 16px 20px">{t("Haven’t read it yet?", "Chưa đọc?")} <a class="op-pack" href="vendor-pack.html" style="font-weight: 700">{t("Open the vendor pack first.", "Hãy mở cẩm nang gian hàng trước.")}</a> {t("It takes about five minutes.", "Chỉ mất khoảng năm phút.")}</div>',
             F("text", "name", ("Your full name", "Họ tên đầy đủ"), True),
             F("text", "role", ("Your role at the business", "Vai trò của bạn"), True, ("Owner, manager…", "Chủ, quản lý…")),
             F("email", "email", ("Email", "Email"), True, ("you@example.com", "ban@vidu.com")),
             F("tel", "phone", ("Phone", "Điện thoại"), True, ("+84 …", "+84 …")),
             F("tel", "whatsapp", ("WhatsApp (if different)", "WhatsApp (nếu khác)"), False, ("+84 …", "+84 …")),
             F("tel", "zalo", ("Zalo (if different)", "Zalo (nếu khác)"), False, ("+84 …", "+84 …")),
             SUB("I agree that", "Tôi đồng ý rằng"),
             F("agree", "agree_pack", ("I’ve read the vendor pack.", "Tôi đã đọc cẩm nang gian hàng."), True),
             F("agree", "agree_fees", ("I accept the booth fee, the share of sales and the payment deadlines in the vendor pack.", "Tôi chấp nhận phí gian hàng, phần trăm doanh thu và hạn thanh toán trong cẩm nang."), True),
             F("agree", "agree_menu", ("My menu and prices will be approved before the festival, and I’ll only sell what’s approved.", "Thực đơn và giá của tôi sẽ được duyệt trước lễ hội, và tôi chỉ bán những món đã được duyệt."), True),
             F("agree", "agree_labels", ("Every dish will be labeled: vegetarian, vegan, halal, kosher, contains pork, contains alcohol.", "Mọi món sẽ được ghi nhãn: chay, thuần chay, halal, kosher, có thịt heo, có cồn."), True),
             F("agree", "agree_cashless", ("All sales go through the Open Palms wristband system. No cash.", "Mọi giao dịch qua hệ thống vòng tay Open Palms. Không dùng tiền mặt."), True),
             F("agree", "agree_safety", ("I’ll follow the food safety, fire and gas rules, and keep my documents valid through the festival.", "Tôi sẽ tuân thủ quy định an toàn thực phẩm, phòng cháy và gas, và giữ giấy tờ còn hiệu lực trong suốt lễ hội."), True),
             F("agree", "agree_clean", ("No glass, no styrofoam, and I’ll leave my space clean.", "Không thủy tinh, không hộp xốp, và tôi sẽ giữ khu vực sạch sẽ."), True),
             F("agree", "agree_cancel", ("I understand the cancellation and deposit refund terms.", "Tôi hiểu điều kiện hủy và hoàn tiền cọc."), True),
             SUB("Sign", "Ký tên"),
             F("text", "signature", ("Type your full name to sign", "Nhập họ tên đầy đủ để ký"), True, full=True, hint=("Typing your name here counts as your signature.", "Nhập tên tại đây được xem là chữ ký của bạn.")),
         ]),
    dict(key="menu", color=YEL, title=("Menu and prices.", "Thực đơn và giá."),
         intro=("Send us exactly what you’ll sell and what it costs. We’ll approve it or come back to you with questions.",
                "Gửi cho chúng tôi chính xác những món bạn sẽ bán và giá. Chúng tôi sẽ duyệt hoặc liên hệ lại nếu có câu hỏi."),
         fields=[
             F("text", "name", ("Your name", "Tên của bạn"), True),
             F("email", "email", ("Email", "Email"), True, ("you@example.com", "ban@vidu.com")),
             F("file", "menu_file", ("Upload your menu", "Tải lên thực đơn"), False, full=True, hint=("A photo or PDF of your menu with prices. Up to 5 MB.", "Ảnh hoặc PDF thực đơn có giá. Tối đa 5 MB.")),
             F("textarea", "menu_items", ("Or type it here", "Hoặc nhập tại đây"), False, ("One item per line: name, price, labels. For example: Bánh mì chay, 35,000 VND, vegetarian", "Mỗi dòng một món: tên, giá, nhãn. Ví dụ: Bánh mì chay, 35.000 VND, chay")),
             F("text", "budget_item", ("Your budget item", "Món giá bình dân"), True, ("Name and price", "Tên và giá"), hint=("At least one item everyone can afford.", "Ít nhất một món ai cũng mua được.")),
             F("text", "price_range", ("Price range", "Khoảng giá"), True, ("Lowest to highest, in VND", "Thấp nhất đến cao nhất, VND")),
             F("checks", "labels", ("Your menu includes", "Thực đơn của bạn có"), True, opts=[("Vegetarian", "Chay"), ("Vegan", "Thuần chay"), ("Halal", "Halal"), ("Kosher", "Kosher"), ("Contains pork", "Có thịt heo"), ("Contains alcohol", "Có cồn"), ("Gluten-free", "Không gluten")]),
             F("text", "allergens", ("Common allergens", "Chất gây dị ứng"), False, ("Peanuts, shellfish, dairy…", "Đậu phộng, hải sản có vỏ, sữa…")),
             F("select", "alcohol", ("Will you sell alcohol?", "Bạn có bán đồ uống có cồn không?"), True, opts=[("No", "Không"), ("Beer", "Bia"), ("Wine", "Rượu vang"), ("Spirits or cocktails", "Rượu mạnh hoặc cocktail")], hint=("Alcohol needs our approval and the right licence.", "Đồ uống có cồn cần được chấp thuận và có giấy phép phù hợp.")),
             F("checks", "packaging", ("Your packaging", "Bao bì"), True, opts=[("Paper or card", "Giấy hoặc bìa"), ("Compostable", "Phân hủy sinh học"), ("Bamboo or leaf", "Tre hoặc lá"), ("Reusable", "Tái sử dụng"), ("Other", "Khác")], hint=("No glass and no styrofoam.", "Không thủy tinh và không hộp xốp.")),
             F("textarea", "menu_notes", ("Anything else about your menu", "Ghi chú khác về thực đơn"), False),
         ]),
    dict(key="documents", color=TURQ, title=("Documents.", "Giấy tờ."),
         intro=("Upload your licences and insurance. Photos or PDFs are fine. If something isn’t ready yet, tell us when you’ll have it.",
                "Tải lên giấy phép và bảo hiểm. Ảnh hoặc PDF đều được. Nếu chưa có, hãy cho chúng tôi biết khi nào bạn có."),
         fields=[
             F("text", "name", ("Your name", "Tên của bạn"), True),
             F("email", "email", ("Email", "Email"), True, ("you@example.com", "ban@vidu.com")),
             SUB("Business licence", "Giấy phép kinh doanh"),
             F("file", "licence_file", ("Upload your business licence", "Tải lên giấy phép kinh doanh"), False),
             F("text", "tax_code", ("Tax code (MST)", "Mã số thuế (MST)"), False),
             SUB("Food safety", "An toàn thực phẩm"),
             F("file", "food_safety_file", ("Upload your food safety certificate", "Tải lên giấy chứng nhận an toàn thực phẩm"), False, hint=("Only for food and drink vendors.", "Chỉ dành cho gian hàng ăn uống.")),
             F("date", "food_safety_expiry", ("Expiry date", "Ngày hết hạn"), False),
             SUB("Insurance", "Bảo hiểm"),
             F("file", "insurance_file", ("Upload your insurance certificate", "Tải lên giấy chứng nhận bảo hiểm"), False),
             F("date", "insurance_expiry", ("Expiry date", "Ngày hết hạn"), False),
             SUB("Not ready yet?", "Chưa có đủ?"),
             F("textarea", "missing", ("What’s missing, and when you’ll have it", "Còn thiếu gì, và khi nào bạn có"), False),
             NOTE("Each file can be up to 5 MB. If a file is bigger, email it to festival@thetravelingchurch.com with your business name.", "Mỗi tệp tối đa 5 MB. Nếu lớn hơn, hãy email đến festival@thetravelingchurch.com kèm tên gian hàng."),
         ]),
    dict(key="booth", color=BLUE, title=("Booth needs.", "Nhu cầu gian hàng."),
         intro=("Tell us how you set up, so we can plan power, safety and where you go on the grounds.",
                "Cho chúng tôi biết cách bạn dựng gian hàng, để lên kế hoạch điện, an toàn và vị trí của bạn."),
         fields=[
             F("text", "name", ("Your name", "Tên của bạn"), True),
             F("email", "email", ("Email", "Email"), True, ("you@example.com", "ban@vidu.com")),
             SUB("Your space", "Không gian"),
             F("select", "booth_size", ("Space you need", "Diện tích cần"), True, opts=[("3 × 3 m", "3 × 3 m"), ("3 × 6 m", "3 × 6 m"), ("Food truck or cart", "Xe bán đồ ăn hoặc xe đẩy"), ("Other", "Khác")]),
             F("select", "tent", ("Your stall", "Gian hàng của bạn"), True, opts=[("I bring my own tent or stall", "Tôi tự mang lều hoặc quầy"), ("I need one", "Tôi cần được cung cấp")]),
             SUB("Power", "Điện"),
             F("select", "power", ("Power", "Điện"), True, opts=[("None", "Không cần"), ("Light: lights, phone, card reader", "Nhẹ: đèn, điện thoại, máy thanh toán"), ("Medium: fridge, blender, coffee machine", "Trung bình: tủ lạnh, máy xay, máy pha cà phê"), ("Heavy: fryer, oven, grill", "Nặng: nồi chiên, lò nướng, bếp nướng điện")]),
             F("textarea", "equipment", ("Your electric equipment", "Thiết bị điện của bạn"), False, ("Each item and its wattage, if you know it", "Từng thiết bị và công suất, nếu biết")),
             SUB("Cooking and safety", "Nấu nướng và an toàn"),
             F("select", "cooking", ("Cooking on site", "Nấu tại chỗ"), True, opts=[("No cooking", "Không nấu"), ("Electric only", "Chỉ dùng điện"), ("Gas (LPG)", "Gas (LPG)"), ("Charcoal or open flame", "Than hoặc lửa trần")]),
             F("select", "extinguisher", ("Will you bring a fire extinguisher?", "Bạn có mang bình chữa cháy không?"), True, opts=YES_NO, hint=("Required if you cook with gas or flame.", "Bắt buộc nếu nấu bằng gas hoặc lửa.")),
             SUB("Staff and load-in", "Nhân viên và vào dựng"),
             F("number", "staff_count", ("Staff at your booth", "Số nhân viên tại gian hàng"), True, ("2", "2")),
             F("textarea", "staff_names", ("Staff names", "Tên nhân viên"), False, ("One per line, for their wristbands", "Mỗi dòng một tên, để làm vòng tay")),
             F("select", "vehicle", ("Vehicle for load-in", "Phương tiện vào dựng"), True, opts=[("Motorbike", "Xe máy"), ("Car", "Ô tô"), ("Van", "Xe van"), ("Truck", "Xe tải"), ("None", "Không")]),
             F("text", "plate", ("Licence plate", "Biển số xe"), False),
             F("file", "setup_photo", ("Photo of your setup", "Ảnh gian hàng của bạn"), False, accept="image/*", hint=("From a past market or event, so we can see how you look.", "Từ một phiên chợ hoặc sự kiện trước, để chúng tôi hình dung gian hàng.")),
             F("textarea", "booth_notes", ("Anything else we should know", "Điều khác chúng tôi nên biết"), False),
         ]),
    dict(key="payment", color=PINK, title=("Pay your booth fee.", "Thanh toán phí gian hàng."),
         intro=("Pay the deposit or the full fee to lock in your spot, then tell us here so we can match your payment.",
                "Đặt cọc hoặc thanh toán toàn bộ phí để giữ chỗ, sau đó báo cho chúng tôi tại đây để đối chiếu."),
         fields=[
             f'<div style="flex: 1 1 100%; background: {YEL}; border: 3px solid {INK}; padding: 16px 20px"><p style="margin: 0 0 8px; font-weight: 700">{t("How to pay", "Cách thanh toán")}</p>'
             f'<p style="margin: 0">{t("Bank transfer details:", "Thông tin chuyển khoản:")} {TBC}</p><p style="margin: 6px 0 0">{t("Put your business name in the transfer note.", "Ghi tên gian hàng trong nội dung chuyển khoản.")}</p></div>',
             F("text", "name", ("Your name", "Tên của bạn"), True),
             F("email", "email", ("Email", "Email"), True, ("you@example.com", "ban@vidu.com")),
             F("select", "paying", ("What you’re paying", "Bạn thanh toán"), True, opts=[("Deposit", "Tiền cọc"), ("Full booth fee", "Toàn bộ phí gian hàng"), ("Remaining balance", "Số tiền còn lại")]),
             F("text", "amount", ("Amount paid", "Số tiền đã trả"), True, ("VND", "VND")),
             F("select", "method", ("How you paid", "Hình thức thanh toán"), True, opts=[("Bank transfer", "Chuyển khoản ngân hàng"), ("MoMo", "MoMo"), ("Other", "Khác")]),
             F("date", "paid_on", ("Date paid", "Ngày thanh toán"), True),
             F("text", "payer", ("Name on the account you paid from", "Tên chủ tài khoản chuyển tiền"), True),
             F("file", "receipt", ("Upload your transfer receipt", "Tải lên biên lai chuyển khoản"), False, hint=("A screenshot is fine.", "Ảnh chụp màn hình là được.")),
             SUB("Invoice", "Hóa đơn"),
             F("select", "invoice", ("Do you need a VAT invoice?", "Bạn có cần hóa đơn VAT (hóa đơn đỏ) không?"), True, opts=YES_NO),
             F("text", "invoice_company", ("Company name for the invoice", "Tên công ty trên hóa đơn"), False),
             F("text", "invoice_tax_code", ("Tax code for the invoice", "Mã số thuế trên hóa đơn"), False),
             F("text", "invoice_address", ("Company address", "Địa chỉ công ty"), False, full=True),
         ]),
    dict(key="wristbands", color=YEL, title=("Wristband payments.", "Thanh toán bằng vòng tay."),
         intro=("Every sale at Open Palms runs on wristbands. Tell us what you need at your counter and who we should train.",
                "Mọi giao dịch tại Open Palms đều qua vòng tay. Cho chúng tôi biết bạn cần gì tại quầy và ai cần được hướng dẫn."),
         fields=[
             F("text", "name", ("Your name", "Tên của bạn"), True),
             F("email", "email", ("Email", "Email"), True, ("you@example.com", "ban@vidu.com")),
             SUB("At your counter", "Tại quầy"),
             F("number", "registers", ("Payment points at your booth", "Số điểm thanh toán tại gian hàng"), True, ("1", "1"), hint=("How many people take payment at once.", "Số người thu tiền cùng lúc.")),
             F("select", "device", ("Do you have a smartphone or tablet for the booth?", "Bạn có điện thoại thông minh hoặc máy tính bảng cho gian hàng không?"), True, opts=[("Yes, Android", "Có, Android"), ("Yes, iPhone or iPad", "Có, iPhone hoặc iPad"), ("No, we need a device", "Không, chúng tôi cần thiết bị")]),
             F("select", "tips", ("Accept tips?", "Nhận tiền tip?"), True, opts=YES_NO),
             SUB("Payment system training", "Hướng dẫn sử dụng hệ thống thanh toán"),
             f'<p style="flex: 1 1 100%; margin: 0">{t("Before the festival, one person from your booth gets a short session on the wristband payment system: taking payments, refunds, checking a balance, and what to do if the reader stops working. They then show the rest of your staff. Tell us who that is and how to reach them, and we’ll contact them to book a time.", "Trước lễ hội, một người từ gian hàng của bạn sẽ được hướng dẫn ngắn về hệ thống thanh toán bằng vòng tay: thu tiền, hoàn tiền, kiểm tra số dư và cách xử lý khi máy đọc ngừng hoạt động. Sau đó họ hướng dẫn lại cho nhân viên còn lại. Hãy cho chúng tôi biết người đó là ai và cách liên hệ, chúng tôi sẽ liên hệ để đặt lịch.")}</p>',
             F("text", "trainee", ("Who from your booth should we train?", "Ai ở gian hàng của bạn sẽ được hướng dẫn?"), True, ("Name", "Tên")),
             F("tel", "trainee_phone", ("Their phone", "Điện thoại của họ"), True, ("+84 …", "+84 …")),
             F("tel", "trainee_whatsapp", ("Their WhatsApp (if different)", "WhatsApp của họ (nếu khác)"), False, ("+84 …", "+84 …")),
             F("tel", "trainee_zalo", ("Their Zalo (if different)", "Zalo của họ (nếu khác)"), False, ("+84 …", "+84 …")),
             F("select", "training_lang", ("Training language", "Ngôn ngữ hướng dẫn"), True, opts=[("Vietnamese", "Tiếng Việt"), ("English", "Tiếng Anh")]),
             SUB("How will you receive your payout?", "Bạn sẽ nhận tiền thanh toán như thế nào?"),
             f'<p style="flex: 1 1 100%; margin: 0">{t("After the festival, we pay you your wristband sales, minus our share, by bank transfer. Tell us whose account it goes to.", "Sau lễ hội, chúng tôi chuyển khoản cho bạn doanh thu bán qua vòng tay, đã trừ phần của ban tổ chức. Hãy cho chúng tôi biết tài khoản nhận tiền đứng tên ai.")}</p>',
             F("text", "payout_name", ("Account holder name", "Tên chủ tài khoản"), True),
             F("text", "payout_bank", ("Bank", "Ngân hàng"), True, ("Vietcombank, Techcombank…", "Vietcombank, Techcombank…")),
             NOTE("Don’t send your account number here. We’ll collect it securely when the payment system is set up.", "Đừng gửi số tài khoản tại đây. Chúng tôi sẽ thu thập an toàn khi thiết lập hệ thống thanh toán.", TURQ),
         ]),
]


def steps():
    o = [head("Vendor checklist", "Your Open Palms vendor checklist step.", noindex=True)]
    t("Vendor checklist | Open Palms Festival", "Danh sách gian hàng | Lễ hội Open Palms")
    o.append("<main>")
    for s in STEPS:
        o.append(f'<div class="op-stepwrap" data-step="{s["key"]}" style="display: none">')
        o.append(band(s["color"], "Vendor checklist", "Danh sách gian hàng", s["title"][0], s["title"][1], s["intro"][0], s["intro"][1]))
        o.append('<section style="max-width: 1000px; margin: -64px auto 0; padding: 0 5% 104px; position: relative">')
        o.append(f'<form class="op-form op-direct" method="POST" style="background: {PAPER}; border: 3px solid {INK}; padding: 36px; display: flex; flex-wrap: wrap; gap: 20px; align-items: flex-start">')
        o.append('<input type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" style="display: none">')
        o.append(f'<input type="hidden" name="step" value="{s["key"]}"><input type="hidden" name="vendor_code" value=""><input type="hidden" name="business" value="">')
        o.append(f'<div style="flex: 1 1 100%; display: flex; flex-wrap: wrap; gap: 8px 16px; align-items: baseline"><span style="{LABEL}">{t("Vendor", "Gian hàng")}</span><span class="op-biz" style="font-family: {OSW}; font-weight: 700; font-size: 24px; text-transform: uppercase"></span></div>')
        o.extend(s["fields"])
        o.append(f'<div style="flex: 1 1 100%; display: flex; flex-wrap: wrap; gap: 16px 24px; align-items: center; margin-top: 8px">'
                 f'<button type="submit" style="flex: 0 0 auto; height: 56px; padding: 0 28px; border: 0; background: {INK}; color: {PAPER}; font-family: {OSW}; font-weight: 700; font-size: 20px; letter-spacing: 3px; text-transform: uppercase; cursor: pointer; transform: rotate(-1deg)">{t("Send", "Gửi")}</button>'
                 f'<a class="op-toportal" href="vendor-portal.html" style="font-family: {OSW}; font-weight: 600; letter-spacing: 2px; text-transform: uppercase">{t("Back to your checklist", "Về danh sách của bạn")}</a></div>')
        o.append("</form>\n</section>\n</div>")
    o.append(f'<p class="op-nostep" style="display: none; max-width: 1000px; margin: 0 auto; padding: 72px 5%">{t("This step wasn’t found.", "Không tìm thấy bước này.")} <a href="vendor-portal.html">{t("Back to your checklist", "Về danh sách của bạn")}</a></p>')
    o.append("</main>")
    o.append("""<script>
(function(){
  var q=new URLSearchParams(location.search), step=q.get("step"), v=q.get("v")||"", n=q.get("n")||"";
  var wrap=document.querySelector('.op-stepwrap[data-step="'+step+'"]');
  if(!wrap){document.querySelector(".op-nostep").style.display="block";return;}
  wrap.style.display="block";
  var back="vendor-portal.html?"+(v?"v="+encodeURIComponent(v)+"&":"")+(n?"n="+encodeURIComponent(n)+"&":"");
  document.querySelectorAll(".op-toportal, #op-back, .op-nostep a").forEach(function(a){a.href=back.replace(/[?&]$/,"");});
  var f=wrap.querySelector("form");
  f.querySelector('[name="vendor_code"]').value=v; f.querySelector('[name="business"]').value=n;
  f.querySelector(".op-biz").textContent=n||"—";
  wrap.querySelectorAll(".op-pack").forEach(function(a){a.href="vendor-pack.html"+(v?"?v="+encodeURIComponent(v)+(n?"&n="+encodeURIComponent(n):""):"");});
  var URL_="https://script.google.com/macros/s/AKfycbyg2j4bFVGlCJl_n3ehdnAGTfOciFARRFby9a60g0WEM_NPLtwaW3TOLReIbJOEGahn/exec";
  var next=back+"done="+step;
  var vi=function(){return document.documentElement.lang==="vi";};
  function b64(file){return new Promise(function(res,rej){var r=new FileReader();r.onload=function(){res(String(r.result).split(",")[1]||"")};r.onerror=rej;r.readAsDataURL(file);});}
  f.addEventListener("submit",function(ev){
    ev.preventDefault();
    var inputs=[].slice.call(f.querySelectorAll('input[type=file]'));
    if(inputs.some(function(i){return i.files[0]&&i.files[0].size>5e6})){alert(vi()?"Một tệp lớn hơn 5 MB. Hãy giảm dung lượng hoặc email đến festival@thetravelingchurch.com.":"One of your files is over 5 MB. Please make it smaller or email it to festival@thetravelingchurch.com.");return;}
    var btn=f.querySelector('button[type=submit]'), label=btn.textContent; btn.disabled=true; btn.textContent=vi()?"Đang gửi…":"Sending…";
    var fields={}, jobs=[];
    new FormData(f).forEach(function(v,k){
      if(typeof v==="string"){(fields[k]=fields[k]||[]).push(v);}
      else if(v&&v.size){jobs.push(b64(v).then(function(d){return {field:k,name:v.name,type:v.type||"application/octet-stream",data:d};}));}
    });
    Promise.all(jobs).then(function(files){
      return fetch(URL_,{method:"POST",mode:"no-cors",headers:{"Content-Type":"text/plain;charset=utf-8"},body:JSON.stringify({fields:fields,files:files})});
    }).then(function(){location.href=next;}).catch(function(){
      btn.disabled=false; btn.textContent=label;
      alert(vi()?"Không gửi được. Kiểm tra kết nối và thử lại.":"That didn't send. Check your connection and try again.");
    });
  });
})();
</script>""")
    o.append(foot())
    open(os.path.join(ROOT, "vendor-step.html"), "w").write("\n".join(o))


if __name__ == "__main__":
    pack()
    portal()
    steps()
    print("built vendor-pack, vendor-portal, vendor-step;", len(VI), "VI strings")
