"""Builds sponsors.html: the sponsorship menu. Sponsors pick placements a la carte and send a package.

Every item shows "Price on request". To mark an item as running low or gone, set its status below:
None, "almost" (Almost gone) or "sold" (Sold out).
"""
import html, os
import build_vendor as bv
from build_vendor import t, H2, H3, BTN, F, SUB, band
from build_pages import INK, PAPER, PINK, YEL, TURQ, BLUE, OSW, LABEL

ROOT = bv.ROOT

# key, name (en, vi), line (en, vi), how many (en, vi), status
GROUPS = [
    (("Headline sponsorships", "Tài trợ chính"), YEL, [
        ("tour-title", ("Tour title partner", "Đối tác danh hiệu toàn chuyến"),
         ("Your name on Open Palms in all three cities: Da Nang, Abu Dhabi and the Holy Land.", "Tên của bạn gắn với Open Palms tại cả ba thành phố: Đà Nẵng, Abu Dhabi và Đất Thánh."),
         ("Only 1", "Chỉ 1"), None),
        ("presenting", ("Da Nang presenting partner", "Đối tác giới thiệu tại Đà Nẵng"),
         ("“Open Palms Da Nang, presented by you.” On every stage, wristband, post and page.", "“Open Palms Đà Nẵng, giới thiệu bởi bạn.” Trên mọi sân khấu, vòng tay, bài đăng và trang web."),
         ("Only 1", "Chỉ 1"), None),
    ]),
    (("Open Palms Week and club nights", "Tuần lễ Open Palms và các đêm nhạc"), PINK, [
        ("session-night", ("Host one club night", "Tài trợ một đêm nhạc"),
         ("Sponsor a single Open Palms Session. Your name on that night’s poster, stage and video.", "Tài trợ một đêm Open Palms Session. Tên bạn trên áp phích, sân khấu và video của đêm đó."),
         ("Per night", "Mỗi đêm"), None),
        ("week", ("Open Palms Week partner", "Đối tác Tuần lễ Open Palms"),
         ("The whole week around the festival: pre-parties across Da Nang, nightly after-parties and city events. “Open Palms Week, presented by you” on all of it.", "Cả tuần quanh lễ hội: tiệc mở màn khắp Đà Nẵng, tiệc sau mỗi đêm và các sự kiện trong thành phố. “Tuần lễ Open Palms, giới thiệu bởi bạn” trên tất cả."),
         ("Only 1", "Chỉ 1"), None),
        ("afterparty", ("Official after-party sponsor", "Nhà tài trợ tiệc sau lễ hội chính thức"),
         ("After each festival night, the party moves to a partner club. “Official Open Palms after-party, hosted by you.”", "Sau mỗi đêm lễ hội, bữa tiệc tiếp tục tại một câu lạc bộ đối tác. “Tiệc sau lễ hội chính thức của Open Palms, do bạn tổ chức.”"),
         ("3: one each night", "3: mỗi đêm một"), None),
        ("sessions", ("Club night series sponsor", "Nhà tài trợ chuỗi đêm nhạc"),
         ("Open Palms Sessions: small club nights with local artists at Da Nang venues, in the months before the festival. Your name on every poster, stage and video.", "Open Palms Sessions: những đêm nhạc nhỏ cùng nghệ sĩ địa phương tại các địa điểm ở Đà Nẵng, trong những tháng trước lễ hội. Tên bạn trên mọi áp phích, sân khấu và video."),
         ("Only 1", "Chỉ 1"), None),
    ]),
    (("On the grounds", "Tại khu lễ hội"), TURQ, [
        ("stage", ("Stage naming", "Đặt tên sân khấu"),
         ("A stage carries your name all weekend, on screens, signs and the lineup.", "Một sân khấu mang tên bạn suốt lễ hội, trên màn hình, biển hiệu và lịch biểu diễn."),
         ("3 stages", "3 sân khấu"), None),
        ("pavilion", ("Prayer Pavilion partner", "Đối tác Nhà cầu nguyện"),
         ("Support a space for each faith to pray or meditate in its own way. Quiet, respectful recognition at the heart of the grounds.", "Hỗ trợ không gian để mỗi đức tin cầu nguyện hoặc thiền theo cách riêng. Ghi nhận nhẹ nhàng, trang trọng tại trung tâm khu lễ hội."),
         ("Only 1", "Chỉ 1"), None),
        ("arch", ("Entrance arch", "Cổng chào"),
         ("Every guest walks under your name, every day. The most photographed spot on site.", "Mọi vị khách đi qua tên bạn mỗi ngày. Nơi được chụp ảnh nhiều nhất."),
         ("Only 1", "Chỉ 1"), None),
        ("wristbands", ("Wristbands", "Vòng tay"),
         ("Your logo on every guest’s wrist, all weekend.", "Logo của bạn trên tay mọi vị khách, suốt lễ hội."),
         ("Only 1", "Chỉ 1"), None),
        ("water", ("Water stations", "Trạm nước"),
         ("Free water for every guest, under your name.", "Nước miễn phí cho mọi vị khách, mang tên bạn."),
         ("All stations", "Tất cả các trạm"), None),
        ("shade", ("Shade and cooling zones", "Khu bóng mát"),
         ("Shelter from the Da Nang sun, under your name.", "Nơi tránh nắng Đà Nẵng, mang tên bạn."),
         ("2 zones", "2 khu"), None),
        ("charging", ("Phone charging tent", "Lều sạc điện thoại"),
         ("Where everyone goes when their battery dies. Your brand, your hosts.", "Nơi ai cũng ghé khi điện thoại hết pin. Thương hiệu của bạn, người của bạn."),
         ("Only 1", "Chỉ 1"), None),
        ("booth", ("Activation booth", "Gian trải nghiệm"),
         ("Your own space to sample, demo and meet thousands of guests.", "Không gian riêng để cho dùng thử, trình diễn và gặp hàng nghìn vị khách."),
         ("6–10 spaces", "6–10 gian"), None),
        ("screen", ("Stage screen spot", "Quảng cáo trên màn hình sân khấu"),
         ("Your spot on the big screens between sets.", "Vị trí của bạn trên màn hình lớn giữa các tiết mục."),
         ("5 spots", "5 vị trí"), None),
    ]),
    (("Moments and content", "Khoảnh khắc và nội dung"), PINK, [
        ("sunset", ("Sunset moment", "Khoảnh khắc hoàng hôn"),
         ("Each evening the music pauses for the sunset, brought to you by you.", "Mỗi chiều, âm nhạc dừng lại đón hoàng hôn, do bạn mang đến."),
         ("3: one each day", "3: mỗi ngày một"), None),
        ("interviews", ("Artist interview series", "Chuỗi phỏng vấn nghệ sĩ"),
         ("Our artists on faith, music and peace. Your name opens every episode.", "Nghệ sĩ nói về đức tin, âm nhạc và hòa bình. Tên bạn mở đầu mỗi tập."),
         ("1 series", "1 chuỗi"), None),
    ]),
    (("Online", "Trực tuyến"), BLUE, [
        ("social", ("Social post bundle", "Gói bài đăng mạng xã hội"),
         ("Posts and stories about you on Open Palms channels.", "Bài đăng và story về bạn trên các kênh của Open Palms."),
         ("10 bundles", "10 gói"), None),
        ("web", ("Website and newsletter", "Website và bản tin"),
         ("Your logo on our site and in every email to our list.", "Logo của bạn trên website và trong mọi email gửi danh sách của chúng tôi."),
         ("Open", "Không giới hạn"), None),
        ("wall", ("Sponsor wall", "Bức tường nhà tài trợ"),
         ("For local businesses: your name on the sponsor wall at the entrance.", "Dành cho doanh nghiệp địa phương: tên bạn trên bức tường nhà tài trợ ở lối vào."),
         ("20 places", "20 vị trí"), None),
    ]),
]
# Rough size of each placement, $ (smallest) to $$$$ (biggest). Shown in place of a price.
LEVEL = {"tour-title": 4, "presenting": 4,
         "session-night": 1, "sessions": 2, "afterparty": 2, "week": 3,
         "stage": 3, "pavilion": 2, "arch": 3, "wristbands": 3, "water": 2, "shade": 2, "charging": 1, "booth": 2, "screen": 1,
         "sunset": 2, "interviews": 2,
         "social": 1, "web": 1, "wall": 1}
