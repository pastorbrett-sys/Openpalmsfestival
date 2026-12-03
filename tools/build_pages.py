"""Builds artists.html, sponsors.html and volunteers.html from one template."""
import html, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INK, PAPER, PINK, YEL, TURQ, BLUE = "#161412", "#F1EADB", "#FF4F93", "#FFD23F", "#1FB8A6", "#4FA9E3"
OSW = "'Oswald', 'Arial Narrow', sans-serif"
LABEL = f"font-family: {OSW}; font-weight: 600; font-size: 15px; letter-spacing: 2px; text-transform: uppercase"
FIELD = f"box-sizing: border-box; width: 100%; height: 54px; padding: 0 14px; border: 3px solid {INK}; background: {PAPER}; color: {INK}; font: inherit"


def field(kind, fid, name, label, required=False, placeholder="", options=None, full=False, hint=""):
    req = " required" if required else ""
    star = "" if required else ' <span style="font-weight: 400; letter-spacing: 1px; text-transform: none">(optional)</span>'
    ph = f' placeholder="{html.escape(placeholder)}"' if placeholder else ""
    flex = "1 1 100%" if full else "1 1 240px"
    if kind == "select":
        opts = '<option value="">Choose one</option>' + "".join(f"<option>{html.escape(o)}</option>" for o in options)
        ctl = f'<select id="{fid}" name="{name}"{req} style="{FIELD}">{opts}</select>'
    elif kind == "textarea":
        ctl = f'<textarea id="{fid}" name="{name}" rows="4"{req}{ph} style="box-sizing: border-box; width: 100%; padding: 12px 14px; border: 3px solid {INK}; background: {PAPER}; color: {INK}; font: inherit; resize: vertical"></textarea>'
    elif kind == "checks":
        boxes = "".join(
            f'<label style="display: flex; gap: 10px; align-items: center; min-height: 44px; padding: 0 14px; border: 3px solid {INK}; cursor: pointer"><input type="checkbox" name="{name}" value="{html.escape(o)}" style="width: 20px; height: 20px; accent-color: {INK}; margin: 0">{html.escape(o)}</label>'
            for o in options)
        ctl = f'<div style="display: flex; flex-wrap: wrap; gap: 10px">{boxes}</div>'
        return f'<fieldset style="flex: {flex}; display: flex; flex-direction: column; gap: 6px; margin: 0; padding: 0; border: 0"><legend style="{LABEL}; padding: 0; margin-bottom: 6px">{label}{star}</legend>{ctl}</fieldset>'
    else:
        ctl = f'<input id="{fid}" name="{name}" type="{kind}"{req}{ph} style="{FIELD}">'
    h = f'<p style="margin: 0; font-size: 15px">{hint}</p>' if hint else ""
    return f'<div style="flex: {flex}; display: flex; flex-direction: column; gap: 6px"><label for="{fid}" style="{LABEL}">{label}{star}</label>{ctl}{h}</div>'


