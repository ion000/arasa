# 表面粗さNAVI  © 2026 Kazuki Suzawa. All rights reserved.
# SNS で共有したときの画像（OGP 画像、1200×630）を、Chrome（ヘッドレス）で作る。macOS 用（JPEG にするのに sips を使う）。
# 出力：og.jpg（build.sh が dist/arasa/og.jpg に置く）。幾何公差ビジュアル図鑑の画像と同じ形で、色とアイコンだけ変える。
# 使い方：python3 tools/gen-og.py   （Chrome の場所が違うときは環境変数 CHROME で渡す）
import os, subprocess, tempfile
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
ART = '<svg viewBox="0 0 64 64" width="360" height="360"><defs><linearGradient id="grf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1f8fa0"/><stop offset="1" stop-color="#0f3b4a"/></linearGradient></defs><rect width="64" height="64" rx="15" fill="url(#grf)"/><path d="M8 44L13 40L17 45L22 39L27 44L32 40L37 45L42 39L47 44L52 40L56 43V56H8Z" fill="#fff" fill-opacity=".22"/><path d="M8 44L13 40L17 45L22 39L27 44L32 40L37 45L42 39L47 44L52 40L56 43" fill="none" stroke="#ff7a5a" stroke-width="2.6" stroke-linejoin="round"/><path d="M16 22L21 31L31 11H52" fill="none" stroke="#fff" stroke-width="2.8" stroke-linejoin="round" stroke-linecap="round"/><path d="M16 22H26" stroke="#fff" stroke-width="2.8" stroke-linecap="round"/><text x="34" y="25" font-size="10" font-weight="900" fill="#fff" font-family="sans-serif">Ra</text></svg>'
DOC = """<!DOCTYPE html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Zen+Kaku+Gothic+New:wght@500;700;900&display=block" rel="stylesheet">
<style>*{box-sizing:border-box;margin:0}html,body{overflow:hidden}body{position:relative;width:1200px;height:630px;font-family:"Zen Kaku Gothic New",sans-serif;background:linear-gradient(135deg,#1f8fa0,#0f3b4a);color:#fff;display:grid;grid-template-columns:minmax(0,1fr) 360px;align-items:center;gap:40px;padding:72px}
.k{font-size:28px;font-weight:700;opacity:.8;margin-bottom:22px}.t{font-size:84px;font-weight:900;line-height:1.12;letter-spacing:-.01em}.s{font-size:30px;font-weight:500;margin-top:26px;opacity:.92;line-height:1.5;max-width:15em}
.u{position:absolute;left:72px;bottom:46px;font-size:24px;font-weight:700;opacity:.75}.a svg{display:block;border-radius:80px;box-shadow:0 20px 50px rgba(0,0,0,.3)}</style></head>
<body><div><div class="k">vizmock ｜ 早見ツール</div><div class="t">表面粗さ<br>NAVI</div><div class="s">図面に書く Ra の目安が、<br>3つの質問で分かる</div></div><div class="a">ART</div><div class="u">vizmock.com</div></body></html>""".replace("ART", ART)
with tempfile.TemporaryDirectory() as d:
    f = os.path.join(d, "og.html"); png = os.path.join(d, "og.png")
    open(f, "w", encoding="utf-8").write(DOC)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--window-size=1200,630", "--virtual-time-budget=6000", f"--screenshot={png}", "file://" + f],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    subprocess.run(["sips", "-s", "format", "jpeg", "-s", "formatOptions", "88", png, "--out", os.path.join(R, "og.jpg")],
                   check=True, stdout=subprocess.DEVNULL)
print("og.jpg")