STATUS = {None: None, "almost": ("Almost gone", "Sắp hết", PINK), "sold": ("Sold out", "Đã hết", INK)}

CSS = """<style>
.op-items{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:18px}
.op-items.op-big{grid-template-columns:repeat(auto-fill,minmax(360px,1fr))}
.op-item{position:relative;text-align:left;display:flex;flex-direction:column;gap:10px;padding:22px 22px 20px;border:3px solid #161412;background:#F1EADB;color:#161412;font:inherit;cursor:pointer;transition:transform .12s ease,box-shadow .12s ease,background .12s ease}
.op-item:hover{transform:translate(-2px,-2px);box-shadow:5px 6px 0 #161412}
.op-item[aria-pressed="true"]{background:var(--c);box-shadow:5px 6px 0 #161412;transform:rotate(-.6deg)}
.op-item[disabled]{opacity:.45;cursor:not-allowed;box-shadow:none;transform:none}
.op-tick{position:absolute;top:16px;right:16px;width:30px;height:30px;border:3px solid #161412;background:#F1EADB;display:flex;align-items:center;justify-content:center;font-weight:700;font-size:18px}
.op-item[aria-pressed="true"] .op-tick{background:#161412;color:#F1EADB}
.op-name{font-family:'Oswald','Arial Narrow',sans-serif;font-weight:700;font-size:24px;line-height:1.1;text-transform:uppercase;padding-right:40px}
.op-meta{display:flex;flex-wrap:wrap;gap:12px;align-items:flex-end;margin-top:auto;padding-top:6px;font-family:'Oswald','Arial Narrow',sans-serif;font-weight:600;font-size:14px;letter-spacing:2px;text-transform:uppercase}
.op-left{display:flex;flex-wrap:wrap;gap:8px;align-items:center}
.op-price{margin-left:auto;display:flex;flex-direction:column;align-items:flex-end;gap:5px;text-align:right}
.op-lvl{display:inline-flex;font-size:22px;font-weight:700;line-height:1}
.op-d{display:inline-block;width:.62em;text-align:center}
.op-off{opacity:.25}
.op-por{font-size:11px;letter-spacing:1.5px;opacity:.75;white-space:nowrap}
.op-chip{border:2px solid #161412;padding:2px 8px;background:#F1EADB;white-space:nowrap}
.op-flag{padding:3px 9px;color:#F1EADB}
#op-bar{position:fixed;left:50%;bottom:18px;transform:translate(-50%,140%);transition:transform .25s ease;z-index:20;display:flex;gap:16px;align-items:center;background:#161412;color:#F1EADB;padding:12px 14px 12px 22px;box-shadow:0 8px 0 rgba(22,20,18,.18);max-width:calc(100% - 32px);box-sizing:border-box}
#op-bar.on{transform:translate(-50%,0)}
#op-bar a{background:#FFD23F;color:#161412;text-decoration:none;font-family:'Oswald','Arial Narrow',sans-serif;font-weight:700;letter-spacing:2px;text-transform:uppercase;padding:10px 16px;white-space:nowrap}
.op-picked{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:8px}
.op-picked li{display:flex;justify-content:space-between;gap:12px;align-items:center;border-bottom:2px dashed #161412;padding:8px 0}
.op-picked button{border:0;background:none;font:inherit;text-decoration:underline;cursor:pointer;color:#161412}
#op-sform button[type=submit]{transition:transform .08s ease,box-shadow .08s ease;box-shadow:5px 6px 0 #FF4F93}
#op-sform button[type=submit]:active{transform:translate(4px,5px) rotate(-1deg)!important;box-shadow:0 0 0 #FF4F93}
#op-sform button[disabled]{opacity:.85;cursor:wait;animation:op-pulse .9s ease-in-out infinite}
@keyframes op-pulse{50%{box-shadow:5px 6px 0 #FFD23F}}
@keyframes op-pop{0%{transform:scale(.6) rotate(-6deg);opacity:0}60%{transform:scale(1.04) rotate(1deg);opacity:1}100%{transform:scale(1) rotate(-1deg)}}
#op-sent.on{display:block!important;animation:op-pop .5s cubic-bezier(.2,.9,.3,1.3) both}
@media (max-width:700px){.op-items.op-big{grid-template-columns:1fr}#op-bar{width:calc(100% - 32px);justify-content:space-between}}
</style>"""


