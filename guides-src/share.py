"""Draws the 1200 x 630 pictures that WhatsApp, Facebook and others show for a link:  py guides-src/share.py
Writes assets/share/*.jpg with headless Edge (Windows). Run it again after adding a guide or changing a title.
Add words to draw only the names that contain one of them:  py guides-src/share.py ja- hi-"""
import concurrent.futures, html, pathlib, subprocess, sys, tempfile, unicodedata
import build

ROOT = build.OUT.parent
OUT = ROOT / "assets" / "share"
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
uri = lambda p: (ROOT / p).as_uri()
APPS = ["assets/home/icon-converter.svg", "shahvoice/icon.svg", "noorscan/icon.svg", "noorprint/icon.svg", "assets/home/icon-splitnest.webp", "assets/home/icon-salon.svg"]

def page(kicker, title, sub="", side="", font=""):
    n = sum(2 if unicodedata.east_asian_width(c) in "WF" else 0 if unicodedata.category(c) == "Mn" else 1 for c in title)
    size = 84 if n < 30 else 70 if n < 48 else 60
    return f"""<!DOCTYPE html><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;700&display=block" rel="stylesheet">
<style>*{{box-sizing:border-box;margin:0}}body{{width:1200px;height:630px;overflow:hidden;background:linear-gradient(#12305c,#0b1f3f);color:#fff;font-family:Manrope,{font}"Segoe UI",sans-serif;display:flex;align-items:center;gap:56px;padding:64px 72px 104px}}
.t{{flex:1}}.k{{font-size:28px;font-weight:700;color:#ffc533;margin-bottom:18px}}h1{{font-size:{size}px;line-height:1.12;letter-spacing:-.03em;text-wrap:balance}}p{{font-size:32px;line-height:1.4;color:#c6d4ea;margin-top:24px}}
.b{{position:absolute;left:72px;bottom:46px;display:flex;align-items:center;gap:16px;font-size:28px;font-weight:700}}.b img{{width:48px;height:48px;border-radius:10px}}.u{{position:absolute;right:72px;bottom:52px;font-size:26px;color:#c6d4ea}}
.g{{display:grid;grid-template-columns:repeat(2,132px);gap:22px}}.g img{{width:132px;height:132px;border-radius:30px;box-shadow:0 0 0 1px #ffffff24}}
.ph{{width:290px;height:474px;overflow:hidden;border:9px solid #14141a;border-bottom:0;border-radius:42px 42px 0 0;align-self:flex-end;margin-bottom:-104px}}.ph img{{width:100%;display:block}}</style>
<div class="t"><div class="k">{html.escape(kicker)}</div><h1>{html.escape(title)}</h1>{f'<p>{html.escape(sub)}</p>' if sub else ''}</div>{side}
<div class="b"><img src="{uri('icon.svg')}">K.Noor Tools</div>{'' if 'ph' in side else '<div class="u">knoortools.com</div>'}"""

grid = '<div class="g">' + "".join(f'<img src="{uri(a)}">' for a in APPS) + "</div>"
phone = lambda p: f'<div class="ph"><img src="{uri(p)}"></div>'
PICS = {
    "home": page("Apps for video, audio, documents and more", "Software that keeps everyday work simple", side=grid),
    "splitnest": page("SplitNest", "Share the house, split the bills", "A free app for housemates", phone("assets/home/splitnest.webp")),
    "noorscan": page("NoorScan", "Scan papers into clean PDFs", "Your scans stay on your phone", phone("assets/home/noorscan.webp")),
    "guides": page("Free guides", "Clear answers to everyday problems", "Video, documents, sound and shared bills"),
    **{g["slug"]: page("Free guide", g["title"], g["card"]) for g in build.G},
    **{f'{g["lang"]}-{g["slug"]}': page(build.UI[g["lang"]]["free"], g["title"], g["card"], font=build.UI[g["lang"]]["font"]) for g in build.TR},
}

def shoot(tmp, name):
    src = tmp / f"{name}.html"
    src.write_text(PICS[name], encoding="utf-8")
    subprocess.run([EDGE, "--headless=new", "--disable-gpu", "--hide-scrollbars", f"--user-data-dir={tmp / ('p-' + name)}", "--window-size=1200,630",
                    "--virtual-time-budget=6000", f"--screenshot={tmp / (name + '.png')}", src.as_uri()], check=True, capture_output=True, timeout=60)

if __name__ == "__main__":
    if sys.argv[1:]:
        PICS = {n: p for n, p in PICS.items() if any(w in n for w in sys.argv[1:])}
    OUT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as t:
        tmp = pathlib.Path(t)
        with concurrent.futures.ThreadPoolExecutor(3) as ex:
            list(ex.map(lambda n: shoot(tmp, n), PICS))
        # png -> jpg with what Windows already has
        ps = ("Add-Type -AssemblyName System.Drawing; $c=[Drawing.Imaging.ImageCodecInfo]::GetImageEncoders()|?{$_.MimeType -eq 'image/jpeg'}; $q=New-Object Drawing.Imaging.EncoderParameters 1; "
              "$q.Param[0]=New-Object Drawing.Imaging.EncoderParameter([Drawing.Imaging.Encoder]::Quality,[long]88); "
              f"Get-ChildItem '{tmp}\\*.png'|%{{$i=[Drawing.Image]::FromFile($_.FullName); $i.Save((Join-Path '{OUT}' ($_.BaseName+'.jpg')),$c,$q); $i.Dispose()}}")
        subprocess.run(["powershell", "-NoProfile", "-Command", ps], check=True)
    for n in PICS:
        print((OUT / f"{n}.jpg").stat().st_size // 1024, "KB ", n)
