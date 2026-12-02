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
H2 = f"margin: 0 0 24px; font-family: {OSW}; font-weight: 700; font-size: clamp(34px, 4.6vw, 60px); line-height: 1.04; text-transform: uppercase; filter: url(#op-rough)"
H3 = f"margin: 0 0 8px; font-family: {OSW}; font-weight: 700; font-size: 24px; line-height: 1.15; text-transform: uppercase"
CARD = f"background: {PAPER}; border: 3px solid {INK}; padding: 24px 26px"
BTN = f"display: inline-flex; align-items: center; height: 56px; padding: 0 28px; background: {INK}; color: {PAPER}; font-family: {OSW}; font-weight: 700; font-size: 20px; letter-spacing: 3px; text-transform: uppercase; text-decoration: none; transform: rotate(-1deg)"
TAGSTYLE = f"display: inline-block; margin: 0 0 20px; background: {INK}; color: {PAPER}; font-family: {OSW}; font-weight: 600; font-size: 15px; letter-spacing: 3px; padding: 5px 12px; text-transform: uppercase"
EXTRA_CSS = "<style>.op-sec{max-width:1000px;margin:0 auto;padding:72px 5% 0}.op-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:18px}.op-list{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:12px}.op-list li{padding-left:28px;position:relative}.op-list li:before{content:'';position:absolute;left:0;top:.55em;width:12px;height:12px;background:#161412;transform:rotate(45deg)}@media (max-width:700px){.op-sec{padding-top:56px}}</style>"


def band(color, tag_en, tag_vi, title_en, title_vi, intro_en, intro_vi):
    return (f'<section class="op-band" style="background: {color}; padding: 72px 5% 120px; clip-path: polygon(0 0, 100% 0, 100% 94%, 84% 100%, 61% 96%, 38% 100%, 17% 96%, 0 99%)">\n'
            f'<div style="max-width: 1000px; margin: 0 auto"><p style="{TAGSTYLE}">{t(tag_en, tag_vi)}</p>'
            f'<h1 style="margin: 0; font-family: {OSW}; font-weight: 700; font-size: clamp(44px, 8vw, 104px); line-height: 1; text-transform: uppercase; filter: url(#op-rough)">{t(title_en, title_vi)}</h1>'
            f'<p style="margin: 24px 0 0; max-width: 660px; font-size: 21px">{t(intro_en, intro_vi)}</p></div>\n</section>')


def head(title, intro, noindex=False):
    h = HEAD.format(tag=title, intro=html.escape(intro))
    h = h.replace('href="/#involved"', 'href="/#vendors"')
    extra = EXTRA_CSS + ('\n<meta name="robots" content="noindex">' if noindex else "")
    return h.replace("</head>", extra + "\n</head>")


def foot():
    strings = "window.OP_VI_EXTRA = " + json.dumps(VI, ensure_ascii=False, indent=0) + ";"
    return FOOT.replace('<script src="assets/i18n.js"></script>', f'<script>{strings}</script>\n<script src="assets/i18n.js"></script>')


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
                ("Water access nearby", "Nguồn nước gần gian hàng", False),
                ("Waste and recycling stations", "Điểm thu gom rác và tái chế", False),
                ("Wristbands for your staff", "Vòng tay cho nhân viên của bạn", True),
                ("Your stall listed in the festival guide", "Gian hàng của bạn có trong cẩm nang lễ hội", False)]
    bring = [("Your stall setup: tent, tables, counter", "Dụng cụ dựng gian hàng: lều, bàn, quầy"),
             ("Your equipment and stock", "Thiết bị và hàng hóa của bạn"),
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
             ("Label every dish: vegetarian, vegan, halal, contains pork, contains alcohol. Every guest, of every faith, should be able to eat with confidence.", "Ghi nhãn mọi món: chay, thuần chay, halal, có thịt heo, có cồn. Mọi vị khách, thuộc mọi đức tin, đều có thể ăn yên tâm."),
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

    o.append(f'<section class="op-sec" style="padding-bottom: 104px; text-align: center"><h2 style="{H2}">{t("Ready to sell?", "Sẵn sàng bán hàng?")}</h2><a href="vendors.html" style="{BTN}">{t("Apply now", "Đăng ký ngay")}</a></section>')
    o.append("</main>")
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
             ("booth", "Booth needs", "Nhu cầu gian hàng", "Size, power, water, gas, and a photo of your setup.", "Kích thước, điện, nước, gas và ảnh gian hàng của bạn.", BLUE),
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
    o.append(f'<section class="op-sec" style="padding-bottom: 104px; display: flex; flex-wrap: wrap; gap: 18px 28px; align-items: center"><a href="vendor-pack.html" style="{BTN}; background: {YEL}; color: {INK}; border: 3px solid {INK}">{t("Read the vendor pack", "Đọc cẩm nang gian hàng")}</a>'
             f'<p style="margin: 0">{t("Stuck on anything? Email", "Cần hỗ trợ? Email")} <a href="mailto:festival@thetravelingchurch.com">festival@thetravelingchurch.com</a></p></section>')
    o.append("</main>")
    o.append("""<script>
(function(){
  var q=new URLSearchParams(location.search), v=q.get("v")||"", n=q.get("n");
  if(n) document.getElementById("op-vname").textContent=n;
  var done=[]; try{done=JSON.parse(localStorage.getItem("op-vendor-"+v)||"[]")}catch(e){}
  var steps=document.querySelectorAll(".op-step");
  steps.forEach(function(li){
    var k=li.getAttribute("data-step"), a=li.querySelector(".op-start");
    a.href="vendor-step.html?step="+k+(v?"&v="+encodeURIComponent(v):"")+(n?"&n="+encodeURIComponent(n):"");
    if(done.indexOf(k)>-1){ li.setAttribute("data-done","1"); var s=li.querySelector(".op-status"); s.style.background="#161412"; s.style.color="#F1EADB"; s.setAttribute("data-en","Done"); s.textContent="Done"; li.querySelector(".op-check").innerHTML="&#10003;"; a.style.opacity=".55"; }
  });
  var d=document.querySelectorAll('.op-step[data-done="1"]').length;
  document.getElementById("op-done").textContent=d; document.getElementById("op-total").textContent=steps.length;
  document.getElementById("op-bar").style.width=(100*d/steps.length)+"%";
})();
</script>""")
    t("Done", "Đã xong")
    o.append(foot())
    open(os.path.join(ROOT, "vendor-portal.html"), "w").write("\n".join(o))


if __name__ == "__main__":
    pack()
    portal()
    print("built vendor-pack.html, vendor-portal.html;", len(VI), "VI strings")
