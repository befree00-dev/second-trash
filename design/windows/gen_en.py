import re, sys
import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *
src, out = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
ic = icon_src(s)
R = [
 ('<title>Second Trash — a second Trash for your Mac</title>', '<title>Second Trash for Windows — a second Recycle Bin for your PC</title>'),
 ('content="Keeps everything you trash, with its original path, so you can restore any file in one click. Free up to 1 GB, Pro up to 10 GB.">',
  'content="Keeps everything you delete on Windows, with its original path, so you can restore any file in one click, even after emptying the Recycle Bin or using Shift+Delete. Free up to 1 GB, Pro up to 10 GB.">'),
 ('<link rel="alternate" hreflang="ko" href="https://befree00-dev.github.io/second-trash/">', '<link rel="alternate" hreflang="ko" href="https://befree00-dev.github.io/second-trash/windows/">'),
 ('<link rel="alternate" hreflang="en" href="https://befree00-dev.github.io/second-trash/en/">', '<link rel="alternate" hreflang="en" href="https://befree00-dev.github.io/second-trash/en/windows/">'),
 ('<a class="plat" href="windows/">Windows</a>\n  <a class="lang" href="../" hreflang="ko" lang="ko">한국어</a>', '<a class="plat" href="../">Mac</a>\n  <a class="lang" href="../../windows/" hreflang="ko" lang="ko">한국어</a>'),
 ('<h1>Empty the Trash. <span>Get it all back.</span></h1>', '<h1>Empty the Recycle Bin. <span>Get it all back.</span></h1>'),
 ('Second Trash is a second Trash for your Mac. It keeps a copy of everything you move to the Trash, along with where it came from, so you can put any file back in its original folder with one click.',
  'Second Trash is a second Recycle Bin for Windows. It keeps a copy of everything you delete, along with where it came from, so you can put any file back in its original folder with one click. It even covers files deleted from OneDrive and Google Drive, and files removed with Shift+Delete.'),
 ('<div class="cta"><a class="btn dl" href="#price">Download free for Mac</a><a class="btn ghost" href="windows/">Download for Windows</a></div>',
  '<div class="cta"><a class="btn dl" href="#price">Download free for Windows</a><a class="btn store" hidden href="#">Get it from Microsoft Store</a><a class="btn ghost" href="../">Download for Mac</a></div>'),
 ('<span>Open Vault <kbd>⌘O</kbd></span>', '<span>Open Vault…</span>'),
 ('<b>Business Plan Final.key restored</b><small>~/Documents/2026 Planning</small>', '<b>Business Plan Final.pptx restored</b><small>Documents\\2026 Planning</small>'),
 ('<small>Favorites</small><div>Recents</div><div>Applications</div><div>Desktop</div><div class="on">Documents</div><div>Downloads</div><small>Locations</small><div>iCloud Drive</div>',
  '<small>Home</small><div>Desktop</div><div>Downloads</div><div class="on">Documents</div><div>Pictures</div><small>Cloud</small><div>OneDrive</div><div>Google Drive (G:)</div>'),
 ('which SSDs and APFS erase quickly.', 'which SSDs (TRIM) erase quickly.'),
 ('then shows it in Finder after restoring.', 'then shows it in File Explorer after restoring.'),
 ('Click the file name in the menu bar. No scans, no settings.', 'Click the file name from the taskbar icon. No scans, no settings.'),
 ('<span>1</span>Delete in Finder</h3><p>Move files to the Trash as you always do.', '<span>1</span>Delete in File Explorer</h3><p>Press Delete to send files to the Recycle Bin as you always do.'),
 ('The original location is recorded and the file is cloned into the vault. APFS clones don’t double the space used.', 'The original location is recorded and a copy goes into the vault. Every drive’s Recycle Bin is watched, USB drives included.'),
 ('<span>3</span>Empty the Trash</h3><p>The Trash is empty, but the vault still has the file.', '<span>3</span>Empty the Recycle Bin</h3><p>The Recycle Bin is empty, but the vault still has the file.'),
 ('<h3>Install and allow access</h3><p>On first launch a guide appears. Turn on Second Trash under Full Disk Access in System Settings.</p>',
  '<h3>Install</h3><p>Run SecondTrash-Setup.exe and you’re done. No admin rights or settings needed. If “Windows protected your PC” appears, click “More info → Run anyway”.</p>'),
 ('<p>Trash files in Finder and empty the Trash. The menu bar icon shows how many files are kept and how much space they use.</p>', '<p>Delete files in File Explorer and empty the Recycle Bin. The icon at the right of the taskbar shows how many files are kept and how much space they use.</p>'),
 ('<p>Pick a recent file from the menu bar, or open the vault (<kbd>⌘O</kbd>), search by name or original location, and double-click.</p>', '<p>Pick a recent file from the taskbar icon, or open the vault, search by name or original location, and double-click. Switch between a list and an icon view with photo previews.</p>'),
 ('<b>Requirements</b> · macOS 13 Ventura or later, on Apple silicon and Intel Macs.', '<b>Requirements</b> · Windows 10 or 11 (64-bit). One installer, nothing else to install.'),
 ('<a class="btn dl" href="#">Download free (DMG)</a>', '<a class="btn dl" href="#">Download free (installer)</a>'),
 ('<li>Automatically keeps files you trash</li>', '<li>Automatically keeps files you delete</li>'),
 ('<li>Also keeps files deleted immediately, without the Trash</li>', '<li>Also keeps files removed with Shift+Delete</li>'),
 ('into “⭐ Upgrade to Pro → Enter License Key” in the menu bar.', 'into “⭐ Upgrade to Pro → Enter License Key” in the taskbar icon menu. A key bought for Mac works too.'),
 ('<p>Download it free and start right away. macOS 13 or later, on Apple silicon and Intel Macs.</p>', '<p>Download it free and start right away. Windows 10 and 11 (64-bit).</p>'),
 ('<div class="cta"><a class="btn dl" href="#">Download free for Mac</a><a class="btn ghost" href="windows/">Download for Windows</a></div>',
  '<div class="cta"><a class="btn dl" href="#">Download free for Windows</a><a class="btn store" hidden href="#">Get it from Microsoft Store</a><a class="btn ghost" href="../">Download for Mac</a></div>'),
 ('<span>Second Trash · A safety net for the Mac Trash · <a href="windows/">Windows version</a></span><span><a href="guide/mac-trash-recovery/">Recover emptied files</a> · <a href="../privacy.html">Privacy</a> · © 2026 Second Trash</span>', '<span>Second Trash · A safety net for the Windows Recycle Bin · <a href="../">Mac version</a></span><span><a href="../../privacy.html">Privacy</a> · © 2026 Second Trash</span>'),
 ('// Sales and download links\nconst DOWNLOAD_URL = "https://github.com/befree00-dev/second-trash/releases/latest/download/SecondTrash.dmg";',
  '// Sales and download links\n// 윈도우 설치 파일은 GitHub 릴리스 "windows-v버전"에 올립니다 (맥 DMG의 latest 링크와 섞이지 않도록)\nconst DOWNLOAD_URL = "' + WIN_URL + '";\n// Microsoft Store 주소 (심사 통과 후 넣으면 Store 버튼이 나타납니다)\nconst STORE_URL = "' + STORE_URL + '";'),
 ("track('download-mac-en')", "track('download-win-en')"),
 ("document.querySelectorAll('a.dl').forEach(a => { a.href = DOWNLOAD_URL; });",
  "document.querySelectorAll('a.dl').forEach(a => { a.href = DOWNLOAD_URL; });\ndocument.querySelectorAll('a.store').forEach(a => { if (STORE_URL) { a.href = STORE_URL; a.hidden = false; a.addEventListener('click', () => track('store-win-en')); } });"),
 ('["Business Plan Final.key","~/Documents/2026 Planning","Restored","#f59e0b","done"]', '["Business Plan Final.pptx","Documents\\\\2026 Planning","Restored","#f59e0b","done"]'),
 ('["Hawaii Trip Photos","~/Pictures/2026","3 min ago","#22c55e","on pulse"]', '["Hawaii Trip Photos","Google Drive (G:)\\\\Photos","3 min ago","#22c55e","on pulse"]'),
 ('["Invoice November.pdf","~/Downloads","12 min ago","#ef4444",""]', '["Invoice November.pdf","Downloads","12 min ago","#ef4444",""]'),
 ('["Meeting Notes 1128.docx","~/Desktop","Yesterday","#3b82f6",""]', '["Meeting Notes 1128.docx","OneDrive\\\\Desktop","Yesterday","#3b82f6",""]'),
 ('["Project Backup.zip","~/Documents/Archive","Nov 27","#8b5cf6",""]', '["Project Backup.zip","D:\\\\Archive","Nov 27","#8b5cf6",""]'),
 ('["Budget v3.numbers","#22c55e"]', '["Budget v3.xlsx","#22c55e"]'),
 ('["Business Plan Final.key","#f59e0b","new"]', '["Business Plan Final.pptx","#f59e0b","new"]'),
 ('["Keynote Video v2.mov",2.4,"3 days ago"]', '["Keynote Video v2.mp4",2.4,"3 days ago"]'),
 ('["Design Draft.sketch",0.35,"5 days ago"]', '["Design Draft.psd",0.35,"5 days ago"]'),
 ('["Installer.dmg",1.2,"1 month ago"]', '["Setup.exe",1.2,"1 month ago"]'),
 ('and shows it in Finder.', 'and shows it in File Explorer.'),
 ('"Click a recent file in the menu bar and you’re done.', '"Click a recent file from the taskbar icon and you’re done.'),
 ('"It starts at login and sits quietly in the menu bar.', '"It starts with Windows and sits quietly in the taskbar.'),
 ('["lock","Stays on your Mac","The vault lives in your user folder, files never leave your Mac,', '["lock","Stays on your PC","The vault lives in your user folder, files never leave your PC,'),
 ('<h2>Once you empty the Trash, there’s almost no way back.</h2>', '<h2>Once you empty the Recycle Bin, there’s almost no way back.</h2>'),
 ('The Trash saves you from one mistake, but the safety net is gone the moment you click Empty Trash.', 'The Recycle Bin saves you from one mistake, but the safety net is gone the moment you click Empty Recycle Bin.'),
 ('<span>As easy as the Trash<small>', '<span>As easy as the Recycle Bin<small>'),
 ('<h2>A Trash behind your Trash.</h2>', '<h2>A Recycle Bin behind your Recycle Bin.</h2>'),
 ('The moment a file lands in the Trash,', 'The moment a file lands in the Recycle Bin,'),
 ('Emptying the Trash leaves the vault untouched', 'Emptying the Recycle Bin leaves the vault untouched'),
 ('["click","As easy as the Trash",', '["click","As easy as the Recycle Bin",'),
]
for a, b in R: s = must(s, a, b)
s = re.sub(r'\["disk","Easy on your disk","[^"]*"\]', lambda m: '["disk","Every drive, even cloud folders","Not just C: but D: and USB drives too. Files deleted from OneDrive, Dropbox and Google Drive (G:) are kept, and Pro even catches files removed with Shift+Delete."]', s, count=1)
assert 'Every drive, even cloud' in s
faq = '''<div class="faq">
    <details open><summary>Can it recover files removed with Shift+Delete?</summary><p>Yes, with Pro. It keeps files removed with Shift+Delete from folders like Desktop, Documents, Downloads and Pictures, from hard drives other than C:, and from OneDrive and Dropbox folders. It works on NTFS drives only, so it can’t cover Shift+Delete on USB sticks (FAT/exFAT), network drives or the Google Drive G: drive. Files sent to the Recycle Bin there are still kept.</p></details>
    <details><summary>Does it work with OneDrive and Google Drive?</summary><p>Yes. Files you delete to the Recycle Bin from OneDrive, Dropbox and Google Drive (including the G: drive) are kept. “Online-only” files that were never downloaded have no content on your PC, so they can’t be kept. Restore those from the service’s own trash.</p></details>
    <details><summary>Why do I see “Windows protected your PC”?</summary><p>The app is new, so it hasn’t built up a reputation with Microsoft yet. Click “More info → Run anyway” to install. The <a href="https://apps.microsoft.com/detail/9N5LBL9M73TC">Microsoft Store version</a> installs without this warning.</p></details>
    <details><summary>Are my files sent anywhere?</summary><p>No. The vault lives in your user folder (%LOCALAPPDATA%\\SecondTrash), and files are never sent to any server. The internet is only used to check a Pro license key.</p></details>
    <details><summary>Can I recover files removed because the vault was full?</summary><p>No. Files removed oldest-first when the vault is full, and files you permanently delete from the vault, can’t be restored. If you often delete important files, choose a larger vault.</p></details>
    <details><summary>Can I use it on both Mac and Windows?</summary><p>Yes. One Pro key works on up to 2 computers, Mac and Windows combined. When you switch computers, choose “⭐ Second Trash Pro → Deactivate License on This Computer” in the menu, then enter the same key on the new one. <a href="../">See the Mac version</a></p></details>
    <details><summary>Does uninstalling delete the vault?</summary><p>The uninstaller asks. If you keep it, everything is still there when you reinstall.</p></details>
  </div>'''
s, n = re.subn(r'<div class="faq">.*?\n  </div>', lambda m: faq, s, count=1, flags=re.S)
assert n == 1
s = scene_common(s, ic, '9:41 PM<br>12/2/2026', 'Restoring a file with Second Trash from the taskbar icon')
open(out, 'w', encoding='utf-8').write(s)
print("ok", out)