def item(key, name, line, qty, status, color):
    st = STATUS[status]
    flag = f'<span class="op-flag" style="background: {st[2]}">{t(st[0], st[1])}</span>' if st else ""
    dis = " disabled" if status == "sold" else ""
    lv = LEVEL[key]
    lvl = (f'<span class="op-lvl" role="img" aria-label="{t(f"Size {lv} of 4", f"Quy mô {lv} trên 4")}">'
           + "".join(f'<span class="op-d{"" if k < lv else " op-off"}" aria-hidden="true">$</span>' for k in range(4)) + '</span>')
    return (f'<button type="button" class="op-item" data-key="{key}" data-en="{html.escape(name[0])}" aria-pressed="false" style="--c: {color}"{dis}>'
            f'<span class="op-tick" aria-hidden="true"></span>'
            f'<span class="op-name">{t(*name)}</span><span>{t(*line)}</span>'
            f'<span class="op-meta"><span class="op-left"><span class="op-chip">{t(*qty)}</span>{flag}</span>'
            f'<span class="op-price">{lvl}<span class="op-por">{t("Price on request", "Giá theo yêu cầu")}</span></span></span></button>')


def build():
    o = [bv.head("Sponsors", "Build your own Open Palms sponsorship: pick the placements you want and send us your package.").replace('href="/#vendors"', 'href="/#involved"')]
    t("Sponsors | Open Palms Festival", "Nhà tài trợ | Lễ hội Open Palms")
    o[0] = o[0].replace("</head>", CSS + "\n</head>")
    o.append("<main>")
    o.append(band(TURQ, "Sponsors", "Nhà tài trợ", "Build your sponsorship package.", "Xây dựng gói tài trợ của bạn.",
                  "No fixed tiers. Pick exactly the placements you want, send us your package, and we’ll come back with pricing and a call.",
                  "Không có gói cố định. Chọn đúng những vị trí bạn muốn, gửi gói của bạn, chúng tôi sẽ phản hồi báo giá và hẹn trao đổi."))

    why = [("A first of its kind", "Lần đầu tiên", "A music festival for peace between religions. A story people share.", "Lễ hội âm nhạc vì hòa bình giữa các tôn giáo. Một câu chuyện ai cũng muốn chia sẻ."),
           ("Three cities", "Ba thành phố", "Da Nang first, then Abu Dhabi and the Holy Land. Grow with us from day one.", "Đà Nẵng trước, rồi Abu Dhabi và Đất Thánh. Đồng hành cùng chúng tôi từ ngày đầu."),
           ("In writing", "Rõ ràng bằng văn bản", "Every placement you choose is listed in your agreement. You know exactly what you get.", "Mọi vị trí bạn chọn đều ghi rõ trong thỏa thuận. Bạn biết chính xác mình nhận được gì.")]
    o.append('<section style="max-width: 1000px; margin: -64px auto 0; padding: 0 5%; position: relative"><div class="op-grid">')
    for i, (h, hv, b, bvv) in enumerate(why):
        rot = ["-.8deg", ".6deg", "-.4deg"][i]
        o.append(f'<div style="{bv.CARD}; transform: rotate({rot})"><p style="{H3}">{t(h, hv)}</p><p style="margin: 0">{t(b, bvv)}</p></div>')
    o.append("</div></section>")

    steps = [("Pick", "Chọn", "Tap the placements you want. Mix and match."), ("Send", "Gửi", "Add your details and send us your package."), ("Talk", "Trao đổi", "We reply within 2 business days with pricing and a call.")]
    t("Tap the placements you want. Mix and match.", "Chạm vào những vị trí bạn muốn. Kết hợp tùy ý.")
    t("Add your details and send us your package.", "Điền thông tin và gửi gói của bạn.")
    t("We reply within 2 business days with pricing and a call.", "Chúng tôi phản hồi trong 2 ngày làm việc kèm báo giá và lịch trao đổi.")
    o.append(f'<section class="op-sec"><ol style="margin: 0; padding: 0; list-style: none; display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 18px">')
    for i, (h, hv, b) in enumerate(steps):
        o.append(f'<li style="display: flex; gap: 16px; align-items: flex-start"><span style="flex: 0 0 48px; height: 48px; display: flex; align-items: center; justify-content: center; background: {[PINK, YEL, BLUE][i]}; border: 3px solid {INK}; font-family: {OSW}; font-weight: 700; font-size: 22px; transform: rotate({2 if i % 2 else -2}deg)">{i + 1}</span>'
                 f'<div><p style="{H3}; margin-bottom: 2px">{t(h, hv)}</p><p style="margin: 0">{html.escape(b)}</p></div></li>')
    o.append("</ol></section>")

    o.append(f'<p class="op-sec" style="padding-bottom: 0; margin-bottom: -24px; font-family: {OSW}; font-weight: 600; font-size: 15px; letter-spacing: 2px; text-transform: uppercase">{t("$ to $$$$ shows the size of each placement. Exact pricing on request.", "$ đến $$$$ cho biết quy mô của từng vị trí. Giá cụ thể theo yêu cầu.")}</p>')
    for gi, (gname, color, items) in enumerate(GROUPS):
        big = " op-big" if gi == 0 else ""
        o.append(f'<section class="op-sec"><h2 style="{H2}">{t(*gname)}</h2><div class="op-items{big}">')
        for key, name, line, qty, status in items:
            o.append(item(key, name, line, qty, status, color))
        o.append("</div></section>")

    # package + form
    o.append(f'<section id="op-package" class="op-sec" style="padding-bottom: 120px"><h2 style="{H2}">{t("Your package", "Gói của bạn")}</h2>')
    o.append(f'<form class="op-form" id="op-sform" method="POST" style="background: {PAPER}; border: 3px solid {INK}; padding: 36px; display: flex; flex-wrap: wrap; gap: 20px; align-items: flex-start">')
    o.append('<input type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" style="display: none">\n<input type="hidden" name="interest" id="op-interest" value="">\n<input type="hidden" name="lang" id="op-lang-field" value="en">')
    o.append(f'<div style="flex: 1 1 100%"><p id="op-empty" style="margin: 0; font-weight: 600">{t("Nothing picked yet. Tap the placements above, or just send your details and we’ll help you choose.", "Chưa chọn gì. Hãy chạm vào các vị trí ở trên, hoặc chỉ cần gửi thông tin, chúng tôi sẽ giúp bạn chọn.")}</p><ul id="op-picked" class="op-picked"></ul></div>')
    o.append(SUB("Your details", "Thông tin của bạn"))
    o.extend([
        F("text", "company", ("Company or organisation", "Công ty hoặc tổ chức"), True),
        F("text", "name", ("Your name", "Tên của bạn"), True),
        F("email", "email", ("Email", "Email"), True, ("you@company.com", "ban@congty.com")),
        F("tel", "phone", ("Phone", "Điện thoại"), False, ("+84 …", "+84 …")),
        F("tel", "whatsapp", ("WhatsApp (if different)", "WhatsApp (nếu khác)"), False, ("+84 …", "+84 …")),
        F("tel", "zalo", ("Zalo (if different)", "Zalo (nếu khác)"), False, ("+84 …", "+84 …")),
        F("text", "website", ("Website", "Website"), False, ("company.com", "congty.com")),
        F("textarea", "message", ("Anything else", "Ghi chú khác"), False, ("Budget range, timing, ideas for your activation, or something you don’t see above.", "Ngân sách dự kiến, thời gian, ý tưởng hoạt động, hoặc điều bạn không thấy ở trên.")),
    ])
    o.append(f'<div style="flex: 1 1 100%; margin-top: 8px"><button type="submit" style="height: 56px; padding: 0 28px; border: 0; background: {INK}; color: {PAPER}; font-family: {OSW}; font-weight: 700; font-size: 20px; letter-spacing: 3px; text-transform: uppercase; cursor: pointer; transform: rotate(-1deg)">{t("Send my package", "Gửi gói của tôi")}</button><p id="op-form-msg" role="alert" style="display: none; margin: 14px 0 0; font-weight: 700; background: {YEL}; border: 3px solid {INK}; padding: 10px 14px"></p></div>')
    o.append("</form>")
    o.append(f'<div id="op-sent" tabindex="-1" style="display: none; background: {TURQ}; border: 3px solid {INK}; padding: 40px 36px; box-shadow: 8px 10px 0 {INK}">'
             f'<p style="margin: 0 0 14px; display: inline-block; background: {INK}; color: {PAPER}; font-family: {OSW}; font-weight: 600; font-size: 14px; letter-spacing: 3px; padding: 4px 10px; text-transform: uppercase">{t("Sent", "Đã gửi")}</p>'
             f'<h3 style="margin: 0; font-family: {OSW}; font-weight: 700; font-size: clamp(40px, 7vw, 76px); line-height: 1.12; text-transform: uppercase; filter: url(#op-rough)">{t("Package sent!", "Đã gửi gói!")}</h3>'
             f'<p style="margin: 18px 0 0; font-size: 20px; max-width: 560px">{t("Check your inbox: your confirmation is on its way. Your point person will reach out within 2 business days.", "Kiểm tra hộp thư: email xác nhận đang được gửi. Người phụ trách sẽ liên hệ bạn trong vòng 2 ngày làm việc.")}</p>'
             f'<ul id="op-sent-list" class="op-picked" style="margin-top: 18px"></ul>'
             f'<a href="/" style="display: inline-block; margin-top: 22px; color: {INK}; font-family: {OSW}; font-weight: 600; letter-spacing: 2px; text-transform: uppercase">{t("Back to the site", "Về trang chủ")}</a></div>')
    o.append("</section>")
    o.append(f'<div id="op-bar" role="status"><span><b id="op-count">0</b> <span id="op-count-word">{t("picked", "đã chọn")}</span></span><a href="#op-package">{t("Review package", "Xem gói")} &rarr;</a></div>')
    t("Remove", "Bỏ")
    o.append("</main>")
    o.append("""<script>
(function(){
  var items=[].slice.call(document.querySelectorAll(".op-item")), list=document.getElementById("op-picked"),
      empty=document.getElementById("op-empty"), field=document.getElementById("op-interest"),
      bar=document.getElementById("op-bar"), count=document.getElementById("op-count");
  var vi=function(){return document.documentElement.lang==="vi";};
  function render(){
    var on=items.filter(function(b){return b.getAttribute("aria-pressed")==="true";});
    field.value=on.map(function(b){return b.getAttribute("data-en");}).join(", ");
    count.textContent=on.length; bar.classList.toggle("on",on.length>0);
    empty.style.display=on.length?"none":"block";
    list.innerHTML="";
    on.forEach(function(b){
      var li=document.createElement("li"), name=document.createElement("span"), rm=document.createElement("button");
      name.textContent=b.querySelector(".op-name").textContent; name.style.fontWeight="600";
      rm.type="button"; rm.textContent=vi()?"Bỏ":"Remove";
      rm.addEventListener("click",function(){b.setAttribute("aria-pressed","false");b.querySelector(".op-tick").textContent="";render();});
      li.appendChild(name); li.appendChild(rm); list.appendChild(li);
    });
  }
  items.forEach(function(b){
    b.addEventListener("click",function(){
      var on=b.getAttribute("aria-pressed")!=="true";
      b.setAttribute("aria-pressed",on?"true":"false");
      b.querySelector(".op-tick").textContent=on?"\\u2713":"";
      render();
    });
  });
  var pick=new URLSearchParams(location.search).get("pick");
  if(pick) pick.split(",").forEach(function(k){var b=document.querySelector('.op-item[data-key="'+k+'"]'); if(b&&!b.disabled){b.click();}});
  document.addEventListener("op-lang",render);
  var lf=document.getElementById("op-lang-field"), sb=document.querySelector('#op-package button[type=submit]');
  var msg=document.getElementById("op-form-msg"), form=document.querySelector("#op-package form");
  form.addEventListener("submit",function(ev){ev.preventDefault(); if(ev.submitter!==sb) sb.click();});
  if(sb) sb.addEventListener("click",function(ev){
    var chosen=null; try{chosen=localStorage.getItem("op-lang");}catch(e){}
    var ql=new URLSearchParams(location.search).get("lang");
    lf.value=(ql||chosen||(vi()?"vi":"en"))==="vi"?"vi":"en";
    var bad=[].slice.call(form.querySelectorAll("input,textarea,select")).filter(function(el){return el.willValidate&&!el.checkValidity();});
    if(bad.length){
      ev.preventDefault();
      var names=bad.map(function(el){var l=form.querySelector('label[for="'+el.id+'"]');return l?l.firstChild.textContent.trim().toLowerCase():el.name;});
      msg.textContent=(vi()?"Vui lòng điền: ":"Please fill in: ")+names.join(", ")+".";
      msg.style.display="block";
      bad.forEach(function(el){el.style.outline="3px solid #FF4F93";el.addEventListener("input",function(){el.style.outline="";},{once:true});});
      bad[0].scrollIntoView({behavior:"smooth",block:"center"}); setTimeout(function(){bad[0].focus();},300);
      return;
    }
    ev.preventDefault();
    if(form.querySelector('[name=_honey]').value) return;
    msg.style.display="none";
    var label=sb.textContent; sb.disabled=true; sb.textContent=vi()?"Đang gửi…":"Sending…";
    var data=new URLSearchParams(new FormData(form)); data.append("_sheet","Sponsors");
    fetch("https://script.google.com/macros/s/AKfycbyg2j4bFVGlCJl_n3ehdnAGTfOciFARRFby9a60g0WEM_NPLtwaW3TOLReIbJOEGahn/exec",{method:"POST",mode:"no-cors",body:data})
    .then(function(){
      var sl=document.getElementById("op-sent-list"); sl.innerHTML="";
      items.filter(function(b){return b.getAttribute("aria-pressed")==="true";}).forEach(function(b){var li=document.createElement("li");li.textContent="\u2713  "+b.querySelector(".op-name").textContent;li.style.fontWeight="600";sl.appendChild(li);});
      form.style.display="none"; bar.classList.remove("on"); bar.style.display="none";
      var sent=document.getElementById("op-sent"); sent.classList.add("on");
      document.getElementById("op-package").scrollIntoView({behavior:"smooth",block:"start"}); sent.focus({preventScroll:true});
    }).catch(function(){
      sb.disabled=false; sb.textContent=label;
      msg.textContent=vi()?"Không gửi được. Kiểm tra kết nối và thử lại.":"That didn't send. Check your connection and try again.";
      msg.style.display="block";
    });
  });
  render();
})();
</script>""")
    o.append(bv.foot())
    open(os.path.join(ROOT, "sponsors.html"), "w").write("\n".join(o))


if __name__ == "__main__":
    build()
    print("built sponsors.html;", len(bv.VI), "VI strings")