PAGES = {
    "artists": dict(
        color=PINK, tag="Artists", title="Play Open Palms.",
        intro="Any genre, any faith, or none. We’re looking for artists who want to make the case for peace with a stage, a crowd and three days on the beach in Da Nang.",
        notice=("Watch your Instagram.", "We reach out to artists by Instagram DM. If you want to play, keep an eye on your DMs and message requests, and make sure the handle below is right."),
        subject="New Open Palms artist application", button="Send it", thanks="artist",
        fields=[
            ("text", "a-name", "artist_name", "Artist or band name", True, "", None, False, ""),
            ("text", "a-contact", "contact_name", "Your name", True, "", None, False, ""),
            ("email", "a-email", "email", "Email", True, "you@example.com", None, False, ""),
            ("text", "a-ig", "instagram", "Instagram", True, "@yourhandle", None, False, "This is how we’ll contact you."),
            ("text", "a-genre", "genre", "Genre", False, "Worship, hip hop, electronic, folk…", None, False, ""),
            ("text", "a-city", "based_in", "Where you’re based", False, "City, country", None, False, ""),
            ("text", "a-listen", "listen_link", "Where we can hear you", False, "Spotify, SoundCloud, YouTube…", None, True, ""),
            ("textarea", "a-about", "about", "Tell us about you", False, "Your sound, your story, and why this festival matters to you.", None, True, ""),
        ],
        confirm="I’ll keep an eye on my Instagram DMs.",
    ),
    "vendors": dict(
        color=YEL, tag="Vendors", title="Sell at Open Palms.",
        intro="We’re building a market by the sea, with local food, drink and makers from Da Nang and beyond. Three days, thousands of people, one beach.",
        notice=None, subject="New Open Palms vendor application", button="Send application", thanks="vendor",
        fields=[
            ("text", "v2-biz", "business", "Business name", True, "", None, False, ""),
            ("text", "v2-name", "name", "Your name", True, "", None, False, ""),
            ("email", "v2-email", "email", "Email", True, "you@example.com", None, False, ""),
            ("select", "v2-type", "category", "What you sell", True, "", ["Food and drink", "Makers and merch", "Other"], False, ""),
            ("checks", "v2-diet", "dietary", "Food options you offer", False, "", ["Vegetarian", "Vegan", "Halal", "Kosher"], True, ""),
            ("text", "v2-fb", "facebook", "Facebook", False, "Page name or link", None, False, "Your following helps us choose vendors and spread the word."),
            ("text", "v2-tt", "tiktok", "TikTok", False, "@yourshop", None, False, ""),
            ("text", "v2-ig", "instagram", "Instagram", False, "@yourshop", None, False, ""),
            ("text", "v2-web", "website", "Website", False, "yourshop.com", None, False, ""),
            ("tel", "v2-phone", "phone", "Phone", False, "+84 …", None, False, ""),
            ("tel", "v2-wa", "whatsapp", "WhatsApp (if different)", False, "+84 …", None, False, ""),
            ("tel", "v2-zalo", "zalo", "Zalo (if different)", False, "+84 …", None, False, ""),
            ("textarea", "v2-about", "details", "Tell us more", False, "What you sell, your price range, and anything you need for your stall.", None, True, ""),
        ],
        confirm=None,
    ),
    "sponsors": dict(
        color=TURQ, tag="Sponsors", title="Back the weekend.",
        intro="Put your name behind three days that show peace is possible. Stages, the Prayer Pavilion, water stations and the welcome plaza can all carry a partner. Tell us who you are and we’ll send the sponsor deck.",
        notice=None, subject="New Open Palms sponsor enquiry", button="Send enquiry", thanks="sponsor",
        fields=[
            ("text", "s-co", "company", "Company or organisation", True, "", None, False, ""),
            ("text", "s-name", "name", "Your name", True, "", None, False, ""),
            ("email", "s-email", "email", "Email", True, "you@company.com", None, False, ""),
            ("tel", "s-phone", "phone", "Phone", False, "+84 …", None, False, ""),
            ("tel", "s-wa", "whatsapp", "WhatsApp (if different)", False, "+84 …", None, False, ""),
            ("tel", "s-zalo", "zalo", "Zalo (if different)", False, "+84 …", None, False, ""),
            ("text", "s-site", "website", "Website", False, "company.com", None, False, ""),
            ("select", "s-level", "interest", "What interests you", True, "", ["Presenting partner", "Stage partner", "Prayer Pavilion partner", "In-kind (product or services)", "Not sure yet"], False, ""),
            ("textarea", "s-about", "message", "Anything else", False, "Budget range, timing, what you’d like to get out of it.", None, True, ""),
        ],
        confirm=None,
    ),
    "volunteers": dict(
        color=BLUE, tag="Volunteers", title="Help run it.",
        intro="Open Palms runs on people. Help at the gate, on the grounds, at the bars or in the Prayer Pavilion, and be part of the first one in Da Nang.",
        notice=None, subject="New Open Palms volunteer", button="Sign me up", thanks="volunteer",
        fields=[
            ("text", "v-name", "name", "Your name", True, "", None, False, ""),
            ("email", "v-email", "email", "Email", True, "you@example.com", None, False, ""),
            ("tel", "v-phone", "phone", "Phone", False, "+84 …", None, False, ""),
            ("tel", "v-wa", "whatsapp", "WhatsApp (if different)", False, "+84 …", None, False, ""),
            ("tel", "v-zalo", "zalo", "Zalo (if different)", False, "+84 …", None, False, ""),
            ("text", "v-ig", "instagram", "Instagram", False, "@handle", None, False, ""),
            ("text", "v-city", "based_in", "Where you’re based", False, "City, country", None, False, ""),
            ("checks", "v-area", "areas", "Where you’d like to help", False, "", ["Gate and wristbands", "Grounds", "Food and bars", "Prayer Pavilion", "Setup and teardown", "Anywhere"], True, ""),
            ("text", "v-lang", "languages", "Languages you speak", False, "English, Vietnamese…", None, True, ""),
            ("textarea", "v-about", "about", "Anything else", False, "Experience, skills, or why you want to be part of it.", None, True, ""),
        ],
        confirm=None,
    ),
}

