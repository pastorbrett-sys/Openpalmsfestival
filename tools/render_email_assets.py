"""Renders the sponsor email's display type (Oswald + the site's rough texture) to PNGs in assets/email/,
and writes tools/email_assets.json with each image's size for the email HTML."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from build_sponsor import GROUPS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = "/tmp/claude-0/-home-claude/7f0f8758-6166-56cc-aef7-33fa5af1f041/scratchpad/fonts/node_modules/@fontsource/oswald/files/"
OUT = os.path.join(ROOT, "assets", "email")

# slug: (en, vi, size px at 1x, kind)
TEXT = {
    "headline": ("Nice picks.", "Chọn đỉnh quá!", 64, "head"),
    "headline-plain": ("Got it.", "Đã nhận!", 64, "head"),
    "your-package": ("Your package", "Gói của bạn", 26, "sub"),
    "next": ("What happens next", "Tiếp theo là gì", 26, "sub"),
    "step1": ("We look it over", "Chúng tôi xem qua", 19, "step"),
    "step2": ("Your point person reaches out", "Người phụ trách liên hệ bạn", 19, "step"),
    "step3": ("We talk, you lock it in", "Trao đổi và chốt gói", 19, "step"),
    "button": ("See all placements", "Xem tất cả vị trí", 18, "button"),
    "submitted": ("Package submitted!", "Đã gửi gói!", 17, "button"),
    "received": ("Enquiry received!", "Đã nhận yêu cầu!", 17, "button"),
}
for _, _, items in GROUPS:
    for key, name, *_ in items:
        TEXT["item-" + key] = (name[0], name[1], 21, "item")

css = "".join(f"@font-face{{font-family:O;font-weight:700;src:url(file://{FONTS}oswald-{s}-700-normal.woff2)}}" for s in ["vietnamese", "latin-ext", "latin"])
spans = []
for slug, (en, vi, size, kind) in TEXT.items():
    for lang, txt in (("en", en), ("vi", vi)):
        color = "#F1EADB" if kind == "button" else "#161412"
        ls = {"head": 0, "sub": 1, "step": 1, "button": 2.5, "item": 1}[kind]
        spans.append(f'<span id="{lang}--{slug}" style="font-size:{size}px;letter-spacing:{ls}px;color:{color}">{txt}</span>')
html = f"""<!doctype html><meta charset=utf-8><style>{css}
body{{margin:0;background:transparent}} span{{display:inline-block;font-family:O;font-weight:700;text-transform:uppercase;line-height:1.15;padding:6px 8px;white-space:nowrap;filter:url(#r)}}
</style><svg width=0 height=0 style="position:absolute"><filter id="r" x="-8%" y="-15%" width="116%" height="130%" color-interpolation-filters="sRGB">
<feTurbulence type="fractalNoise" baseFrequency="0.004 0.012" numOctaves="1" seed="7" result="t"/><feGaussianBlur in="t" stdDeviation="10" result="n"/>
<feDisplacementMap in="SourceGraphic" in2="n" scale="5" xChannelSelector="R" yChannelSelector="G" result="d"/><feGaussianBlur in="d" stdDeviation="0.8" result="s"/>
<feComponentTransfer in="s"><feFuncA type="linear" slope="5" intercept="-2"/></feComponentTransfer></filter></svg>
<div style="display:flex;flex-direction:column;align-items:flex-start;gap:4px">{''.join(spans)}</div>"""
page = os.path.join(OUT, "_render.html"); open(page, "w").write(html)
js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({deviceScaleFactor:2,viewport:{width:1400,height:900}});
await p.goto('file://'+process.argv[2]);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
const ids=await p.$$eval('span',s=>s.map(e=>e.id));const out={};
for(const id of ids){const el=await p.$('[id="'+id+'"]');const bb=await el.boundingBox();const [lang,slug]=id.split('--');
await el.screenshot({path:process.argv[3]+'/'+lang+'/'+slug+'.png',omitBackground:true});out[id]=[Math.round(bb.width),Math.round(bb.height)];}
console.log(JSON.stringify(out));await b.close();})();"""
os.makedirs(os.path.join(OUT, "en"), exist_ok=True); os.makedirs(os.path.join(OUT, "vi"), exist_ok=True)
jsf = os.path.join(OUT, "_render.js"); open(jsf, "w").write(js)
res = subprocess.run(["node", jsf, page, OUT], capture_output=True, text=True, cwd="/tmp")
if res.returncode: print(res.stderr); sys.exit(1)
sizes = json.loads(res.stdout)
os.remove(page); os.remove(jsf)
json.dump(sizes, open(os.path.join(ROOT, "tools", "email_assets.json"), "w"), indent=0, ensure_ascii=False)

# halftone dot texture tile for the hero band
from PIL import Image, ImageDraw
t = Image.new("RGBA", (44, 44), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
for cx, cy in ((11, 11), (33, 33)):
    d.ellipse((cx - 4.4, cy - 4.4, cx + 4.4, cy + 4.4), fill=(22, 20, 18, 34))
t.save(os.path.join(OUT, "dots.png"))
print("rendered", len(sizes), "images")
