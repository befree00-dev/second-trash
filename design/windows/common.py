import re
STORE_URL = "https://apps.microsoft.com/detail/9N5LBL9M73TC"
WIN_URL = "https://github.com/befree00-dev/second-trash/releases/download/windows-v0.3.10/SecondTrash-Setup.exe"

WIN_CSS = """
/* Windows scene: taskbar at the bottom, Explorer-style window controls */
.scene.w{padding-bottom:64px}
.tbar{position:absolute;z-index:4;left:0;right:0;bottom:0;height:48px;display:flex;align-items:center;justify-content:center;gap:6px;background:rgba(243,246,252,.86);backdrop-filter:blur(20px);border-top:1px solid rgba(0,0,0,.08)}
.tbar .ap{width:36px;height:36px;border-radius:6px;display:grid;place-items:center}
.tbar .ap.on{background:rgba(0,0,0,.06)}
.tbar .ap svg{width:22px;height:22px}
.tbar .tray{position:absolute;right:12px;top:0;bottom:0;display:flex;align-items:center;gap:10px;font-size:12px;color:#1d1d1f;text-align:right;line-height:1.25}
.tbar .tray .ic{display:inline-flex;align-items:center;justify-content:center;width:30px;height:30px;border-radius:6px;background:rgba(0,0,0,.08)}
.tbar .tray .ic img{width:18px;height:18px}
.wc{margin-left:auto;display:flex;gap:18px;font-weight:400;color:var(--wmute);font-size:13px}
.win .tb .fi2{width:16px;height:16px;margin-right:6px}
.toast.w{left:auto;right:clamp(16px,3vw,40px);bottom:64px}
.btn.store{background:#111;color:#fff}
.btn.store:hover{background:#333}
.btn.store[hidden]{display:none}
@media(max-width:860px){.tbar .tray .tx{display:none}.toast.w{left:16px;right:16px;bottom:60px}}
"""

WIN_LOGO = '<svg viewBox="0 0 24 24"><rect x="2" y="2" width="9.5" height="9.5" fill="#0078d4"/><rect x="12.5" y="2" width="9.5" height="9.5" fill="#0078d4"/><rect x="2" y="12.5" width="9.5" height="9.5" fill="#0078d4"/><rect x="12.5" y="12.5" width="9.5" height="9.5" fill="#0078d4"/></svg>'
FOLDER = '<svg viewBox="0 0 24 24"><path d="M2 6a2 2 0 012-2h5l2 2h9a2 2 0 012 2v10a2 2 0 01-2 2H4a2 2 0 01-2-2z" fill="#f4b400"/><path d="M2 9h20v9a2 2 0 01-2 2H4a2 2 0 01-2-2z" fill="#ffca28"/></svg>'
EDGE = '<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="10" fill="#1f8fd6"/><path d="M7 14c1-5 9-6 10 0-2-2-6-2-7 1 1 3 6 3 8 2-3 4-11 3-11-3z" fill="#7fe0a3"/></svg>'

def must(s, old, new, count=1):
    if old not in s:
        raise SystemExit("NOT FOUND: " + old[:80])
    return s.replace(old, new, count)

def scene_common(s, icon_src, clock_html, aria):
    # remove mac menu bar, add taskbar
    s = re.sub(r'\n    <div class="mbar">.*?</div>\n', '\n', s, count=1, flags=re.S)
    s = must(s, '<div class="scene" aria-label="', '<div class="scene w" aria-label="')
    s = re.sub(r'(<div class="scene w" aria-label=")[^"]*"', lambda m: m[1] + aria + '"', s, count=1)
    s = must(s, '<div class="tb"><span class="dots"><i></i><i></i><i></i></span>', '<div class="tb">' + FOLDER.replace('<svg ', '<svg class="fi2" ', 1))
    s = re.sub(r'(<div class="tb">.*?)(</div>)', lambda m: m[1] + '<span class="wc"><span>—</span><span>▢</span><span>✕</span></span>' + m[2], s, count=1, flags=re.S)
    taskbar = ('    <div class="tbar"><span class="ap">' + WIN_LOGO + '</span><span class="ap on">' + FOLDER + '</span><span class="ap">' + EDGE + '</span>'
               '<span class="tray"><span class="ic"><img src="' + icon_src + '" alt=""></span><span class="tx">' + clock_html + '</span></span></div>\n')
    s = must(s, '    <div class="toast">', taskbar + '    <div class="toast w">')
    s = must(s, '</style>', WIN_CSS + '</style>')
    return s

def icon_src(s):
    m = re.search(r'<a class="brand" href="#top"><img src="([^"]+)"', s)
    return m[1]