HEAD = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{tag} | Open Palms Festival</title>
<meta name="description" content="{intro}">
<meta property="og:title" content="{tag} | Open Palms Festival">
<meta property="og:image" content="https://openpalmsfestival.com/assets/hero.webp">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Oswald:wght@400..700&family=Public+Sans:wght@400;600&display=swap">
<link rel="stylesheet" href="/assets/ui.css?v=3">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/assets/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<script src="/assets/ui.js?v=6" defer></script>
<style>
body{{margin:0;background:#F1EADB;color:#161412;font-family:'Public Sans',Arial,sans-serif;font-size:19px;line-height:1.5}}
a{{color:#161412}}a:hover{{color:#B3134F}}
input:focus,select:focus,textarea:focus{{outline:3px solid var(--op-focus,#4FA9E3);outline-offset:2px}}
@media (max-width:700px){{.op-long{{display:none}}.op-hdr-logo{{height:30px !important}}.op-hdr-right{{gap:12px !important}}#op-back{{font-size:14px !important;letter-spacing:1px !important}}.op-form{{padding:22px !important}}.op-band{{padding-top:48px !important}}}}
</style>
</head>
<body>
<svg aria-hidden="true" width="0" height="0" style="position: absolute">
<filter id="op-rough" x="-8%" y="-15%" width="116%" height="130%" color-interpolation-filters="sRGB">
<feTurbulence type="fractalNoise" baseFrequency="0.004 0.012" numOctaves="1" seed="7" result="t"></feTurbulence>
<feGaussianBlur in="t" stdDeviation="10" result="n"></feGaussianBlur>
<feDisplacementMap in="SourceGraphic" in2="n" scale="7" xChannelSelector="R" yChannelSelector="G" result="d"></feDisplacementMap>
<feGaussianBlur in="d" stdDeviation="1.4" result="s"></feGaussianBlur>
<feComponentTransfer in="s"><feFuncA type="linear" slope="5" intercept="-2"></feFuncA></feComponentTransfer>
</filter>
</svg>
<header style="display: flex; align-items: center; justify-content: space-between; gap: 16px; padding: 18px 5%">
<a id="op-home" href="/" style="display: block"><img class="op-hdr-logo" src="assets/logo-black.png" alt="Open Palms, back to home" style="display: block; height: 40px; width: auto"></a>
<div class="op-hdr-right" style="display: flex; align-items: center; gap: 18px"><button type="button" class="op-lang" aria-pressed="false" aria-label="Chuyển sang tiếng Việt" style="height: 52px; min-width: 52px; box-sizing: border-box; padding: 0 12px; border: 3px solid #161412; background: #F1EADB; color: #161412; font-family: 'Oswald', 'Arial Narrow', sans-serif; font-weight: 600; font-size: 17px; letter-spacing: 2px; cursor: pointer; display: inline-flex; align-items: center; justify-content: center; transform: rotate(-1.5deg)"><span class="op-lang-vi" style="display: flex; align-items: center; gap: 8px"><svg aria-hidden="true" width="30" height="20" viewBox="0 0 30 20" style="display:block"><rect width="30" height="20" fill="#DA251D"/><polygon fill="#FFFF00" points="15,4 16.18,7.64 20,7.64 16.91,9.88 18.09,13.52 15,11.28 11.91,13.52 13.09,9.88 10,7.64 13.82,7.64"/></svg>VI</span><span class="op-lang-en" style="display: none; align-items: center">EN</span></button>
<a id="op-back" href="/#involved" style="font-family: 'Oswald', 'Arial Narrow', sans-serif; font-weight: 600; font-size: 16px; letter-spacing: 2px; text-transform: uppercase; text-decoration: none; padding: 12px 0; white-space: nowrap">&larr; Back<span class="op-long"> to the site</span></a>
</div>
</header>
"""

FOOT = """<script src="assets/sheet.js?v=7"></script>
<script src="assets/i18n.js?v=2"></script>
<script>
if(new URLSearchParams(location.search).get("from")==="links"||/\\/links\\/?(\\?|#|$)/.test(document.referrer)){
  document.getElementById("op-back").href="/links/";
  document.getElementById("op-home").href="/links/";
  var n=document.querySelector('input[name="_next"]'); if(n) n.value+="&back=links";
}
</script>
<footer style="background: #161412; color: #F1EADB; padding: 48px 5% 56px; display: flex; flex-wrap: wrap; gap: 24px 48px; align-items: center; justify-content: space-between">
<a href="/" style="display: block"><img src="assets/logo-paper.png" alt="Open Palms" style="display: block; height: 56px; width: auto"></a>
<p style="margin: 0; font-size: 17px">Contact: <a href="mailto:festival@thetravelingchurch.com" style="color: #FFD23F">festival@thetravelingchurch.com</a></p>
<div style="display: flex; gap: 8px; align-items: center">
<a href="https://www.instagram.com/openpalmsfestival/" aria-label="Open Palms on Instagram" style="width: 48px; height: 48px; display: flex; align-items: center; justify-content: center"><img src="assets/instagram.svg" alt="" style="display: block; width: 28px; height: 28px"></a>
<a href="https://www.tiktok.com/@openpalmsfestival" aria-label="Open Palms on TikTok" style="width: 48px; height: 48px; display: flex; align-items: center; justify-content: center"><img src="assets/tiktok.svg" alt="" style="display: block; width: 28px; height: 28px"></a>
<a href="https://www.facebook.com/openpalmsfestival" aria-label="Open Palms on Facebook" style="width: 48px; height: 48px; display: flex; align-items: center; justify-content: center"><img src="assets/facebook.svg" alt="" style="display: block; width: 28px; height: 28px"></a>
</div>
</footer>
</body>
</html>
"""


def build(slug, p):
    out = [HEAD.format(tag=p["tag"], intro=html.escape(p["intro"]))]
    out.append(f'<main>\n<section class="op-band" style="background: {p["color"]}; padding: 72px 5% 120px; clip-path: polygon(0 0, 100% 0, 100% 94%, 84% 100%, 61% 96%, 38% 100%, 17% 96%, 0 99%)">\n<div style="max-width: 1000px; margin: 0 auto">')
    out.append(f'<p style="display: inline-block; margin: 0 0 20px; background: {INK}; color: {PAPER}; font-family: {OSW}; font-weight: 600; font-size: 15px; letter-spacing: 3px; padding: 5px 12px; text-transform: uppercase">{p["tag"]}</p>')
    out.append(f'<h1 style="margin: 0; font-family: {OSW}; font-weight: 700; font-size: clamp(44px, 8vw, 112px); line-height: 1.12; text-transform: uppercase; filter: url(#op-rough)">{p["title"]}</h1>')
    out.append(f'<p style="margin: 24px 0 0; max-width: 640px; font-size: 21px">{html.escape(p["intro"])}</p>\n</div>\n</section>')
    out.append('<section style="max-width: 1000px; margin: -64px auto 0; padding: 0 5% 104px; position: relative">')
    if p["notice"]:
        h, b = p["notice"]
        out.append(f'<div style="background: {YEL}; border: 3px solid {INK}; padding: 22px 26px; margin-bottom: 28px; transform: rotate(-.8deg)"><p style="margin: 0 0 6px; font-family: {OSW}; font-weight: 700; font-size: 30px; line-height: 1.1; text-transform: uppercase">{h}</p><p style="margin: 0">{b}</p></div>')
    out.append(f'<form class="op-form" data-sheet="{p["tag"]}" action="https://formsubmit.co/festival@thetravelingchurch.com" method="POST" style="background: {PAPER}; border: 3px solid {INK}; padding: 36px; display: flex; flex-wrap: wrap; gap: 20px; align-items: flex-start">')
    out.append(f'<input type="hidden" name="_subject" value="{p["subject"]}">\n<input type="hidden" name="_next" value="http://openpalmsfestival.com/thanks.html?from={p["thanks"]}">\n<input type="hidden" name="_captcha" value="false">\n<input type="hidden" name="_template" value="table">\n<input type="text" name="_honey" tabindex="-1" autocomplete="off" aria-hidden="true" style="display: none">')
    for f in p["fields"]:
        out.append(field(*f))
    if p["confirm"]:
        out.append(f'<label style="flex: 1 1 100%; display: flex; gap: 12px; align-items: center; font-weight: 600; cursor: pointer"><input type="checkbox" name="watching_instagram" value="yes" required style="width: 22px; height: 22px; accent-color: {INK}; margin: 0; flex: 0 0 auto">{p["confirm"]}</label>')
    out.append(f'<button type="submit" style="flex: 0 0 auto; height: 56px; padding: 0 28px; border: 0; background: {INK}; color: {PAPER}; font-family: {OSW}; font-weight: 700; font-size: 20px; letter-spacing: 3px; text-transform: uppercase; cursor: pointer; transform: rotate(-1deg)">{p["button"]}</button>')
    out.append('</form>\n</section>\n</main>')
    out.append(FOOT)
    open(os.path.join(ROOT, f"{slug}.html"), "w").write("\n".join(out))


if __name__ == "__main__":
    for slug, p in PAGES.items():
        if slug == "sponsors":
            continue  # sponsors.html is built by build_sponsor.py (the sponsorship menu)
        build(slug, p)
    print("built", list(PAGES))
